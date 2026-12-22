#!/usr/bin/env python3
"""Write the vocabulary library from this file, tools/notes.py, and tools/curriculum.py.

Re-run from the repository root after a term or a scope change:

    python3 tools/emit_library.py
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from curriculum import CURRICULUM  # noqa: E402
from notes import NOTES  # noqa: E402


SOURCE = (
    "Source: the data-governance term list. This entry records the industry word. "
    "It grants no seat, gate, or write."
)

FACETS = {
    "operating-model": "Operating-model names. The operating-model note wins where the owner has recorded one model.",
    "quality-dimensions": "Measurable characteristics of data. A quality rule note wins where a rule is in force. These names are not reference data.",
    "reference-data": "Shared entity and code-set names. A quality rule note wins where a rule is in force. Building the table that stores a golden record is out of scope. The survivorship standard, once adopted, is a standard.",
    "metadata": "Metadata and catalog names. The artifact store and the glossary win where they speak. A catalog product is not required.",
    "metric-products": "Metric-product names. Metric definitions live in the artifact store. A semantic layer or a metric store is not required.",
    "privacy-instruments": "Laws and legal instruments. The regulatory-scope note wins on what this organization has adopted. Naming a statute does not adopt it.",
    "maturity": "Maturity-model names. A program measure does not publish, certify, or close a gap.",
}


def parse_catalog(text: str) -> dict[str, list[tuple[str, str]]]:
    facet = None
    out: dict[str, list[tuple[str, str]]] = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if "||" not in line:
            facet = line
            out.setdefault(facet, [])
            continue
        if facet is None:
            raise SystemExit(f"term before facet: {line}")
        term, sentence = line.split("||", 1)
        out[facet].append((term.strip(), sentence.strip()))
    return out


def yaml_quote(value: str) -> str:
    if value == "" or re.search(r"[:#{}[\],&*!|>%@`'\"]", value) or value.lower() in {
        "true", "false", "null", "yes", "no",
    }:
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return value


def meta_block(meta: dict, keys: list[str]) -> str:
    lines = []
    for key in keys:
        value = meta[key]
        if isinstance(value, str):
            lines.append(f"{key}: {yaml_quote(value)}")
            continue
        if not value:
            lines.append(f"{key}: []")
            continue
        lines.append(f"{key}:")
        for item in value:
            lines.append(f"  - {yaml_quote(item)}")
    return "\n".join(lines)


def in_force(item: dict) -> str:
    nots = "\n".join(f"- {line}" for line in item["nots"])
    source = item["source"].removeprefix("Source: ")
    return f"""---
{meta_block(item, ["id", "label", "status", "aliases", "retired_aliases", "source_terms", "distinguishes"])}
---

# {item["label"]}

## Definition

{item["definition"]}

## Scope in this org

{item["scope"]}

## Not this term

{nots}

## Source

{source}
"""


def slug(term: str) -> str:
    text = term.lower().replace("'", "").replace("'", "")
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text[:72].strip("-")


def bullets() -> list[str]:
    text = (ROOT / "terms" / "term-list-data-governance.md").read_text()
    return [item.strip() for item in re.findall(r"^- (.+)$", text, re.M)]


def recognized_file(intro: str, entries: list[tuple[str, str]], ids: set[str]) -> str:
    parts = [intro, ""]
    for term, sentence in entries:
        entry_id = slug(term)
        if entry_id in ids:
            entry_id = f"gov-{entry_id}"
        n = 2
        while entry_id in ids:
            entry_id = f"gov-{slug(term)}-{n}"
            n += 1
        ids.add(entry_id)
        parts.append(
            "\n".join(
                [
                    f"## {term}",
                    "",
                    f"id: {entry_id}",
                    "status: recognized",
                    "source_terms:",
                    f"  - {yaml_quote(term)}",
                    "",
                    sentence,
                    "",
                    SOURCE,
                    "",
                ]
            )
        )
    return "\n".join(parts).rstrip() + "\n"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def coverage_guard(curriculum: dict) -> None:
    owned = {term for item in NOTES for term in item["source_terms"]}
    taught = {term for pairs in curriculum.values() for term, _ in pairs}
    listed = set(bullets())
    problems = []
    missing = sorted(listed - owned - taught)
    extra = sorted((owned | taught) - listed)
    overlap = sorted(owned & taught)
    if len(bullets()) != len(listed):
        problems.append("duplicate bullets in the term list")
    if missing:
        problems.append("missing: " + "; ".join(missing))
    if extra:
        problems.append("extra: " + "; ".join(extra))
    if overlap:
        problems.append("overlap: " + "; ".join(overlap))
    if set(FACETS) != set(curriculum):
        problems.append(f"facets {sorted(set(FACETS) ^ set(curriculum))}")
    if problems:
        raise SystemExit("\n".join(problems))


def emit_recognized(ids: set[str]) -> dict[str, str]:
    curriculum = parse_catalog(CURRICULUM)
    coverage_guard(curriculum)
    files = {}
    for facet, intro in FACETS.items():
        path = f"library/data-gov/recognized/{facet}.md"
        files[path] = recognized_file(
            f"# {facet}\n\nRecognized terms. {intro}",
            curriculum[facet],
            ids,
        )
    return files


PROSE = {
    "library/README.md": """# Vocabulary library

The [registry](registry.md) lists every label this team may use. Resolve a label before a plan, a record, a prompt, or a tool call.

## Two statuses

**In force.** A term a build uses as a duty, a gate, a write, or a banned synonym. Governance files are `library/data-gov/in-force/<id>.md`. Shared notes use `library/in-force/<id>.md`. The scope note is the local meaning.

**Recognized.** A term from the term list that an agent may need to read. A recognized term does not create a seat, a gate, or a write. Entries live in `library/data-gov/recognized/`.

## Precedence

1. The in-force scope note is the local meaning. The industry sentence applies only where that note is silent.
2. The [orchestrator build](../builds/orchestrator.md), the [governance build](../builds/governance.md), the [metric build](../builds/metrics.md), the [privacy build](../builds/privacy.md), and the [shared-worker build](../builds/shared.md) assign duties. A recognized term does not assign a seat. A skill does not assign a seat.
3. If a build or a skill conflicts with a scope note, stop the affected action. The orchestrator records the conflict. The responsible owner resolves it.
4. Retired labels are in [retired-labels.md](retired-labels.md).

## What this library does not do

The library does not install a catalog, a metric store, a GRC tool, or a consent platform. It does not add a seat because a word appears on the term list. It does not adopt a statute because the statute is named.

## Validate

From the repository root, after [setup](../README.md#run-the-checks):

```bash
python3 library/check_coverage.py
```

Exit 0 means every source bullet has one owner, every id is unique, and every registry row opens the right file.
""",
    "library/data-gov/README.md": """# Governance vocabulary

In-force notes in this folder are duties, gates, and writes for the governance program. Recognized notes are the rest of the term list. A recognized note grants no seat.

Shared notes that every group uses live in [../in-force/](../in-force/).
""",
    "library/retired-labels.md": """# Retired labels

Do not write these labels in a prompt, a blackboard record, an artifact, or a tool argument. Use the preferred label.

| Retired label | Preferred label | Id |
| --- | --- | --- |
| Single source of truth | name the store | `blackboard` |
| gold | approved version | `approved-version` |
| production alias | approved version | `approved-version` |
| gold promotion | publication | `approved-version` |
| chief data officer | program owner | `program-owner` |
| Chief Data Officer | program owner | `program-owner` |
| CDO | program owner | `program-owner` |
""",
}


def write_registry() -> None:
    spec = importlib.util.spec_from_file_location("cov", ROOT / "library" / "check_coverage.py")
    cov = importlib.util.module_from_spec(spec)
    sys.modules["cov"] = cov
    spec.loader.exec_module(cov)
    errors: list[str] = []
    entries = cov.vocabulary([cov.LIB, cov.LIB / "data-gov"], errors)
    by_id = {}
    for entry in entries:
        if entry.id in by_id:
            errors.append(f"DUP_ID {entry.id}")
        by_id[entry.id] = entry
    retired = cov.retired_labels(by_id, errors)
    expected = cov.expected_rows(entries, by_id, errors, retired)
    if errors:
        raise SystemExit("registry inputs invalid:\n" + "\n".join(errors))
    lines = ["# Governance vocabulary", "", "| Label | Status | File |", "| --- | --- | --- |"]
    for label in sorted(expected, key=str.casefold):
        target = expected[label]
        lines.append(f"| {label} | {target.status} | `{target.ref}` |")
    write(ROOT / "library" / "registry.md", "\n".join(lines) + "\n")


def main() -> int:
    ids = set()
    files: dict[str, str] = {}
    for item in NOTES:
        if item["id"] in ids:
            raise SystemExit(f"duplicate id {item['id']}")
        ids.add(item["id"])
        files[f"{item['folder']}/{item['id']}.md"] = in_force(item)
    files.update(emit_recognized(ids))
    files.update(PROSE)
    for rel, text in files.items():
        write(ROOT / rel, text)
    write_registry()
    print(f"wrote {len(files)} files plus the registry")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
