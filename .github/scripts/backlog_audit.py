#!/usr/bin/env python3
"""Auditor informativo y de solo lectura para el backlog de Nexus Battles VI."""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterable
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


VALID_STORY_POINTS = {1, 2, 3, 5, 8}
PROJECT_ITEM_PAGE_SIZE = 25
PROJECT_FIELD_VALUE_PAGE_SIZE = 50
GITHUB_API_TIMEOUT_SECONDS = 45
QUALITY_FIELDS = {
    "User Story": (
        "Priority",
        "Team",
        "Module",
        "Story Points",
        "User Value",
        "Time Criticality",
        "Risk Reduction",
        "RF Traceability",
        "Story Map Activity",
        "Release Slice",
        "Status",
    ),
    "Enabler": (
        "Priority",
        "Team",
        "Module",
        "Story Points",
        "RF Traceability",
        "Release Slice",
        "Status",
    ),
}
USER_STORY_TEXT_CHECKS = {
    "us_as": ("como",),
    "us_want": ("quiero",),
    "us_for": ("para",),
    "us_context": ("contexto", "escenario de uso"),
    "us_restrictions": ("restricciones", "reglas de negocio"),
    "us_traceability": ("rf-", "rnf-", "trazabilidad"),
    "us_acceptance": ("criterios de aceptación", "dado que"),
    "us_example": ("ejemplo", "caso de prueba"),
    "us_dependencies": ("dependencias", "blocked by", "blocking"),
}
ENABLER_TEXT_CHECKS = {
    "en_objective": ("objetivo técnico",),
    "en_problem": ("problema", "riesgo", "incertidumbre"),
    "en_capability": ("capacidad habilitada",),
    "en_beneficiaries": ("beneficiadas", "beneficiarios"),
    "en_traceability": ("rf-", "rnf-", "rf/rnf"),
    "en_scope": ("alcance",),
    "en_acceptance": ("criterios de aceptación", "criterios técnicos"),
    "en_evidence": ("evidencia",),
    "en_dependencies": ("dependencias", "blocked by", "blocking"),
    "en_risks": ("riesgos y supuestos", "riesgo"),
    "en_rollback": ("reversión", "rollback"),
}
BUG_TEXT_CHECKS = {
    "bug_actual": ("comportamiento actual",),
    "bug_expected": ("comportamiento esperado",),
    "bug_reproduction": ("pasos para reproducir",),
    "bug_evidence": ("evidencia",),
    "bug_environment": ("entorno",),
    "bug_severity": ("impacto", "severidad"),
    "bug_solution": ("verificar la corrección", "criterios de solución"),
    "bug_regression": ("regresión", "regresiones"),
}


class AuditError(RuntimeError):
    """Error controlado que debe detener el workflow."""


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def normalize(value: Any) -> str:
    if value is None:
        return ""
    return " ".join(str(value).casefold().split())


def contains_any(body: Any, terms: Iterable[str]) -> bool:
    normalized = normalize(body)
    return any(normalize(term) in normalized for term in terms)


def progress(message: str) -> None:
    if os.environ.get("NEXUS_AUDIT_PROGRESS") == "1":
        print(f"[nexus-audit] {message}", file=sys.stderr)


def sanitize_graphql_message(message: Any) -> str:
    safe = " ".join(str(message or "Error GraphQL").split())
    safe = re.sub(r"\$[A-Za-z_][A-Za-z0-9_]*", "$REDACTED", safe)
    safe = re.sub(r"(?i)\bauthorization\b[^,;]*", "[REDACTED]", safe)
    safe = re.sub(r"(?i)\bbearer\s+[^\s,;]+", "[REDACTED]", safe)
    safe = re.sub(r"(?i)\b(?:gh_token|github_token|token|private[_ -]?key)\b\s*[:=]\s*[^\s,;]+", "[REDACTED]", safe)
    safe = re.sub(r"(?i)\b(?:body|variables?|headers?)\b\s*[:=]\s*[^\s,;]+", "[REDACTED]", safe)
    safe = re.sub(r"https?://\S+", "[URL_REDACTED]", safe)
    return safe[:300]


def paginate(fetch_page: Callable[[str | None], tuple[list[Any], str | None, bool]]) -> list[Any]:
    """Consume páginas por cursor, detectando ciclos accidentales."""
    cursor: str | None = None
    seen: set[str] = set()
    result: list[Any] = []
    while True:
        nodes, next_cursor, has_next = fetch_page(cursor)
        result.extend(nodes)
        if not has_next:
            return result
        if not next_cursor or next_cursor in seen:
            raise AuditError("La paginación devolvió un cursor inválido o repetido.")
        seen.add(next_cursor)
        cursor = next_cursor


class GitHubClient:
    """Cliente mínimo. REST se limita a GET y GraphQL se limita a documentos query."""

    def __init__(self, token: str, api_url: str = "https://api.github.com") -> None:
        if not token:
            raise AuditError("No existe una credencial de lectura en el entorno.")
        self._token = token
        self._api_url = api_url.rstrip("/")

    def _headers(self) -> dict[str, str]:
        return {
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {self._token}",
            "User-Agent": "nexus-backlog-read-only-audit",
            "X-GitHub-Api-Version": "2026-03-10",
        }

    def get_json(self, path: str, params: dict[str, Any] | None = None) -> Any:
        query = f"?{urlencode(params)}" if params else ""
        request = Request(f"{self._api_url}{path}{query}", headers=self._headers(), method="GET")
        return self._open_json(request)

    def graphql(self, document: str, variables: dict[str, Any]) -> dict[str, Any]:
        if not document.lstrip().startswith("query"):
            raise AuditError("El documento GraphQL no es una consulta de lectura.")
        payload = json.dumps({"query": document, "variables": variables}).encode("utf-8")
        headers = self._headers() | {"Content-Type": "application/json"}
        request = Request(f"{self._api_url}/graphql", data=payload, headers=headers)
        response = self._open_json(request)
        if response.get("errors"):
            messages = "; ".join(sanitize_graphql_message(entry.get("message")) for entry in response["errors"][:3])
            raise AuditError(f"La API GraphQL rechazó la consulta: {messages}")
        return response.get("data", {})

    @staticmethod
    def _open_json(request: Request) -> Any:
        try:
            with urlopen(request, timeout=GITHUB_API_TIMEOUT_SECONDS) as response:
                return json.loads(response.read().decode("utf-8"))
        except TimeoutError as exc:
            raise AuditError("GitHub API excedió el tiempo máximo de respuesta.") from exc
        except HTTPError as exc:
            raise AuditError(f"GitHub API respondió HTTP {exc.code}.") from exc
        except URLError as exc:
            category = re.sub(r"[^A-Za-z0-9_]", "", type(exc.reason).__name__) or "NetworkError"
            raise AuditError(f"GitHub API no disponible temporalmente ({category}).") from exc
        except json.JSONDecodeError as exc:
            raise AuditError("GitHub API devolvió JSON inválido.") from exc

    def rest_pages(self, path: str) -> list[Any]:
        page = 1
        result: list[Any] = []
        while True:
            values = self.get_json(path, {"per_page": 100, "page": page})
            if not isinstance(values, list):
                raise AuditError("Una consulta REST paginada no devolvió una lista.")
            result.extend(values)
            if len(values) < 100:
                return result
            page += 1


PROJECT_METADATA_QUERY = """
query ProjectMetadata($org: String!, $number: Int!, $fieldCursor: String) {
  organization(login: $org) {
    projectV2(number: $number) {
      id
      title
      fields(first: 100, after: $fieldCursor) {
        pageInfo { hasNextPage endCursor }
        nodes {
          __typename
          ... on ProjectV2FieldCommon { id name dataType }
          ... on ProjectV2SingleSelectField {
            options { id name }
          }
          ... on ProjectV2MultiSelectField {
            options: multiSelectOptions { id name }
          }
          ... on ProjectV2IterationField {
            configuration {
              iterations { id title startDate duration }
              completedIterations { id title startDate duration }
            }
          }
        }
      }
    }
  }
}
"""

PROJECT_ITEMS_QUERY = """
query ProjectItems(
  $org: String!
  $number: Int!
  $cursor: String
  $itemPageSize: Int!
  $fieldValuePageSize: Int!
  $includeBody: Boolean!
) {
  organization(login: $org) {
    projectV2(number: $number) {
      items(first: $itemPageSize, after: $cursor) {
        pageInfo { hasNextPage endCursor }
        nodes {
          id
          type
          content {
            __typename
            ... on Issue {
              number title body @include(if: $includeBody) state url
              repository { nameWithOwner }
              issueType { id name }
              parent { number issueType { name } }
            }
            ... on PullRequest {
              number title state url
              repository { nameWithOwner }
            }
          }
          fieldValues(first: $fieldValuePageSize) {
            pageInfo { hasNextPage }
            nodes {
              __typename
              ... on ProjectV2ItemFieldTextValue {
                text
                field { ... on ProjectV2FieldCommon { id name } }
              }
              ... on ProjectV2ItemFieldNumberValue {
                number
                field { ... on ProjectV2FieldCommon { id name } }
              }
              ... on ProjectV2ItemFieldSingleSelectValue {
                name optionId
                field { ... on ProjectV2FieldCommon { id name } }
              }
              ... on ProjectV2ItemFieldIterationValue {
                title startDate duration
                field { ... on ProjectV2FieldCommon { id name } }
              }
              ... on ProjectV2ItemFieldMilestoneValue {
                milestone { title }
                field { ... on ProjectV2FieldCommon { id name } }
              }
              ... on ProjectV2ItemFieldDateValue {
                date
                field { ... on ProjectV2FieldCommon { id name } }
              }
              ... on ProjectV2ItemFieldMultiSelectValue {
                value
                options { id name }
                field { ... on ProjectV2FieldCommon { id name } }
              }
              ... on ProjectV2ItemIssueFieldValue {
                field { ... on ProjectV2FieldCommon { id name } }
                issueFieldValue {
                  __typename
                  ... on IssueFieldDateValue { value }
                  ... on IssueFieldMultiSelectValue {
                    value
                    options { id name }
                  }
                  ... on IssueFieldNumberValue { value }
                  ... on IssueFieldSingleSelectValue {
                    value
                    name
                    optionId
                  }
                  ... on IssueFieldTextValue { value }
                }
              }
            }
          }
        }
      }
    }
  }
}
"""

ISSUES_QUERY = """
query RepositoryIssues($owner: String!, $repo: String!, $cursor: String, $includeBody: Boolean!) {
  repository(owner: $owner, name: $repo) {
    issues(first: 100, after: $cursor, orderBy: {field: CREATED_AT, direction: ASC}) {
      pageInfo { hasNextPage endCursor }
      nodes {
        number title body @include(if: $includeBody) state url
        issueType { id name }
        parent { number issueType { name } }
      }
    }
  }
}
"""


FIELD_NOT_RETURNED = object()
FIELD_SOURCE_PRIORITY = {"project": 1, "issue_field": 2}


def project_value(node: dict[str, Any]) -> Any:
    """Normalize both Project values and organization Issue Field wrappers."""
    value_node = node
    if node.get("__typename") == "ProjectV2ItemIssueFieldValue":
        value_node = node.get("issueFieldValue")
        if not isinstance(value_node, dict):
            return FIELD_NOT_RETURNED
        typename = value_node.get("__typename")
        if typename == "IssueFieldMultiSelectValue":
            options = value_node.get("options")
            if isinstance(options, list):
                return [str(option.get("name") or "") for option in options if isinstance(option, dict)]
        if typename == "IssueFieldSingleSelectValue":
            for key in ("value", "name"):
                if key in value_node and value_node[key] is not None:
                    return value_node[key]
        if typename in {"IssueFieldDateValue", "IssueFieldNumberValue", "IssueFieldTextValue"}:
            return value_node["value"] if "value" in value_node else FIELD_NOT_RETURNED
        return FIELD_NOT_RETURNED

    if node.get("__typename") == "ProjectV2ItemFieldMultiSelectValue":
        options = node.get("options")
        if isinstance(options, list):
            return [str(option.get("name") or "") for option in options if isinstance(option, dict)]
    for key in ("text", "number", "name", "title", "date", "value"):
        if key in value_node and value_node[key] is not None:
            return value_node[key]
    milestone = value_node.get("milestone")
    if isinstance(milestone, dict) and milestone.get("title") is not None:
        return milestone["title"]
    return FIELD_NOT_RETURNED


def field_source(node: dict[str, Any]) -> str:
    return "issue_field" if node.get("__typename") == "ProjectV2ItemIssueFieldValue" else "project"


def merge_field_values(nodes: list[dict[str, Any]]) -> dict[str, Any]:
    """Merge field sources without silently discarding duplicate names."""
    fields: dict[str, Any] = {}
    field_ids: dict[str, str | None] = {}
    field_sources: dict[str, str] = {}
    field_states: dict[str, str] = {}
    field_conflicts: list[dict[str, Any]] = []
    for node in nodes:
        field = node.get("field") or {}
        name = field.get("name")
        if not name:
            continue
        source = field_source(node)
        normalized = project_value(node)
        if normalized is FIELD_NOT_RETURNED:
            field_states[name] = "field_not_returned"
            continue
        if name in fields:
            current_source = field_sources[name]
            current_value = fields[name]
            incoming_key = (FIELD_SOURCE_PRIORITY[source], json.dumps(normalized, ensure_ascii=False, sort_keys=True))
            current_key = (FIELD_SOURCE_PRIORITY[current_source], json.dumps(current_value, ensure_ascii=False, sort_keys=True))
            selected_source = source if incoming_key > current_key else current_source
            field_conflicts.append({
                "name": name,
                "sources": sorted({current_source, source}),
                "selected_source": selected_source,
            })
            if selected_source != source:
                continue
        fields[name] = normalized
        field_ids[name] = field.get("id")
        field_sources[name] = source
        field_states[name] = "field_present" if normalized not in (None, "", []) else "field_empty"
    return {
        "fields": fields,
        "field_ids": field_ids,
        "field_sources": field_sources,
        "field_states": field_states,
        "field_conflicts": sorted(field_conflicts, key=lambda entry: (entry["name"], entry["selected_source"])),
    }


def connection_complete(connection: dict[str, Any]) -> bool:
    page_info = connection.get("pageInfo")
    return isinstance(page_info, dict) and page_info.get("hasNextPage") is False


def load_live(org: str, repo: str, project_number: int, command: str = "quality") -> dict[str, Any]:
    if not org or not repo or project_number <= 0:
        raise AuditError("Faltan --org, --repo o --project-number para el modo live.")
    if command not in {"validate", "quality", "metrics"}:
        raise AuditError("El modo de auditoría live no es válido.")
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    client = GitHubClient(token or "")
    owner, separator, repository = repo.partition("/")
    if not separator:
        owner, repository = org, repo

    project_fields: dict[str, dict[str, Any]] = {}
    project_id = ""
    project_title = ""
    project_fields_complete = False
    include_body = command != "metrics"

    def fetch_metadata(cursor: str | None) -> tuple[list[Any], str | None, bool]:
        nonlocal project_id, project_title, project_fields_complete
        data = client.graphql(PROJECT_METADATA_QUERY, {"org": org, "number": project_number, "fieldCursor": cursor})
        project = (data.get("organization") or {}).get("projectV2")
        if not project:
            raise AuditError("No se encontró el Project solicitado o la App no puede leerlo.")
        project_id = project.get("id") or ""
        project_title = project.get("title") or ""
        field_connection = project.get("fields") or {}
        page_info = field_connection.get("pageInfo") or {}
        has_next = bool(page_info.get("hasNextPage"))
        if not has_next and "hasNextPage" in page_info:
            project_fields_complete = True
        return field_connection.get("nodes") or [], page_info.get("endCursor"), has_next

    for field in paginate(fetch_metadata):
        if field and field.get("name"):
            entry = {
                "name": field["name"],
                "id": field.get("id"),
                "type": field.get("dataType") or field.get("__typename"),
            }
            if isinstance(field.get("options"), list):
                entry["options"] = [
                    {"id": option.get("id"), "name": option.get("name")}
                    for option in field["options"]
                    if isinstance(option, dict)
                ]
            configuration = field.get("configuration")
            if isinstance(configuration, dict):
                entry["iterations"] = [
                    {**iteration, "completed": completed}
                    for key, completed in (("iterations", False), ("completedIterations", True))
                    for iteration in configuration.get(key) or []
                    if isinstance(iteration, dict)
                ]
            project_fields[field["name"]] = entry
    progress("Metadata del Project consultada.")

    item_count = 0

    def fetch_project_items(cursor: str | None) -> tuple[list[Any], str | None, bool]:
        nonlocal item_count
        data = client.graphql(PROJECT_ITEMS_QUERY, {
            "org": org,
            "number": project_number,
            "cursor": cursor,
            "itemPageSize": PROJECT_ITEM_PAGE_SIZE,
            "fieldValuePageSize": PROJECT_FIELD_VALUE_PAGE_SIZE,
            "includeBody": include_body,
        })
        project = (data.get("organization") or {}).get("projectV2")
        if not project:
            raise AuditError("No se encontró el Project solicitado o la App no puede leerlo.")
        connection = project.get("items") or {}
        nodes = connection.get("nodes") or []
        page_info = connection.get("pageInfo") or {}
        item_count += len(nodes)
        progress(f"Página de Project items terminada; acumulado: {item_count}.")
        return nodes, page_info.get("endCursor"), bool(page_info.get("hasNextPage"))

    raw_items = paginate(fetch_project_items)
    deduplicated_items: dict[str, dict[str, Any]] = {}
    for index, raw in enumerate(raw_items):
        stable_key = str(raw.get("id") or f"anonymous-{index}")
        deduplicated_items[stable_key] = raw
    raw_items = list(deduplicated_items.values())

    issue_count = 0

    def fetch_issues(cursor: str | None) -> tuple[list[Any], str | None, bool]:
        nonlocal issue_count
        data = client.graphql(ISSUES_QUERY, {"owner": owner, "repo": repository, "cursor": cursor, "includeBody": include_body})
        repo_data = data.get("repository")
        if not repo_data:
            raise AuditError("No se encontró el repositorio o la App no puede leer sus Issues.")
        connection = repo_data["issues"]
        nodes = connection.get("nodes") or []
        page_info = connection.get("pageInfo") or {}
        issue_count += len(nodes)
        progress(f"Página de Issues terminada; acumulado: {issue_count}.")
        return nodes, page_info.get("endCursor"), bool(page_info.get("hasNextPage"))

    repository_issues = {int(issue["number"]): issue for issue in paginate(fetch_issues)}
    items: list[dict[str, Any]] = []
    project_issue_numbers: set[int] = set()
    dependency_count = 0

    def read_dependencies(number: int) -> dict[str, list[Any]]:
        nonlocal dependency_count
        blocked_by = [entry.get("number") for entry in client.rest_pages(f"/repos/{owner}/{repository}/issues/{number}/dependencies/blocked_by")]
        blocking = [entry.get("number") for entry in client.rest_pages(f"/repos/{owner}/{repository}/issues/{number}/dependencies/blocking")]
        dependency_count += len(blocked_by) + len(blocking)
        return {"blocked_by": blocked_by, "blocking": blocking}

    for raw in raw_items:
        content = raw.get("content") or {}
        kind = content.get("__typename") or raw.get("type") or "Unknown"
        number = content.get("number")
        field_connection = raw.get("fieldValues") or {}
        merged_fields = merge_field_values(field_connection.get("nodes") or [])
        item = {
            "number": number,
            "content_kind": kind,
            "issue_type": ((content.get("issueType") or {}).get("name") if kind == "Issue" else kind),
            "title": content.get("title") or "",
            "body": content.get("body") or "",
            "state": content.get("state") or "",
            "parent": content.get("parent"),
            **merged_fields,
            "field_values_complete": connection_complete(field_connection),
            "dependencies": {"blocked_by": [], "blocking": []},
        }
        if kind == "Issue" and number is not None:
            project_issue_numbers.add(int(number))
            repo_issue = repository_issues.get(int(number), {})
            for key in ("title", "body", "state", "parent"):
                if repo_issue.get(key) is not None:
                    item[key] = repo_issue[key]
            if repo_issue.get("issueType"):
                item["issue_type"] = repo_issue["issueType"].get("name")
            item["dependencies"] = read_dependencies(int(number))
        items.append(item)

    for number, issue in repository_issues.items():
        if number not in project_issue_numbers:
            items.append({
                "number": number,
                "content_kind": "Issue",
                "issue_type": (issue.get("issueType") or {}).get("name"),
                "title": issue.get("title") or "",
                "body": issue.get("body") or "",
                "state": issue.get("state") or "",
                "parent": issue.get("parent"),
                "fields": {},
                "field_ids": {},
                "field_sources": {},
                "field_states": {},
                "field_conflicts": [],
                "field_values_complete": False,
                "dependencies": read_dependencies(number),
            })

    progress(f"Dependencias consultadas; acumulado: {dependency_count}.")

    return {
        "schema_version": 1,
        "generated_at": utc_now(),
        "organization": org,
        "repository": f"{owner}/{repository}",
        "project_number": project_number,
        "project_id": project_id,
        "project_title": project_title,
        "project_fields_complete": project_fields_complete,
        "project_fields": sorted(project_fields.values(), key=lambda entry: (entry["name"], entry.get("id") or "")),
        "items": sorted(items, key=lambda entry: (entry.get("number") is None, entry.get("number") or 0, entry.get("content_kind") or "")),
    }


def load_fixture(path: Path) -> dict[str, Any]:
    try:
        snapshot = json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise AuditError(f"No fue posible leer la fixture: {path}.") from exc
    except json.JSONDecodeError as exc:
        raise AuditError("La fixture contiene JSON inválido.") from exc
    if not isinstance(snapshot.get("items"), list) or not isinstance(snapshot.get("project_fields"), list):
        raise AuditError("La fixture no cumple el esquema mínimo esperado.")
    return snapshot


def type_name(item: dict[str, Any]) -> str:
    return str(item.get("issue_type") or "Sin tipo")


def finding(item: dict[str, Any], check_id: str, severity: str, message: str) -> dict[str, Any]:
    return {
        "issue_number": item.get("number"),
        "issue_type": type_name(item),
        "check_id": check_id,
        "severity": severity,
        "message": message,
    }


def validate_text(item: dict[str, Any]) -> list[dict[str, Any]]:
    checks = USER_STORY_TEXT_CHECKS if type_name(item) == "User Story" else ENABLER_TEXT_CHECKS
    body = item.get("body") or ""
    result = []
    for check_id, terms in checks.items():
        if not contains_any(body, terms):
            result.append(finding(item, check_id, "error", "Falta contenido textual requerido para este control."))
    return result


def run_validate(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    for item in snapshot["items"]:
        if item.get("content_kind") != "Issue":
            continue
        if type_name(item) in {"User Story", "Enabler"}:
            result.extend(validate_text(item))
    return sorted(result, key=lambda row: (row["issue_number"] or 0, row["check_id"]))


def field_definitions(snapshot: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {
        str(field["name"]): field
        for field in snapshot.get("project_fields", [])
        if isinstance(field, dict) and field.get("name")
    }


def field_state(snapshot: dict[str, Any], item: dict[str, Any], name: str) -> tuple[str, Any]:
    definition = field_definitions(snapshot).get(name)
    if definition is None:
        state = "field_unavailable" if snapshot.get("project_fields_complete", True) else "field_not_returned"
        return state, None
    applicable_types = definition.get("applicable_issue_types")
    if isinstance(applicable_types, list) and type_name(item) not in applicable_types:
        return "field_unavailable", None
    fields = item.get("fields") or {}
    if name in fields:
        value = fields[name]
        state = "field_empty" if value is None or value == "" or value == [] else "field_present"
        return state, value
    explicit_state = (item.get("field_states") or {}).get(name)
    if explicit_state == "field_not_returned" or not item.get("field_values_complete", True):
        return "field_not_returned", None
    return "field_empty", None


def require_field(snapshot: dict[str, Any], item: dict[str, Any], name: str) -> list[dict[str, Any]]:
    state, _ = field_state(snapshot, item, name)
    if state == "field_present":
        return []
    check_id = f"field_{re.sub(r'[^a-z0-9]+', '_', name.casefold()).strip('_')}"
    messages = {
        "field_unavailable": "La definición del campo no está disponible o no aplica al Issue Type.",
        "field_not_returned": "La API no devolvió información suficiente para evaluar el campo.",
        "field_empty": "El campo aplica y la consulta fue completa, pero su valor está vacío.",
    }
    message = messages[state]
    return [finding(item, check_id, "warning", message)]


def parent_type(item: dict[str, Any]) -> str:
    parent = item.get("parent") or {}
    value = parent.get("issue_type") or parent.get("issueType") or parent.get("type")
    if isinstance(value, dict):
        return str(value.get("name") or "")
    return str(value or "")


def run_quality(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    for item in snapshot["items"]:
        if item.get("content_kind") != "Issue":
            continue
        kind = type_name(item)
        if kind in {"User Story", "Enabler"}:
            if parent_type(item) != "Epic":
                result.append(finding(item, "parent_epic", "warning", "Falta una Epic padre válida."))
            for name in QUALITY_FIELDS[kind]:
                result.extend(require_field(snapshot, item, name))
            sp_state, sp = field_state(snapshot, item, "Story Points")
            if sp_state == "field_present" and sp not in VALID_STORY_POINTS:
                result.append(finding(item, "story_points_allowed", "error", "Story Points debe pertenecer a la escala permitida y no superar 8."))
            dependencies = item.get("dependencies") or {}
            if not dependencies.get("blocked_by") and not dependencies.get("blocking"):
                result.append(finding(item, "native_dependencies", "info", "No se observaron relaciones nativas Blocked by/Blocking."))
            if kind == "Enabler":
                required_quality_checks = {"en_acceptance", "en_evidence", "en_dependencies"}
                for row in validate_text(item):
                    if row["check_id"] in required_quality_checks:
                        result.append(finding(item, f"quality_{row['check_id']}", "warning", "Falta contenido requerido para evaluar la calidad del Enabler."))
            status = (item.get("fields") or {}).get("Status")
            if status == "Ready":
                for row in validate_text(item):
                    result.append(finding(item, f"dor_{row['check_id']}", "error", "El elemento está Ready y no cumple un control textual de DoR."))
            if status in {"TO-DO", "In Progress", "In Review", "Done"}:
                result.extend(require_field(snapshot, item, "Sprint"))
        elif kind == "Task":
            if parent_type(item) not in {"User Story", "Enabler"}:
                result.append(finding(item, "task_parent", "warning", "La Task requiere Parent User Story o Enabler."))
            result.extend(require_field(snapshot, item, "Team"))
            result.extend(require_field(snapshot, item, "Module"))
            sp_state, _ = field_state(snapshot, item, "Story Points")
            if sp_state == "field_present":
                result.append(finding(item, "task_story_points", "error", "Una Task no debe tener Story Points independientes."))
        elif kind == "Bug":
            for check_id, terms in BUG_TEXT_CHECKS.items():
                if not contains_any(item.get("body") or "", terms):
                    result.append(finding(item, check_id, "warning", "Falta estructura verificable del Bug."))
    return sorted(result, key=lambda row: (row["issue_number"] or 0, row["check_id"]))


def run_metrics(snapshot: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    totals: dict[tuple[str, str], dict[str, float]] = defaultdict(lambda: {"product_velocity": 0, "enablement_completed": 0})
    exclusions: list[dict[str, Any]] = []
    for item in snapshot["items"]:
        kind = type_name(item)
        number = item.get("number")
        fields = item.get("fields") or {}
        reasons: list[str] = []
        if item.get("content_kind") != "Issue" or kind not in {"User Story", "Enabler"}:
            reasons.append("type_not_counted")
        else:
            status_state, status = field_state(snapshot, item, "Status")
            team_state, team = field_state(snapshot, item, "Team")
            sprint_state, sprint = field_state(snapshot, item, "Sprint")
            story_points_state, story_points = field_state(snapshot, item, "Story Points")
            if status_state != "field_present":
                reasons.append(f"status_{status_state}")
            elif status != "Done":
                reasons.append("status_not_done")
            if team_state != "field_present":
                reasons.append("team_missing" if team_state == "field_empty" else f"team_{team_state}")
            if sprint_state != "field_present":
                reasons.append("sprint_missing" if sprint_state == "field_empty" else f"sprint_{sprint_state}")
            if story_points_state != "field_present" or story_points not in VALID_STORY_POINTS:
                reasons.append("story_points_invalid_or_missing")
        if reasons:
            exclusions.extend({
                "issue_number": number,
                "issue_type": kind,
                "exclusion_reason": reason,
            } for reason in reasons)
            continue
        key = (str(team), str(sprint))
        if kind == "User Story":
            totals[key]["product_velocity"] += float(story_points)
        else:
            totals[key]["enablement_completed"] += float(story_points)
    metrics = []
    for (team, sprint), values in sorted(totals.items()):
        product = values["product_velocity"]
        enablement = values["enablement_completed"]
        metrics.append({
            "team": team,
            "sprint": sprint,
            "product_velocity": int(product),
            "enablement_completed": int(enablement),
            "completed_delivery_load": int(product + enablement),
        })
    return metrics, sorted(exclusions, key=lambda row: (row["issue_number"] or 0, row["exclusion_reason"]))


def safe_metadata(snapshot: dict[str, Any], command: str, mode: str, report_only: bool) -> dict[str, Any]:
    return {
        "command": command,
        "generated_at": snapshot.get("generated_at") or utc_now(),
        "mode": mode,
        "organization": snapshot.get("organization") or "",
        "repository": snapshot.get("repository") or "",
        "project_number": snapshot.get("project_number"),
        "project_title": snapshot.get("project_title") or "",
        "report_only": report_only,
    }


def type_counts(snapshot: dict[str, Any]) -> dict[str, int]:
    return dict(sorted(Counter(type_name(item) for item in snapshot["items"] if item.get("content_kind") == "Issue").items()))


def build_report(command: str, snapshot: dict[str, Any], mode: str, report_only: bool) -> dict[str, Any]:
    metadata = safe_metadata(snapshot, command, mode, report_only)
    if command == "metrics":
        metrics, exclusions = run_metrics(snapshot)
        return {"metadata": metadata, "counts_by_type": type_counts(snapshot), "metrics": metrics, "exclusions": exclusions}
    records = run_validate(snapshot) if command == "validate" else run_quality(snapshot)
    severities = dict(sorted(Counter(record["severity"] for record in records).items()))
    return {"metadata": metadata, "counts_by_type": type_counts(snapshot), "counts_by_severity": severities, "findings": records}


def markdown_summary(report: dict[str, Any]) -> str:
    metadata = report["metadata"]
    lines = [
        f"# Informe {metadata['command']}",
        "",
        f"- Fecha de ejecución: {metadata['generated_at']}",
        f"- Organización: {metadata['organization']}",
        f"- Repositorio: {metadata['repository']}",
        f"- Project: {metadata['project_number']} — {metadata['project_title']}",
        f"- Modo: {metadata['mode']}",
        f"- Report-only: {'sí' if metadata['report_only'] else 'no'}",
        "- Declaración: auditoría informativa de solo lectura; no modifica Issues ni Project fields.",
        f"- Artifact: backlog-{metadata['command']}-report (adjunto a la ejecución).",
        "",
        "## Conteos por tipo",
        "",
    ]
    counts = report.get("counts_by_type") or {}
    lines.extend(f"- {name}: {value}" for name, value in counts.items())
    if "findings" in report:
        lines += ["", "## Conteos por severidad", ""]
        severities = report.get("counts_by_severity") or {}
        lines.extend(f"- {name}: {value}" for name, value in severities.items())
        lines += ["", "## Principales controles", "", f"- Hallazgos sanitizados: {len(report['findings'])}", "- Los bodies y comentarios no forman parte del reporte."]
    else:
        lines += ["", "## Métricas", ""]
        if report["metrics"]:
            for row in report["metrics"]:
                lines.append(f"- {row['team']} / {row['sprint']}: Product Velocity={row['product_velocity']}, Enablement Completed={row['enablement_completed']}, Completed Delivery Load={row['completed_delivery_load']}")
        else:
            lines.append("- No existen elementos elegibles; todos los totales son cero.")
        lines += ["", f"- Exclusiones registradas: {len(report['exclusions'])}"]
    return "\n".join(lines) + "\n"


def write_outputs(command: str, report: dict[str, Any], output_dir: Path) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / f"{command}-report.json"
    csv_path = output_dir / f"{command}-report.csv"
    summary_path = output_dir / f"{command}-summary.md"
    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    summary_path.write_text(markdown_summary(report), encoding="utf-8")
    if command == "metrics":
        fieldnames = ("record_type", "team", "sprint", "product_velocity", "enablement_completed", "completed_delivery_load", "issue_number", "issue_type", "exclusion_reason")
        rows = [dict(record_type="metric", **row) for row in report["metrics"]]
        rows += [dict(record_type="exclusion", **row) for row in report["exclusions"]]
    else:
        fieldnames = ("issue_number", "issue_type", "check_id", "severity", "message")
        rows = report["findings"]
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return [summary_path, json_path, csv_path]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Auditoría informativa del backlog de Nexus Battles VI.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    for command in ("validate", "quality", "metrics"):
        child = subparsers.add_parser(command)
        source = child.add_mutually_exclusive_group(required=True)
        source.add_argument("--live", action="store_true")
        source.add_argument("--fixture", type=Path)
        child.add_argument("--org", default="")
        child.add_argument("--repo", default="")
        child.add_argument("--project-number", type=int, default=0)
        child.add_argument("--output-dir", type=Path, required=True)
        child.add_argument("--report-only", action="store_true")
    return parser


def execute(args: argparse.Namespace) -> list[Path]:
    if args.live:
        snapshot = load_live(args.org, args.repo, args.project_number, args.command)
        mode = "live"
    else:
        snapshot = load_fixture(args.fixture)
        mode = "fixture"
        if args.org:
            snapshot["organization"] = args.org
        if args.repo:
            snapshot["repository"] = args.repo
        if args.project_number:
            snapshot["project_number"] = args.project_number
    progress("Generación de reporte.")
    report = build_report(args.command, snapshot, mode, args.report_only)
    return write_outputs(args.command, report, args.output_dir)


def main(argv: list[str] | None = None) -> int:
    try:
        paths = execute(build_parser().parse_args(argv))
    except AuditError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    for path in paths:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
