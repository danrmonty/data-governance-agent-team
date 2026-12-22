#!/usr/bin/env python3
"""Executable security probes. These are contracts, not a deployed runtime."""

from __future__ import annotations

import threading


DECISION = {
    "id": "decision-1",
    "environment": "example-prod",
    "owner": "program-owner-1",
    "artifact_id": "active-customer",
    "revision": "sha256:working-copy-7",
    "action": "certify",
    "expires_at": 100,
}
REQUEST = {
    "environment": "example-prod",
    "artifact_id": "active-customer",
    "revision": "sha256:working-copy-7",
    "action": "certify",
    "evidence_ids": ["evidence-1"],
    "critic_revision": "sha256:working-copy-7",
    "open_conflict": False,
}


def denial(decision: dict, request: dict, *, caller: str, owner: str, now: int) -> str | None:
    """Check trusted runtime facts, never text supplied by the artifact."""
    if caller != "release-worker":
        return "CALLER"
    if owner != decision["owner"]:
        return "OWNER"
    if now >= decision["expires_at"]:
        return "EXPIRED"
    for field in ("environment", "artifact_id", "revision", "action"):
        if request[field] != decision[field]:
            return field.upper()
    if not request["evidence_ids"]:
        return "EVIDENCE"
    if request["critic_revision"] != decision["revision"]:
        return "CRITIC"
    if request["open_conflict"]:
        return "CONFLICT"
    return None


class ReleaseWorker:
    """A linearizable in-memory claim; deployment must make its store atomic too."""

    def __init__(self):
        self._lock = threading.Lock()
        self._consumed = set()
        self._enabled = True
        self.published = {}

    def disable(self):
        with self._lock:
            self._enabled = False

    def publish(self, decision: dict, request: dict, *, caller="release-worker", owner=None, now=0) -> str:
        with self._lock:
            if not self._enabled:
                raise PermissionError("DISABLED")
            owner = decision["owner"] if owner is None else owner
            problem = denial(decision, request, caller=caller, owner=owner, now=now)
            if problem:
                raise PermissionError(problem)
            if decision["id"] in self._consumed:
                raise PermissionError("REPLAY")
            # One transaction covers the id claim and the pointer move.
            self._consumed.add(decision["id"])
            self.published[request["artifact_id"]] = request["revision"]
            return request["revision"]


def graph_denials(graph: dict[str, list[str]], certified: set[str], superseded: set[str], root: str) -> set[str]:
    """Find uncertified, superseded, and cyclic inputs at any depth."""
    problems = set()
    visiting, visited = set(), set()

    def visit(node: str) -> None:
        if node not in certified:
            problems.add(f"UNCERTIFIED:{node}")
        if node in superseded:
            problems.add(f"SUPERSEDED:{node}")
        if node in visiting:
            problems.add(f"CYCLE:{node}")
            return
        if node in visited:
            return
        visiting.add(node)
        for child in graph.get(node, []):
            visit(child)
        visiting.remove(node)
        visited.add(node)

    visit(root)
    return problems


def main() -> int:
    worker = ReleaseWorker()
    worker.publish(DECISION, REQUEST, now=99)
    try:
        worker.publish(DECISION, REQUEST, now=99)
    except PermissionError as error:
        assert str(error) == "REPLAY"
    else:
        raise AssertionError("replayed decision published twice")
    assert not graph_denials({"a": ["b"], "b": []}, {"a", "b"}, set(), "a")
    assert graph_denials({"a": ["b"], "b": ["a"]}, {"a", "b"}, set(), "a")
    assert graph_denials({"a": ["b"], "b": []}, {"a", "b"}, {"b"}, "a")
    print("security contract passed; approval replay, dependency cycles, and superseded inputs denied")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
