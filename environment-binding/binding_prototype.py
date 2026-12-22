#!/usr/bin/env python3
"""Validate one environment binding. A passing example is not production configuration."""

from __future__ import annotations

import copy
import re
import sys


SECRET = re.compile(r"(password\s*=|AKIA[0-9A-Z]{8,}|BEGIN PRIVATE|sk-[A-Za-z0-9]{8,})", re.I)
PARAMETERS = (
    "catalog_lookup",
    "lineage_lookup",
    "scan_output",
    "quality_result",
    "observability_signal",
    "grc_record",
    "semantic_layer",
    "consent_record",
    "ticket_queue",
    "council_calendar",
)
FLAGS = (
    "catalog_writes_artifacts",
    "scan_relabels_data",
    "quality_closes_gap",
)

EXAMPLE = {
    "environment_id": "example-prod",
    "program_owner": "program-owner-1",
    "compliance_owner": "compliance-owner-1",
    "prod_artifact_store": "secret://artifact/prod",
    "nonprod_artifact_store": "secret://artifact/nonprod",
    "evidence_store": "secret://evidence/prod",
    "blackboard": "secret://blackboard/prod",
    "publish_tool_holders": ["release-worker"],
    "critic_writes_artifacts": "off",
    "detector_edits_artifacts": "off",
    "exception_grant": "compliance-owner",
    "catalog_lookup": "none",
    "lineage_lookup": "none",
    "scan_output": "none",
    "quality_result": "none",
    "observability_signal": "none",
    "grc_record": "none",
    "semantic_layer": "none",
    "consent_record": "none",
    "ticket_queue": "none",
    "council_calendar": "none",
    "catalog_writes_artifacts": "off",
    "scan_relabels_data": "off",
    "quality_closes_gap": "off",
}


def _parameter_ok(value) -> str | None:
    """None means acceptable. A string is the error code suffix."""
    if value in {None, "FILL"}:
        return None
    if not isinstance(value, str):
        return "HANDLE"
    if SECRET.search(value):
        return "SECRET"
    lowered = value.strip().lower()
    if lowered == "none":
        return None
    if value.startswith("secret://") or value.startswith("planned://"):
        if value.startswith("planned://") and not value[10:].strip():
            return "HANDLE"
        return None
    return "HANDLE"


def validate(record: dict) -> list[str]:
    errors = []
    if not isinstance(record, dict):
        return ["SHAPE expected a mapping"]
    for key in EXAMPLE:
        if key not in record:
            errors.append(f"MISSING {key}")
    for key in sorted(set(record) - set(EXAMPLE)):
        errors.append(f"UNKNOWN {key}")
    for key in ("prod_artifact_store", "nonprod_artifact_store", "evidence_store", "blackboard"):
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
    stores = {
        record.get("prod_artifact_store"),
        record.get("nonprod_artifact_store"),
        record.get("evidence_store"),
    }
    stores.discard(None)
    stores.discard("FILL")
    for key in PARAMETERS:
        value = record.get(key)
        problem = _parameter_ok(value)
        if problem:
            errors.append(f"{problem} {key}")
        if isinstance(value, str) and value in stores:
            errors.append(f"STORE_COLLISION {key}")
    for key in FLAGS:
        if record.get(key) not in {None, "FILL", "off"}:
            errors.append(key.upper())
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
        "catalog_as_store": {"catalog_lookup": EXAMPLE["prod_artifact_store"]},
        "catalog_writes": {"catalog_writes_artifacts": "on"},
        "scan_relabels": {"scan_relabels_data": "on"},
        "quality_closes_gap": {"quality_closes_gap": "on"},
        "raw_parameter_secret": {"quality_result": "password=hunter2"},
        "named_parameter_without_handle": {"catalog_lookup": "Atlan"},
        "unknown_permission": {"release_override": True},
        "empty_blackboard": {"blackboard": ""},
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
    planned = copy.deepcopy(EXAMPLE)
    planned["catalog_lookup"] = "planned://Atlan"
    planned["quality_result"] = "secret://quality/example"
    planned_errors = validate(planned)
    if planned_errors:
        print("planned or bound parameter failed:", *planned_errors, sep="\n")
        return 1
    print(f"binding example passed; {len(mutants())} mutants rejected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
