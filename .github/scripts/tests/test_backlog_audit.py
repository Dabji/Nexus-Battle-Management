from __future__ import annotations

import copy
import hashlib
import io
import json
import os
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock


SCRIPTS_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = Path(__file__).resolve().parents[3]
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "project-snapshot.json"
sys.path.insert(0, str(SCRIPTS_DIR))

import backlog_audit as audit  # noqa: E402


class FixtureCase(unittest.TestCase):
    def setUp(self) -> None:
        self.snapshot = audit.load_fixture(FIXTURE)

    def item(self, number: int) -> dict:
        return next(item for item in self.snapshot["items"] if item["number"] == number)


class ParserTests(FixtureCase):
    @staticmethod
    def issue_field_node(name: str, typename: str, payload: dict) -> dict:
        return {
            "__typename": "ProjectV2ItemIssueFieldValue",
            "field": {"id": f"field-{name.casefold()}", "name": name},
            "issueFieldValue": {"__typename": typename, **payload},
        }

    def test_fixture_contains_fifteen_synthetic_items(self) -> None:
        self.assertIs(self.snapshot.get("synthetic"), True)
        self.assertEqual(15, len(self.snapshot["items"]))

    def test_unicode_is_preserved(self) -> None:
        item = self.item(1014)
        self.assertIn("áéíóú ñ 🎮", item["title"])

    def test_empty_body_is_supported(self) -> None:
        self.assertEqual("", self.item(1015)["body"])

    def test_native_issue_types_are_read(self) -> None:
        self.assertEqual("User Story", audit.type_name(self.item(1001)))
        self.assertEqual("Enabler", audit.type_name(self.item(1006)))

    def test_field_state_distinguishes_empty_value(self) -> None:
        state, value = audit.field_state(self.snapshot, self.item(1015), "Team")
        self.assertEqual(("field_empty", ""), (state, value))

    def test_field_state_distinguishes_absent_field(self) -> None:
        changed = copy.deepcopy(self.snapshot)
        changed["project_fields"] = [field for field in changed["project_fields"] if field["name"] != "Team"]
        state, value = audit.field_state(changed, self.item(1001), "Team")
        self.assertEqual(("field_unavailable", None), (state, value))

    def test_issue_field_text_value_is_unwrapped(self) -> None:
        merged = audit.merge_field_values([self.issue_field_node("RF Traceability", "IssueFieldTextValue", {"value": "RF-TEST-01"})])
        self.assertEqual("RF-TEST-01", merged["fields"]["RF Traceability"])

    def test_issue_field_number_preserves_zero(self) -> None:
        merged = audit.merge_field_values([self.issue_field_node("User Value", "IssueFieldNumberValue", {"value": 0})])
        self.assertEqual(0, merged["fields"]["User Value"])
        item = {"issue_type": "User Story", **merged, "field_values_complete": True}
        self.assertEqual(("field_present", 0), audit.field_state(self.snapshot, item, "User Value"))

    def test_issue_field_single_select_value_is_unwrapped(self) -> None:
        merged = audit.merge_field_values([self.issue_field_node("Team", "IssueFieldSingleSelectValue", {"value": "Team Alfa", "name": "Team Alfa", "optionId": "option-team-alfa"})])
        self.assertEqual("Team Alfa", merged["fields"]["Team"])

    def test_issue_field_multi_select_value_is_normalized(self) -> None:
        merged = audit.merge_field_values([self.issue_field_node("Tags", "IssueFieldMultiSelectValue", {"value": "Backend, API", "options": [{"id": "a", "name": "Backend"}, {"id": "b", "name": "API"}]})])
        self.assertEqual(["Backend", "API"], merged["fields"]["Tags"])

    def test_issue_field_date_value_is_unwrapped(self) -> None:
        merged = audit.merge_field_values([self.issue_field_node("Target date", "IssueFieldDateValue", {"value": "2026-10-15"})])
        self.assertEqual("2026-10-15", merged["fields"]["Target date"])

    def test_project_and_issue_fields_are_combined(self) -> None:
        nodes = [
            {"__typename": "ProjectV2ItemFieldSingleSelectValue", "field": {"id": "status", "name": "Status"}, "name": "Done"},
            self.issue_field_node("Team", "IssueFieldSingleSelectValue", {"value": "Team Beta", "name": "Team Beta"}),
            self.issue_field_node("Module", "IssueFieldSingleSelectValue", {"value": "Torneo", "name": "Torneo"}),
        ]
        merged = audit.merge_field_values(nodes)
        self.assertEqual({"Status": "Done", "Team": "Team Beta", "Module": "Torneo"}, merged["fields"])
        self.assertEqual({"Status": "project", "Team": "issue_field", "Module": "issue_field"}, merged["field_sources"])

    def test_applicable_empty_field_is_distinct(self) -> None:
        changed = copy.deepcopy(self.snapshot)
        next(field for field in changed["project_fields"] if field["name"] == "Team")["applicable_issue_types"] = ["User Story"]
        item = {"issue_type": "User Story", "fields": {}, "field_values_complete": True}
        self.assertEqual(("field_empty", None), audit.field_state(changed, item, "Team"))

    def test_non_applicable_field_is_unavailable(self) -> None:
        changed = copy.deepcopy(self.snapshot)
        next(field for field in changed["project_fields"] if field["name"] == "Team")["applicable_issue_types"] = ["User Story"]
        item = {"issue_type": "Task", "fields": {}, "field_values_complete": True}
        self.assertEqual(("field_unavailable", None), audit.field_state(changed, item, "Team"))

    def test_field_not_returned_is_not_empty(self) -> None:
        item = {"issue_type": "User Story", "fields": {}, "field_values_complete": False}
        self.assertEqual(("field_not_returned", None), audit.field_state(self.snapshot, item, "Team"))

    def test_incomplete_or_unobserved_connection_is_not_complete(self) -> None:
        self.assertFalse(audit.connection_complete({"pageInfo": {"hasNextPage": True, "endCursor": "next"}}))
        self.assertFalse(audit.connection_complete({}))
        self.assertTrue(audit.connection_complete({"pageInfo": {"hasNextPage": False, "endCursor": None}}))

    def test_issue_field_wrapper_without_payload_is_not_returned(self) -> None:
        merged = audit.merge_field_values([{"__typename": "ProjectV2ItemIssueFieldValue", "field": {"id": "team", "name": "Team"}, "issueFieldValue": None}])
        self.assertEqual("field_not_returned", merged["field_states"]["Team"])
        self.assertNotIn("Team", merged["fields"])

    def test_name_conflict_prefers_issue_field_and_records_source(self) -> None:
        nodes = [
            {"__typename": "ProjectV2ItemFieldTextValue", "field": {"id": "project-team", "name": "Team"}, "text": "Project Team"},
            self.issue_field_node("Team", "IssueFieldTextValue", {"value": "Organization Team"}),
        ]
        merged = audit.merge_field_values(nodes)
        self.assertEqual("Organization Team", merged["fields"]["Team"])
        self.assertEqual("issue_field", merged["field_sources"]["Team"])
        self.assertEqual([{"name": "Team", "sources": ["issue_field", "project"], "selected_source": "issue_field"}], merged["field_conflicts"])

    def test_query_requests_issue_field_wrapper_and_completeness(self) -> None:
        for typename in ("ProjectV2ItemIssueFieldValue", "IssueFieldDateValue", "IssueFieldMultiSelectValue", "IssueFieldNumberValue", "IssueFieldSingleSelectValue", "IssueFieldTextValue"):
            self.assertIn(typename, audit.PROJECT_ITEMS_QUERY)
        self.assertEqual(25, audit.PROJECT_ITEM_PAGE_SIZE)
        self.assertEqual(50, audit.PROJECT_FIELD_VALUE_PAGE_SIZE)
        self.assertIn("items(first: $itemPageSize", audit.PROJECT_ITEMS_QUERY)
        self.assertIn("fieldValues(first: $fieldValuePageSize)", audit.PROJECT_ITEMS_QUERY)
        self.assertIn("pageInfo { hasNextPage endCursor }", audit.PROJECT_ITEMS_QUERY)
        self.assertIn("fields(first: 100, after: $fieldCursor)", audit.PROJECT_METADATA_QUERY)
        self.assertNotIn("items(", audit.PROJECT_METADATA_QUERY)
        self.assertNotIn("fields(first:", audit.PROJECT_ITEMS_QUERY)

    def test_project_multi_select_metadata_uses_schema_alias(self) -> None:
        self.assertIn("... on ProjectV2MultiSelectField {\n            options: multiSelectOptions { id name }", audit.PROJECT_METADATA_QUERY)
        self.assertNotIn("... on ProjectV2MultiSelectField {\n            options {", audit.PROJECT_METADATA_QUERY)
        self.assertIn("... on ProjectV2SingleSelectField {\n            options { id name }", audit.PROJECT_METADATA_QUERY)
        self.assertIn("... on ProjectV2ItemFieldMultiSelectValue", audit.PROJECT_ITEMS_QUERY)
        self.assertIn("... on IssueFieldMultiSelectValue", audit.PROJECT_ITEMS_QUERY)

    def test_live_parser_combines_project_and_issue_field_wrappers(self) -> None:
        issue_field_node = self.issue_field_node

        class FakeClient:
            calls: list[tuple[str, dict]] = []

            def __init__(self, token: str) -> None:
                self.token = token

            def graphql(self, query: str, variables: dict) -> dict:
                self.calls.append((query, variables))
                if "ProjectMetadata" in query:
                    return {
                        "organization": {
                            "projectV2": {
                                "id": "project-1",
                                "title": "Synthetic Project",
                                "fields": {
                                    "pageInfo": {"hasNextPage": False, "endCursor": None},
                                    "nodes": [
                                        {"id": "status", "name": "Status", "dataType": "SINGLE_SELECT"},
                                        {"id": "team", "name": "Team", "dataType": "SINGLE_SELECT"},
                                        {"id": "module", "name": "Module", "dataType": "SINGLE_SELECT"},
                                    ],
                                },
                            }
                        }
                    }
                if "ProjectItems" in query:
                    return {
                        "organization": {
                            "projectV2": {
                                "items": {
                                    "pageInfo": {"hasNextPage": False, "endCursor": None},
                                    "nodes": [{
                                        "id": "item-2001",
                                        "type": "ISSUE",
                                        "content": {"__typename": "Issue", "number": 2001, "title": "Synthetic", "body": "Synthetic body", "state": "OPEN", "issueType": {"name": "User Story"}},
                                        "fieldValues": {
                                            "pageInfo": {"hasNextPage": False},
                                            "nodes": [
                                                {"__typename": "ProjectV2ItemFieldSingleSelectValue", "field": {"id": "status", "name": "Status"}, "name": "Backlog"},
                                                issue_field_node("Team", "IssueFieldSingleSelectValue", {"value": "Team Alfa", "name": "Team Alfa"}),
                                                issue_field_node("Module", "IssueFieldSingleSelectValue", {"value": "Torneo", "name": "Torneo"}),
                                            ],
                                        },
                                    }],
                                },
                            }
                        }
                    }
                return {"repository": {"issues": {"pageInfo": {"hasNextPage": False, "endCursor": None}, "nodes": []}}}

            def rest_pages(self, path: str) -> list:
                return []

        FakeClient.calls = []
        with mock.patch.dict(os.environ, {"GH_TOKEN": "synthetic-token"}, clear=True), mock.patch.object(audit, "GitHubClient", FakeClient), mock.patch.object(audit, "progress") as progress_mock:
            snapshot = audit.load_live("Synthetic-Org", "management-sample", 1, "metrics")
        item = snapshot["items"][0]
        self.assertEqual({"Status": "Backlog", "Team": "Team Alfa", "Module": "Torneo"}, item["fields"])
        self.assertEqual({"Status": "project", "Team": "issue_field", "Module": "issue_field"}, item["field_sources"])
        self.assertTrue(item["field_values_complete"])
        metadata_calls = [variables for query, variables in FakeClient.calls if "ProjectMetadata" in query]
        item_calls = [variables for query, variables in FakeClient.calls if "ProjectItems" in query]
        self.assertEqual(1, len(metadata_calls))
        self.assertEqual(1, len(item_calls))
        self.assertEqual(25, item_calls[0]["itemPageSize"])
        self.assertEqual(50, item_calls[0]["fieldValuePageSize"])
        self.assertIs(item_calls[0]["includeBody"], False)
        progress_text = " ".join(str(call.args[0]) for call in progress_mock.call_args_list)
        self.assertIn("Metadata del Project consultada", progress_text)
        for private_value in ("Synthetic", "Team Alfa", "Torneo", "management-sample"):
            self.assertNotIn(private_value, progress_text)

    def test_cursor_pagination_collects_all_pages(self) -> None:
        pages = {None: ([1, 2], "a", True), "a": ([3], None, False)}
        self.assertEqual([1, 2, 3], audit.paginate(lambda cursor: pages[cursor]))

    def test_cursor_pagination_rejects_cycle(self) -> None:
        with self.assertRaises(audit.AuditError):
            audit.paginate(lambda cursor: ([1], "same", True))

    def test_cursor_pagination_rejects_null_cursor_with_next_page(self) -> None:
        with self.assertRaisesRegex(audit.AuditError, "cursor inválido"):
            audit.paginate(lambda cursor: ([1], None, True))

    def test_cursor_pagination_supports_more_than_108_items(self) -> None:
        pages = {
            None: (list(range(25)), "p2", True),
            "p2": (list(range(25, 50)), "p3", True),
            "p3": (list(range(50, 75)), "p4", True),
            "p4": (list(range(75, 100)), "p5", True),
            "p5": (list(range(100, 113)), None, False),
        }
        self.assertEqual(list(range(113)), audit.paginate(lambda cursor: pages[cursor]))

    def test_invalid_json_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.json"
            path.write_text("{invalid", encoding="utf-8")
            with self.assertRaises(audit.AuditError):
                audit.load_fixture(path)

    def test_fixture_mode_does_not_require_token(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(15, len(audit.load_fixture(FIXTURE)["items"]))


class ValidateTests(FixtureCase):
    def findings(self, number: int) -> list[dict]:
        return [row for row in audit.run_validate(self.snapshot) if row["issue_number"] == number]

    def test_valid_user_story_has_no_text_findings(self) -> None:
        self.assertEqual([], self.findings(1001))

    def test_incomplete_user_story_has_findings(self) -> None:
        self.assertGreaterEqual(len(self.findings(1015)), 9)

    def test_valid_enabler_has_no_text_findings(self) -> None:
        self.assertEqual([], self.findings(1006))

    def test_incomplete_enabler_has_findings(self) -> None:
        self.assertGreater(len(self.findings(1007)), 5)

    def test_validate_ignores_task_and_bug(self) -> None:
        numbers = {row["issue_number"] for row in audit.run_validate(self.snapshot)}
        self.assertNotIn(1008, numbers)
        self.assertNotIn(1010, numbers)

    def test_reports_do_not_store_bodies(self) -> None:
        report = audit.build_report("validate", self.snapshot, "fixture", True)
        encoded = json.dumps(report, ensure_ascii=False)
        self.assertNotIn('"body"', encoded)
        self.assertNotIn("Crear una capacidad verificable", encoded)
        self.assertNotIn("PRIVATE KEY", encoded)


class QualityTests(FixtureCase):
    def findings(self, number: int) -> list[dict]:
        return [row for row in audit.run_quality(self.snapshot) if row["issue_number"] == number]

    def test_valid_parent_is_accepted(self) -> None:
        self.assertNotIn("parent_epic", {row["check_id"] for row in self.findings(1001)})

    def test_missing_parent_is_reported(self) -> None:
        self.assertIn("parent_epic", {row["check_id"] for row in self.findings(1002)})

    def test_allowed_story_points_are_accepted(self) -> None:
        self.assertNotIn("story_points_allowed", {row["check_id"] for row in self.findings(1001)})

    def test_thirteen_story_points_are_reported(self) -> None:
        self.assertIn("story_points_allowed", {row["check_id"] for row in self.findings(1003)})

    def test_ready_without_dor_is_reported(self) -> None:
        self.assertTrue(any(row["check_id"].startswith("dor_") for row in self.findings(1004)))

    def test_task_without_story_points_is_accepted(self) -> None:
        self.assertNotIn("task_story_points", {row["check_id"] for row in self.findings(1008)})

    def test_task_with_story_points_is_reported(self) -> None:
        self.assertIn("task_story_points", {row["check_id"] for row in self.findings(1009)})

    def test_native_dependency_is_recognized(self) -> None:
        self.assertNotIn("native_dependencies", {row["check_id"] for row in self.findings(1013)})

    def test_empty_field_is_reported(self) -> None:
        self.assertIn("field_team", {row["check_id"] for row in self.findings(1015)})

    def test_absent_field_has_distinct_message(self) -> None:
        changed = copy.deepcopy(self.snapshot)
        changed["project_fields"] = [field for field in changed["project_fields"] if field["name"] != "Priority"]
        rows = audit.run_quality(changed)
        row = next(entry for entry in rows if entry["issue_number"] == 1001 and entry["check_id"] == "field_priority")
        self.assertIn("no está disponible", row["message"])

    def test_not_returned_field_has_distinct_message(self) -> None:
        changed = copy.deepcopy(self.snapshot)
        item = next(entry for entry in changed["items"] if entry["number"] == 1001)
        item["fields"].pop("Team")
        item["field_values_complete"] = False
        row = next(entry for entry in audit.run_quality(changed) if entry["issue_number"] == 1001 and entry["check_id"] == "field_team")
        self.assertIn("no devolvió información suficiente", row["message"])

    def test_structured_bug_is_not_user_story(self) -> None:
        self.assertEqual([], self.findings(1010))

    def test_incomplete_enabler_quality_is_reported(self) -> None:
        checks = {row["check_id"] for row in self.findings(1007)}
        self.assertIn("quality_en_acceptance", checks)
        self.assertIn("quality_en_evidence", checks)
        self.assertIn("quality_en_dependencies", checks)


class MetricsTests(FixtureCase):
    def setUp(self) -> None:
        super().setUp()
        self.metrics, self.exclusions = audit.run_metrics(self.snapshot)

    def metric(self, team: str, sprint: str) -> dict:
        return next(row for row in self.metrics if row["team"] == team and row["sprint"] == sprint)

    def reasons(self, number: int) -> set[str]:
        return {row["exclusion_reason"] for row in self.exclusions if row["issue_number"] == number}

    def test_product_velocity(self) -> None:
        self.assertEqual(3, self.metric("Team Alfa", "Sprint 1")["product_velocity"])

    def test_enablement_completed(self) -> None:
        self.assertEqual(5, self.metric("Team Beta", "Sprint 1")["enablement_completed"])

    def test_completed_delivery_load(self) -> None:
        self.assertEqual(5, self.metric("Team Beta", "Sprint 1")["completed_delivery_load"])

    def test_task_is_excluded(self) -> None:
        self.assertIn("type_not_counted", self.reasons(1008))

    def test_bug_is_excluded(self) -> None:
        self.assertIn("type_not_counted", self.reasons(1010))

    def test_missing_sprint_is_excluded(self) -> None:
        self.assertIn("sprint_missing", self.reasons(1012))

    def test_missing_team_is_excluded(self) -> None:
        self.assertIn("team_missing", self.reasons(1011))

    def test_not_done_is_excluded(self) -> None:
        self.assertIn("status_not_done", self.reasons(1001))

    def test_zero_result_is_supported(self) -> None:
        changed = copy.deepcopy(self.snapshot)
        changed["items"] = [self.item(1001)]
        metrics, _ = audit.run_metrics(changed)
        self.assertEqual([], metrics)


class OutputAndSecurityTests(FixtureCase):
    def test_timeout_error_is_sanitized(self) -> None:
        with mock.patch.object(audit, "urlopen", side_effect=TimeoutError("Bearer leaked-timeout-value")):
            with self.assertRaisesRegex(audit.AuditError, "GitHub API excedió el tiempo máximo de respuesta") as raised:
                audit.GitHubClient._open_json(mock.Mock())
        self.assertNotIn("leaked-timeout-value", str(raised.exception))

    def test_url_error_only_exposes_safe_category(self) -> None:
        error = audit.URLError(ValueError("Authorization: Bearer leaked-network-value"))
        with mock.patch.object(audit, "urlopen", side_effect=error):
            with self.assertRaisesRegex(audit.AuditError, r"GitHub API no disponible temporalmente \(ValueError\)") as raised:
                audit.GitHubClient._open_json(mock.Mock())
        self.assertNotIn("leaked-network-value", str(raised.exception))

    def test_http_error_only_exposes_status_code(self) -> None:
        error = audit.HTTPError("https://private.example/path", 503, "Bearer leaked-http-value", None, None)
        with mock.patch.object(audit, "urlopen", side_effect=error):
            with self.assertRaisesRegex(audit.AuditError, "GitHub API respondió HTTP 503") as raised:
                audit.GitHubClient._open_json(mock.Mock())
        message = str(raised.exception)
        self.assertNotIn("private.example", message)
        self.assertNotIn("leaked-http-value", message)

    def test_graphql_errors_are_limited_and_sanitized(self) -> None:
        client = audit.GitHubClient("synthetic-client-token")
        response = {
            "errors": [
                {"message": "Authorization: Bearer leaked-authorization-value"},
                {"message": "Variable $org is invalid"},
                {"message": "body=leaked-body-value"},
                {"message": "fourth-message-must-not-appear"},
            ]
        }
        with mock.patch.object(client, "_open_json", return_value=response):
            with self.assertRaises(audit.AuditError) as raised:
                client.graphql("query SafeQuery { viewer { login } }", {"org": "private-org-value"})
        message = str(raised.exception)
        for secret in ("leaked-authorization-value", "leaked-body-value", "private-org-value", "synthetic-client-token", "$org", "fourth-message-must-not-appear"):
            self.assertNotIn(secret, message)
        self.assertIn("$REDACTED", message)

    def test_progress_is_opt_in_and_contains_only_safe_categories(self) -> None:
        disabled = io.StringIO()
        with mock.patch.dict(os.environ, {}, clear=True), redirect_stderr(disabled):
            audit.progress("Metadata del Project consultada.")
        self.assertEqual("", disabled.getvalue())
        enabled = io.StringIO()
        with mock.patch.dict(os.environ, {"NEXUS_AUDIT_PROGRESS": "1"}, clear=True), redirect_stderr(enabled):
            audit.progress("Página de Project items terminada; acumulado: 25.")
        output = enabled.getvalue()
        self.assertIn("acumulado: 25", output)
        for forbidden in ("title", "body", "Bearer", "GH_TOKEN", "https://"):
            self.assertNotIn(forbidden, output)

    def test_expected_output_names(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            report = audit.build_report("validate", self.snapshot, "fixture", True)
            paths = audit.write_outputs("validate", report, Path(folder))
            self.assertEqual({"validate-summary.md", "validate-report.json", "validate-report.csv"}, {path.name for path in paths})

    def test_outputs_are_deterministic(self) -> None:
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            report = audit.build_report("quality", self.snapshot, "fixture", True)
            audit.write_outputs("quality", report, Path(first))
            audit.write_outputs("quality", report, Path(second))
            digest = lambda folder: hashlib.sha256(b"".join((Path(folder) / name).read_bytes() for name in sorted(os.listdir(folder)))).hexdigest()
            self.assertEqual(digest(first), digest(second))

    def test_fixture_outputs_do_not_contain_environment_token(self) -> None:
        marker = "synthetic-sensitive-marker-not-a-real-credential"
        with tempfile.TemporaryDirectory() as folder, mock.patch.dict(os.environ, {"GH_TOKEN": marker}):
            report = audit.build_report("metrics", self.snapshot, "fixture", True)
            paths = audit.write_outputs("metrics", report, Path(folder))
            self.assertNotIn(marker, "".join(path.read_text(encoding="utf-8") for path in paths))

    def test_live_mode_requires_token(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(audit.AuditError):
                audit.load_live("Synthetic-Org", "management-sample", 1)

    def test_program_files_have_no_write_operations(self) -> None:
        targets = [SCRIPTS_DIR / "backlog_audit.py", *sorted((REPO_ROOT / ".github" / "workflows").glob("*.yml"))]
        forbidden = [
            "mu" + "tation",
            "gh issue " + "edit",
            "gh issue " + "close",
            "gh issue " + "comment",
            "gh project " + "item-edit",
        ]
        method_pattern = re.compile(r"method\s*=\s*['\"](?:p" + "ost|patch|put|delete)['\"]", re.IGNORECASE)
        for path in targets:
            content = path.read_text(encoding="utf-8")
            lowered = content.casefold()
            for phrase in forbidden:
                self.assertNotIn(phrase, lowered, path)
            self.assertIsNone(method_pattern.search(content), path)

    def test_workflows_are_manual_and_read_only(self) -> None:
        for path in sorted((REPO_ROOT / ".github" / "workflows").glob("*.yml")):
            content = path.read_text(encoding="utf-8")
            event_block = re.search(r"(?ms)^on:\n(.*?)^permissions:", content)
            self.assertIsNotNone(event_block, path)
            self.assertIn("workflow_dispatch:", event_block.group(1))
            for event in (
                "schedule:",
                "pull_request:",
                "issues:",
                "push:",
                "workflow_run:",
                "repository_dispatch:",
            ):
                self.assertNotIn(event, event_block.group(1), path)
            self.assertRegex(content, r"(?ms)^permissions:\n  contents: read\s*$")
            self.assertNotRegex(content, r"(?m)^\s*[A-Za-z_-]+:\s*write\s*$")
            self.assertIn("persist-credentials: false", content, path)
            self.assertIn("client-id: ${{ vars.NEXUS_PROJECT_APP_CLIENT_ID }}", content, path)
            self.assertNotIn("app-id:", content, path)
            self.assertNotIn("NEXUS_PROJECT_APP_ID", content, path)
            self.assertNotIn("skip-token-revoke:", content, path)
            self.assertIn("owner: ${{ vars.NEXUS_ORG }}", content, path)
            self.assertIn("repositories: ${{ vars.NEXUS_MANAGEMENT_REPOSITORY }}", content, path)
            observed = set(re.findall(r"(?:vars|secrets)\.([A-Z][A-Z0-9_]+)", content))
            self.assertEqual(
                {
                    "NEXUS_PROJECT_APP_CLIENT_ID",
                    "NEXUS_PROJECT_APP_PRIVATE_KEY",
                    "NEXUS_PROJECT_NUMBER",
                    "NEXUS_ORG",
                    "NEXUS_MANAGEMENT_REPOSITORY",
                },
                observed,
                path,
            )

    def test_external_actions_are_pinned_by_full_sha(self) -> None:
        expected = {
            "actions/checkout": "3d3c42e5aac5ba805825da76410c181273ba90b1",
            "actions/setup-python": "5fda3b95a4ea91299a34e894583c3862153e4b97",
            "actions/upload-artifact": "043fb46d1a93c77aae656e7c1c64a875d1fc6a0a",
            "actions/create-github-app-token": "bcd2ba49218906704ab6c1aa796996da409d3eb1",
        }
        for path in sorted((REPO_ROOT / ".github" / "workflows").glob("*.yml")):
            content = path.read_text(encoding="utf-8")
            uses = re.findall(r"uses:\s*([^@\s]+)@([0-9a-f]{40})\s+#\s+(v[^\s]+)", content)
            self.assertGreaterEqual(len(uses), 4, path)
            for action, sha, version in uses:
                self.assertEqual(expected[action], sha)
                self.assertRegex(version, r"^v\d+\.\d+\.\d+$")

    def test_tests_run_before_report(self) -> None:
        for path in sorted((REPO_ROOT / ".github" / "workflows").glob("*.yml")):
            content = path.read_text(encoding="utf-8")
            self.assertLess(content.index("Run unit and safety tests"), content.index("Generate informative"))

    def test_no_embedded_credentials(self) -> None:
        token_pattern = re.compile(r"(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
        targets = [SCRIPTS_DIR / "backlog_audit.py", *sorted((REPO_ROOT / ".github" / "workflows").glob("*.yml"))]
        for path in targets:
            self.assertIsNone(token_pattern.search(path.read_text(encoding="utf-8")), path)


if __name__ == "__main__":
    unittest.main()
