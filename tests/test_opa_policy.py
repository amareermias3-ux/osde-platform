import unittest
from pathlib import Path

class TestOpaPolicy(unittest.TestCase):
    def test_policy_file_exists_and_has_package(self):
        policy_path = Path(__file__).resolve().parents[1] / "02-ai-control-plane" / "policy" / "agent_guardrail.rego"
        self.assertTrue(policy_path.exists(), "agent_guardrail.rego missing")
        content = policy_path.read_text(encoding="utf-8")
        self.assertIn("package ", content)

if __name__ == "__main__":
    unittest.main()
