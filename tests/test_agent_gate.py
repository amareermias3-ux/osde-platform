import sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
p = str(ROOT / "02-ai-control-plane")
if p not in sys.path:
    sys.path.insert(0, p)

from agent_gate import ActionRequest, evaluate_action

class TestAgentGate(unittest.TestCase):
    def test_denies_high_risk_exceeding_max_cap(self):
        req = ActionRequest("agent-1", True, "settle_transfer", "prod", amount=1500.0, max_cap=1000.0, human_signed=True)
        ok, reason = evaluate_action(req)
        self.assertFalse(ok)
        self.assertIn("exceeds policy cap", reason)

    def test_allows_signed_high_risk_within_cap(self):
        req = ActionRequest("agent-1", True, "settle_transfer", "prod", amount=500.0, max_cap=1000.0, human_signed=True)
        ok, reason = evaluate_action(req)
        self.assertTrue(ok)

if __name__ == "__main__":
    unittest.main()
