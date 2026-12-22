import unittest
from pathlib import Path

import yaml

from rollout.bind import load_ports, next_question as bind_question
from rollout.catalog import chain, filled, load
from rollout.deployment import blank, next_question
from rollout.infrastructure import first_gap


ROOT = Path(__file__).resolve().parents[1]


class RolloutTest(unittest.TestCase):
    def test_governance_program_stops_before_metrics_privacy_and_agents(self):
        names = chain("governance-program")
        self.assertLess(names.index("policy-lifecycle"), names.index("standards"))
        self.assertIn("critic-and-librarian", names)
        self.assertIn("stewardship-workflow", names)
        for blocked in (
            "certification",
            "regulatory-scope",
            "pia-drafts",
            "agent-runtime",
            "continuous-monitoring",
            "metric-definitions",
        ):
            self.assertNotIn(blocked, names)

    def test_metric_program_needs_an_owner_and_a_glossary(self):
        names = chain("metric-program")
        self.assertLess(names.index("ownership-model"), names.index("glossary"))
        self.assertLess(names.index("glossary"), names.index("metric-definitions"))
        self.assertLess(names.index("metric-definitions"), names.index("certification"))
        self.assertIn("critic-and-librarian", names)
        self.assertNotIn("pia-drafts", names)
        self.assertNotIn("agent-runtime", names)

    def test_privacy_program_uses_the_policy_it_controls(self):
        names = chain("privacy-program")
        self.assertLess(names.index("classification"), names.index("regulatory-scope"))
        self.assertLess(names.index("policy-lifecycle"), names.index("control-framework"))
        self.assertIn("regulatory-monitor", names)
        self.assertNotIn("certification", names)
        self.assertNotIn("agent-runtime", names)

    def test_inquiry_does_not_open_a_drafting_group(self):
        names = chain("inquiry-only")
        self.assertIn("artifact-store", names)
        for blocked in ("policy-lifecycle", "metric-definitions", "critic-and-librarian", "pia-drafts"):
            self.assertNotIn(blocked, names)

    def test_full_program_includes_the_three_and_not_the_agent_runtime(self):
        names = chain("governed-program")
        for needed in (
            "governance-program",
            "metric-program",
            "privacy-program",
            "continuous-monitoring",
            "critic-and-librarian",
            "consistency-detector",
        ):
            self.assertIn(needed, names)
        self.assertNotIn("agent-runtime", names)

    def test_agent_runtime_is_selected_by_name(self):
        names = chain("agent-evaluation")
        self.assertIn("agent-runtime", names)
        self.assertNotIn("governed-program", names)

    def test_blank_plan_asks_for_the_outcome(self):
        plan = yaml.safe_load((ROOT / "rollout" / "deployment.yaml").read_text())
        self.assertEqual(next_question(plan), "What do you want someone to be able to do?")

    def test_example_asks_the_mandate_question(self):
        plan = yaml.safe_load((ROOT / "rollout" / "deployment.example.yaml").read_text())
        self.assertEqual(next_question(plan), load()["mandate"]["question"])

    def test_skip_is_not_evidence(self):
        self.assertFalse(filled("Skip"))
        self.assertFalse(filled("not sure"))
        plan = blank("governance-program")
        plan["features"]["mandate"]["decision_owner"] = "Skip"
        self.assertEqual(next_question(plan), load()["mandate"]["question"])

    def test_answered_mandate_moves_forward(self):
        plan = blank("inquiry-only")
        plan["features"]["mandate"]["decision_owner"] = "sponsor-1"
        self.assertEqual(next_question(plan), load()["project-records"]["question"])

    def test_infrastructure_gap_is_the_first_missing_evidence(self):
        worksheet = {
            "target": "inquiry-only",
            "features": {"mandate": {"evidence": "trial-1"}},
        }
        self.assertEqual(first_gap(worksheet), "project-records")

    def test_catalog_names_the_program_outcomes(self):
        features = load()
        for name in ("inquiry-only", "governance-program", "metric-program", "privacy-program", "governed-program"):
            self.assertIn(name, features)

    def test_blank_bind_asks_for_the_port(self):
        sheet = yaml.safe_load((ROOT / "rollout" / "bind.yaml").read_text())
        question = bind_question(sheet)
        self.assertIn("Which job is this pass binding?", question)
        self.assertIn("catalog_lookup", question)

    def test_unlisted_product_uses_the_same_pass(self):
        sheet = {
            "port": "catalog_lookup",
            "service": "Internal asset register",
            "availability": "available",
            "handle": "secret://catalog/internal",
            "evidence": "resolved asset-1; draft glossary withheld",
        }
        question = bind_question(sheet)
        self.assertIn("Internal asset register", question)
        self.assertIn("read-only tool", question)

    def test_planned_product_is_not_availability(self):
        sheet = {
            "port": "quality_result",
            "service": "Great Expectations",
            "availability": "planned",
            "handle": "FILL",
            "evidence": "FILL",
        }
        question = bind_question(sheet)
        self.assertIn("planned://Great Expectations", question)
        self.assertIn("does not install", question)

    def test_product_name_is_not_a_port(self):
        sheet = {"port": "Atlan", "service": "FILL", "availability": "FILL", "handle": "FILL", "evidence": "FILL"}
        question = bind_question(sheet)
        self.assertIn("not a port", question)

    def test_each_named_tool_has_a_first_port(self):
        ports = load_ports()
        first_ports = {
            "Atlan": "catalog_lookup",
            "Alation": "catalog_lookup",
            "Collibra": "catalog_lookup",
            "Microsoft Purview": "catalog_lookup",
            "DataHub": "catalog_lookup",
            "OpenMetadata": "catalog_lookup",
            "Databricks Unity Catalog": "catalog_lookup",
            "Snowflake Horizon Catalog": "catalog_lookup",
            "Great Expectations": "quality_result",
            "dbt tests": "quality_result",
            "Soda": "quality_result",
            "Monte Carlo": "observability_signal",
            "Bigeye": "observability_signal",
            "Anomalo": "observability_signal",
        }
        text = (ROOT / "rollout" / "bind-service.md").read_text()
        for product, port in first_ports.items():
            with self.subTest(product=product):
                self.assertIn(product, text)
                self.assertIn(port, ports)
                sheet = {
                    "port": port,
                    "service": product,
                    "availability": "available",
                    "handle": f"secret://{port}/example",
                    "evidence": f"{product} trial observed",
                }
                question = bind_question(sheet)
                self.assertIn(product, question)
                self.assertIn(port, question)

    def test_none_adds_no_tool(self):
        sheet = {
            "port": "scan_output",
            "service": "none",
            "availability": "FILL",
            "handle": "FILL",
            "evidence": "FILL",
        }
        question = bind_question(sheet)
        self.assertIn("No tool is added", question)


if __name__ == "__main__":
    unittest.main()
