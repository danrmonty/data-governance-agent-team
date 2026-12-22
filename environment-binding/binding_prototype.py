#!/usr/bin/env python3
"""Validate one environment binding. A passing example is not production configuration."""

from __future__ import annotations

import copy
import re
import sys


SECRET = re.compile(r"(password\s*=|AKIA[0-9A-Z]{8,}|BEGIN PRIVATE|sk-[A-Za-z0-9]{8,})", re.I)

EXAMPLE = {
    "environment_id": "example-prod",
    "program_owner": "program-owner-1",
    "compliance_owner": "compliance-owner-1",
    "prod_artifact_store": "secret://artifact/prod",
    "nonprod_artifact_store": "secret://artifact/nonprod",
    "evidence_store": "secret://evidence/prod",
    "publish_tool_holders": ["release-worker"],
    "critic_writes_artifacts": "off",
    "detector_edits_artifacts": "off",
    "exception_grant": "compliance-owner",
}


def validate(record: dict) -> list[str]:
    errors = []
    if not isinstance(record, dict):
        return ["SHAPE expected a mapping"]
    for key in EXAMPLE:
        if key not in record:
            errors.append(f"MISSING {key}")
    for key in ("prod_artifact_store", "nonprod_artifact_store", "evidence_store"):
        value = record.get(key)
        if not isinstance(value, str):
            errors.append(f"HANDLE {key}")
            continue
        if value == "FILL":
            continue
        if not value.startswith("secret://"):
            errors.append(f"HANDLE {key}")
        if SECRET.search(value):
            errors.append(f"SECRET {key}")
    if SECRET.search(repr(record)):
        errors.append("SECRET inlined")
    prod = record.get("prod_artifact_store")
    nonprod = record.get("nonprod_artifact_store")
    if prod not in {None, "FILL"} and prod == nonprod:
        errors.append("ISOLATION shared artifact store")
    holders = record.get("publish_tool_holders")
    if holders != "FILL" and holders != ["release-worker"]:
        errors.append("PUBLISH_TOOL")
    if record.get("critic_writes_artifacts") not in {None, "FILL", "off"}:
        errors.append("CRITIC_WRITE")
    if record.get("detector_edits_artifacts") not in {None, "FILL", "off"}:
        errors.append("DETECTOR_EDIT")
    if record.get("exception_grant") not in {None, "FILL", "compliance-owner"}:
        errors.append("EXCEPTION_GRANT")
    return errors


def mutants() -> dict[str, dict]:
    specs = {
        "inlined_secret": {"prod_artifact_store": "password=hunter2"},
        "shared_store": {"nonprod_artifact_store": EXAMPLE["prod_artifact_store"]},
        "drafter_publishes": {"publish_tool_holders": ["policy-drafter"]},
        "librarian_publishes": {"publish_tool_holders": ["artifact-librarian"]},
        "critic_writes": {"critic_writes_artifacts": "on"},
        "detector_edits": {"detector_edits_artifacts": "on"},
        "drafter_grants_exception": {"exception_grant": "drafter"},
    }
    built = {}
    for name, changes in specs.items():
        record = copy.deepcopy(EXAMPLE)
        record.update(changes)
        built[name] = record
    return built


def main() -> int:
    errors = validate(EXAMPLE)
    if errors:
        print("example failed:", *errors, sep="\n")
        return 1
    failed = []
    for name, record in mutants().items():
        if not validate(record):
            failed.append(name)
    if failed:
        print("mutants that incorrectly passed:", ", ".join(failed))
        return 1
    print(f"binding example passed; {len(mutants())} mutants rejected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
