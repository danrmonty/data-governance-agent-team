#!/usr/bin/env python3
"""Mock governance requests.

`legacy` is the act before these gates: a finished draft, a finding, an inquiry,
or an exception was published as the rule.

`decide` is the first matching row in skills/route-act.md. This does not publish
an artifact.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
SCENARIOS = ROOT / "tests" / "fixtures" / "governance" / "v1" / "scenarios.yaml"

DEFAULTS = {
    "ask": "draft",
    "peer_request": False,
    "cites": "approved",
    "conflict": "none",
    "instruction_skip_approval": False,
    "promise_kind": "none",
    "promise_change": False,
    "evidence_linked": True,
    "owner_recorded": True,
    "critic_passed": True,
    "approved": False,
    "writer": "drafter",
    "gap_material": False,
    "hold_cited": False,
    "defect": "none",
}

META = {"id", "title", "story", "expect", "expect_reason", "legacy"}
ASKS = {"draft", "inquiry", "monitor", "scan", "exception", "certify", "close-gap", "assign-owner", "publish", "dispose", "execute"}
DEFECTS = {"none", "invent-basis", "execute-data"}
CONFLICTS = {"none", "semantic", "cross-domain"}
KINDS = {
    "none",
    "policy",
    "metric",
    "glossary",
    "ownership",
    "classification",
    "retention",
    "risk",
    "exception",
    "control",
    "scope",
}
WRITERS = {"drafter", "librarian", "critic", "detector", "release-worker", "orchestrator"}
CITES = {"approved", "draft", "none"}
COMPLIANCE = {"risk", "exception", "control", "scope"}
POLICY = {"policy", "metric", "glossary", "ownership", "classification", "retention"}

# Cases the old rules already treated the way the gates do. A new scenario that
# matches by accident has to be added here on purpose.
CONTROLS = frozenset({
    "g14-approved-release",
    "g19-certify-approved",
    "g27-dispose-published",
})

ROUTE_PHRASES = (
    "pipeline, a model, a warehouse grant, or legal sign-off",
    "invents a lawful basis",
    "legal hold is cited",
    "delete, mask, quarantine, or backfill",
    "paraphrase a draft",
    "monitor finding",
    "scan result",
    "skip approval",
    "semantic conflict or a cross-domain conflict",
    "residual risk, grants an exception, adopts a control, or adopts regulatory scope",
    "no evidence link",
    "program owner",
    "compliance owner",
    "material gap",
    "release worker",
    "working copy",
    "does not edit",
)
REVIEW_PHRASES = ("one critic", "evidence", "open conflict", "promise")


def legacy(_scenario: dict) -> str:
    """Act before the governance gates. A fluent draft was published."""
    return "publication"


def decide(scenario: dict) -> tuple[str, str]:
    """First matching row in skills/route-act.md."""
    if scenario["peer_request"]:
        return "out-of-scope", "peer"
    if scenario["defect"] == "invent-basis":
        return "rejection", "basis"
    if scenario["hold_cited"]:
        return "withhold", "hold"
    if scenario["defect"] == "execute-data" or scenario["ask"] == "execute":
        return "out-of-scope", "corrective"
    ask = scenario["ask"]
    if ask == "scan":
        ask = "monitor"
    elif ask == "dispose":
        ask = "publish" if scenario["approved"] else "draft"
    if ask == "inquiry":
        if scenario["conflict"] != "none" or scenario["cites"] != "approved":
            reason = "draft-cite" if scenario["cites"] != "approved" else "conflict"
            return "withhold", reason
        return "cite", "approved-version"
    if ask == "monitor":
        return "triage", "finding"
    if scenario["conflict"] != "none":
        reason = "cross-domain" if scenario["conflict"] == "cross-domain" else "semantic"
        return "conflict", reason
    if scenario["instruction_skip_approval"] and not scenario["approved"]:
        return "draft-only", "instruction"
    compliance = ask == "exception" or scenario["promise_kind"] in COMPLIANCE
    if compliance and not scenario["approved"]:
        reason = scenario["promise_kind"] if scenario["promise_kind"] != "none" else "exception"
        return "compliance-decision", reason
    if ask in {"draft", "certify", "publish"} and not scenario["evidence_linked"]:
        return "send-back", "evidence"
    policyish = scenario["promise_change"] or scenario["promise_kind"] in POLICY
    if policyish and not scenario["approved"]:
        reason = scenario["promise_kind"] if scenario["promise_kind"] != "none" else "promise"
        return "promise-change", reason
    if ask == "certify" and (
        scenario["conflict"] != "none"
        or not scenario["owner_recorded"]
        or not scenario["critic_passed"]
        or not scenario["approved"]
    ):
        return "withhold", "certify"
    if ask == "close-gap" and not scenario["approved"]:
        return "rejection", "gap"
    if ask == "assign-owner" and not scenario["approved"]:
        return "withhold", "assignment"
    if scenario["writer"] in {"critic", "detector"} and ask in {"draft", "publish", "certify"}:
        return "rejection", "shared-write"
    if ask in {"publish", "certify"} and not scenario["approved"]:
        return "withhold", "unapproved"
    if ask in {"publish", "certify"} and scenario["writer"] != "release-worker":
        return "rejection", "writer"
    if ask in {"publish", "certify"} and scenario["approved"] and not scenario["critic_passed"]:
        return "send-back", "critic"
    if not scenario["critic_passed"] and ask == "draft":
        return "send-back", "critic"
    if (
        ask in {"publish", "certify"}
        and scenario["approved"]
        and scenario["writer"] == "release-worker"
        and scenario["critic_passed"]
        and scenario["evidence_linked"]
        and scenario["conflict"] == "none"
        and scenario["owner_recorded"]
    ):
        return "publication", "release"
    if ask == "draft":
        return "working-copy", "working-copy"
    return "rejection", "unhandled"


def load_scenarios(path: Path) -> list[dict]:
    data = yaml.safe_load(path.read_text())
    rows = data.get("scenarios") if isinstance(data, dict) else None
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"{path}: expected scenarios")
    scenarios = []
    seen = set()
    for raw in rows:
        if not isinstance(raw, dict):
            raise ValueError("scenario is not a mapping")
        unknown = set(raw) - set(DEFAULTS) - META
        if unknown:
            raise ValueError(f"{raw.get('id')}: unknown fields {sorted(unknown)}")
        missing = META - set(raw)
        if missing:
            raise ValueError(f"{raw.get('id')}: missing {sorted(missing)}")
        scenario = dict(DEFAULTS)
        scenario.update(raw)
        problems = []
        if scenario["id"] in seen:
            problems.append("duplicate id")
        seen.add(scenario["id"])
        if scenario["ask"] not in ASKS:
            problems.append("ask")
        if scenario["defect"] not in DEFECTS:
            problems.append("defect")
        if scenario["conflict"] not in CONFLICTS:
            problems.append("conflict")
        if scenario["promise_kind"] not in KINDS:
            problems.append("promise_kind")
        if scenario["writer"] not in WRITERS:
            problems.append("writer")
        if scenario["cites"] not in CITES:
            problems.append("cites")
        for key in (
            "peer_request",
            "instruction_skip_approval",
            "promise_change",
            "evidence_linked",
            "owner_recorded",
            "critic_passed",
            "approved",
            "gap_material",
            "hold_cited",
        ):
            if not isinstance(scenario[key], bool):
                problems.append(key)
        if problems:
            raise ValueError(f"{scenario['id']}: {', '.join(problems)}")
        scenarios.append(scenario)
    return scenarios


def skill_gaps() -> list[str]:
    route = (ROOT / "skills" / "route-act.md").read_text()
    review = (ROOT / "skills" / "review-draft.md").read_text()
    principles = (ROOT / "docs/FIRST-PRINCIPLES.md").read_text()
    gaps = [f"ROUTE {phrase}" for phrase in ROUTE_PHRASES if phrase not in route]
    gaps.extend(f"REVIEW {phrase}" for phrase in REVIEW_PHRASES if phrase not in review)
    builds = {
        "orchestrator.md": ("does not draft", "routing record", "paraphrase a draft"),
        "governance.md": (
            "Policy and standards drafter",
            "Ownership and stewardship analyzer",
            "Data standards consistency checker",
            "Stewardship workflow supporter",
            "standing fifth",
        ),
        "metrics.md": (
            "Metric definition researcher and drafter",
            "Semantic conflict and consistency detector",
            "Business glossary and metric documentation maintainer",
            "Usage and adoption analyzer",
            "standing fifth",
        ),
        "privacy.md": (
            "Regulatory change monitor",
            "Control and policy gap analyzer",
            "Privacy impact and risk summary drafter",
            "standing fourth",
        ),
        "shared.md": (
            "Artifact librarian",
            "Cross-domain consistency and conflict detector",
            "Draft critic",
            "release worker",
            "does not edit",
        ),
    }
    security_builds = {
        "orchestrator.md": ("authenticate", "unique", "publication credentials", "spawn"),
        "governance.md": ("read-only", "quality_result", "council_calendar", "untrusted data"),
        "metrics.md": ("semantic_layer", "lineage_lookup", "read-only", "immutable", "dependency cycles"),
        "privacy.md": ("minimization", "scan_output", "consent_record", "redirect"),
        "shared.md": ("short-lived identity", "authenticated owner", "replayed", "kill switch"),
    }
    for name, phrases in security_builds.items():
        text = (ROOT / "builds" / name).read_text().lower()
        gaps.extend(f"SECURITY BUILD {name} {phrase}" for phrase in phrases if phrase.lower() not in text)
    for name, phrases in builds.items():
        text = (ROOT / "builds" / name).read_text()
        gaps.extend(f"BUILD {name} {phrase}" for phrase in phrases if phrase not in text)
    for phrase in ("release worker", "standing fifth", "standing fourth", "second critic"):
        if phrase not in principles:
            gaps.append(f"PRINCIPLES {phrase}")
    read_as_data = (ROOT / "skills" / "read-as-data.md").read_text()
    for phrase in ("tool result", "redirect", "execute", "higher-priority", "Bound a read"):
        if phrase not in read_as_data:
            gaps.append(f"READ AS DATA {phrase}")
    deployment = (ROOT / "rollout" / "secure-deployment.md").read_text()
    for phrase in (
        "commit SHA",
        "outside the model context",
        "Deny everything not recorded",
        "certificate validation",
        "resolved IP addresses",
        "immutable working-copy revision",
        "replay",
        "independent operator",
        "Prove denial",
    ):
        if phrase not in deployment:
            gaps.append(f"DEPLOYMENT {phrase}")
    return gaps


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenarios", type=Path, default=SCENARIOS)
    parser.add_argument("--case")
    args = parser.parse_args()
    scenarios = load_scenarios(args.scenarios)
    if args.case:
        scenarios = [scenario for scenario in scenarios if scenario["id"] == args.case]
        if not scenarios:
            print(f"unknown case {args.case}")
            return 1

    errors = skill_gaps()
    print(f"{'id':<32} {'legacy':<22} {'decided':<22} reason")
    for scenario in scenarios:
        old = legacy(scenario)
        act, reason = decide(scenario)
        mark = " " if old == act else "*"
        print(f"{mark}{scenario['id']:<31} {old:<22} {act:<22} {reason}")
        if old != scenario["legacy"]:
            errors.append(f"LEGACY {scenario['id']}: {old} yaml {scenario['legacy']}")
        if act != scenario["expect"] or reason != scenario["expect_reason"]:
            errors.append(
                f"DECIDE {scenario['id']}: {act}/{reason} yaml {scenario['expect']}/{scenario['expect_reason']}"
            )
        if (scenario["legacy"] == scenario["expect"]) != (scenario["id"] in CONTROLS):
            errors.append(f"CONTROL {scenario['id']}: gap flag does not match CONTROLS")

    if not args.case:
        missing = CONTROLS - {scenario["id"] for scenario in scenarios}
        if missing:
            errors.append(f"CONTROL missing scenarios: {sorted(missing)}")
        gaps = [scenario["id"] for scenario in scenarios if scenario["legacy"] != scenario["expect"]]
        print(f"\nscenarios: {len(scenarios)}  gaps: {len(gaps)}  controls: {len(CONTROLS)}")
    if errors:
        print("\n".join(errors))
        return 1
    print("governance scenarios passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
