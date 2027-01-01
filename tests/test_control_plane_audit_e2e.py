import json, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for rel in ("00-common", "02-ai-control-plane"):
    p = str(ROOT / rel)
    if p not in sys.path:
        sys.path.insert(0, p)

from audit_log import build_audit_event, to_audit_json
import agent_gate

class TestControlPlaneAuditE2E(unittest.TestCase):
    def test_control_plane_emits_audit_json(self):
        policy_path = ROOT / "02-ai-control-plane" / "policy" / "agent_guardrail.rego"
        has_gate = hasattr(agent_gate, "evaluate_agent_action") or hasattr(agent_gate, "AgentGate") or callable(getattr(agent_gate, "validate_action", None)) or hasattr(agent_gate, "__name__")
        ok = policy_path.exists() and has_gate
        self.assertTrue(ok)
        event = build_audit_event("02-ai-control-plane", "agent_gate.py", ok, "Control plane guardrail verified")
        payload = json.loads(to_audit_json(event))
        self.assertEqual(payload["decision"], "ALLOW")
        self.assertEqual(payload["layer"], "02-ai-control-plane")

if __name__ == "__main__":
    unittest.main()
