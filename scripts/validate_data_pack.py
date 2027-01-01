#!/usr/bin/env python3
"""Validate every community data-pack JSON file, schema and registry cross-reference."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "DATA-PACK"
SCHEMA_DIR = DATA / "schemas"
EXAMPLE_DIR = DATA / "examples"
REGISTRY_DIR = DATA / "registries"

EXAMPLE_SCHEMA_PAIRS = {
    "task.example.json": "task.schema.json",
    "evidence.example.json": "evidence.schema.json",
    "research-record.example.json": "research-record.schema.json",
    "decision.example.json": "decision.schema.json",
}
REGISTRY_FILES = {
    "projects": "projects.json",
    "workstreams": "workstreams.json",
    "roles": "roles.json",
    "labels": "labels.json",
}


def load_json(path: Path):
    try:
        with path.open("r", encoding="utf-8") as stream:
            return json.load(stream)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"{path.relative_to(ROOT)}: {exc}") from exc


def fail(message: str) -> None:
    raise ValueError(message)


def validate_data_pack() -> None:
    json_files = sorted(DATA.rglob("*.json"))
    if not json_files:
        fail("No JSON files found in DATA-PACK")

    documents = {path: load_json(path) for path in json_files}
    print(f"JSON syntax: {len(documents)} files parsed")

    schemas = {}
    schema_files = sorted(SCHEMA_DIR.glob("*.schema.json"))
    if len(schema_files) != 4:
        fail(f"Expected 4 JSON Schemas; found {len(schema_files)}")
    for path in schema_files:
        schema = documents[path]
        Draft202012Validator.check_schema(schema)
        schemas[path.name] = schema
    print(f"JSON Schema meta-validation: {len(schemas)} schemas valid")

    if set(EXAMPLE_SCHEMA_PAIRS) != {p.name for p in EXAMPLE_DIR.glob("*.example.json")}:
        found = sorted(p.name for p in EXAMPLE_DIR.glob("*.example.json"))
        fail(f"Example inventory mismatch: expected {sorted(EXAMPLE_SCHEMA_PAIRS)}, found {found}")

    for example_name, schema_name in sorted(EXAMPLE_SCHEMA_PAIRS.items()):
        path = EXAMPLE_DIR / example_name
        instance = documents[path]
        validator = Draft202012Validator(
            schemas[schema_name], format_checker=FormatChecker()
        )
        errors = sorted(
            validator.iter_errors(instance),
            key=lambda error: (tuple(str(part) for part in error.absolute_path), error.message),
        )
        if errors:
            details = "; ".join(
                f"{list(error.absolute_path)}: {error.message}" for error in errors
            )
            fail(f"{example_name} does not satisfy {schema_name}: {details}")
        print(f"Schema validation: {example_name} -> {schema_name}: PASS")

    registries = {}
    for key, filename in REGISTRY_FILES.items():
        path = REGISTRY_DIR / filename
        if path not in documents:
            fail(f"Missing registry file: {path.relative_to(ROOT)}")
        registries[key] = documents[path]

    projects = registries["projects"].get("projects")
    workstreams = registries["workstreams"].get("workstreams")
    roles = registries["roles"].get("roles")
    labels = registries["labels"].get("labels")
    if not all(isinstance(value, list) for value in (projects, workstreams, roles, labels)):
        fail("Registry collection fields must all be arrays")

    if any(not isinstance(item, dict) for collection in (projects, workstreams, roles) for item in collection):
        fail("Project, workstream and role registry entries must be objects")

    def unique_ids(items, key, label):
        values = [item.get(key) for item in items]
        if any(not isinstance(value, str) or not value for value in values):
            fail(f"{label} contains a missing or invalid {key}")
        if len(values) != len(set(values)):
            fail(f"{label} contains duplicate {key} values")
        return set(values)

    project_ids = unique_ids(projects, "id", "projects registry")
    unique_ids(workstreams, "id", "workstreams registry")
    unique_ids(roles, "id", "roles registry")
    if any(not isinstance(label, str) for label in labels):
        fail("labels registry contains non-string labels")
    if len(labels) != len(set(labels)):
        fail("labels registry contains duplicate labels")

    format_checker = FormatChecker()
    for project in projects:
        url = project.get("url")
        if not isinstance(url, str):
            fail(f"Project {project.get('id')} has no URL")
        try:
            format_checker.check(url, "uri")
        except Exception as error:
            fail(f"Project {project.get('id')} has invalid URL: {error}")

    for workstream in workstreams:
        references = workstream.get("projects", [])
        if not isinstance(references, list) or any(not isinstance(ref, str) for ref in references):
            fail(f"Workstream {workstream.get('id')} projects must be an array of project IDs")
        unknown = sorted(set(references) - project_ids)
        if unknown:
            fail(f"Workstream {workstream.get('id')} references unknown projects: {unknown}")

    print(
        "Registry integrity: "
        f"{len(projects)} projects, {len(workstreams)} workstreams, "
        f"{len(roles)} roles, {len(labels)} labels; cross-references PASS"
    )


if __name__ == "__main__":
    try:
        validate_data_pack()
    except ValueError as error:
        print(f"DATA-PACK VALIDATION FAILED: {error}", file=sys.stderr)
        raise SystemExit(1)
    print("DATA-PACK VALIDATION PASSED")
