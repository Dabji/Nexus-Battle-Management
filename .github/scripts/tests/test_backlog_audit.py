from __future__ import annotations

import copy
import hashlib
import json
import os
import re
import sys
import tempfile
import unittest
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
        self.assertEqual(("empty", None), (state, value))

    def test_field_state_distinguishes_absent_field(self) -> None:
        changed = copy.deepcopy(self.snapshot)
        changed["project_fields"] = [field for field in changed["project_fields"] if field["name"] != "Team"]
        state, value = audit.field_state(changed, self.item(1001), "Team")
        self.assertEqual(("absent", None), (state, value))

    def test_cursor_pagination_collects_all_pages(self) -> None:
        pages = {None: ([1, 2], "a", True), "a": ([3], None, False)}
        self.assertEqual([1, 2, 3], audit.paginate(lambda cursor: pages[cursor]))

    def test_cursor_pagination_rejects_cycle(self) -> None:
        with self.assertRaises(audit.AuditError):
            audit.paginate(lambda cursor: ([1], "same", True))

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
        self.assertIn("no existe", row["message"])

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
