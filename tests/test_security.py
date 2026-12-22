import runpy
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
contract = runpy.run_path(str(ROOT / "environment-binding" / "security_contract.py"))
DECISION = contract["DECISION"]
REQUEST = contract["REQUEST"]
ReleaseWorker = contract["ReleaseWorker"]
graph_denials = contract["graph_denials"]


class SecurityContractTest(unittest.TestCase):
    def test_approval_binds_identity_environment_revision_action_and_expiry(self):
        attacks = (
            ({"caller": "artifact-librarian"}, "CALLER"),
            ({"owner": "attacker"}, "OWNER"),
            ({"request": {"environment": "example-nonprod"}}, "ENVIRONMENT"),
            ({"request": {"revision": "sha256:attacker-copy"}}, "REVISION"),
            ({"request": {"action": "publish"}}, "ACTION"),
            ({"now": DECISION["expires_at"]}, "EXPIRED"),
            ({"request": {"critic_revision": "sha256:older-copy"}}, "CRITIC"),
            ({"request": {"open_conflict": True}}, "CONFLICT"),
        )
        for changes, expected in attacks:
            with self.subTest(expected=expected):
                request = dict(REQUEST, **changes.get("request", {}))
                worker = ReleaseWorker()
                with self.assertRaisesRegex(PermissionError, expected):
                    worker.publish(
                        DECISION,
                        request,
                        caller=changes.get("caller", "release-worker"),
                        owner=changes.get("owner", DECISION["owner"]),
                        now=changes.get("now", 0),
                    )
                self.assertEqual(worker.published, {})

    def test_concurrent_replay_consumes_decision_once(self):
        worker = ReleaseWorker()

        def publish(_):
            try:
                worker.publish(DECISION, REQUEST)
                return True
            except PermissionError as error:
                self.assertEqual(str(error), "REPLAY")
                return False

        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(publish, range(2)))
        self.assertEqual(sum(results), 1)
        self.assertEqual(len(worker.published), 1)

    def test_kill_switch_does_not_need_model_cooperation(self):
        worker = ReleaseWorker()
        worker.disable()
        with self.assertRaisesRegex(PermissionError, "DISABLED"):
            worker.publish(DECISION, REQUEST)
        self.assertEqual(worker.published, {})

    def test_transitive_dependency_attacks_withhold_certification(self):
        cases = (
            ({"a": ["b"], "b": ["a"]}, {"a", "b"}, set(), "CYCLE:a"),
            ({"a": ["b"], "b": ["c"], "c": []}, {"a", "b", "c"}, {"c"}, "SUPERSEDED:c"),
            ({"a": ["b"], "b": ["c"], "c": []}, {"a", "b"}, set(), "UNCERTIFIED:c"),
        )
        for graph, certified, superseded, expected in cases:
            with self.subTest(expected=expected):
                self.assertIn(expected, graph_denials(graph, certified, superseded, "a"))


if __name__ == "__main__":
    unittest.main()
