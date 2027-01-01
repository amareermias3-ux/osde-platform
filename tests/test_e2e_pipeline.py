import json, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for rel in ("00-common", "05-edge-ot-bridge"):
    p = str(ROOT / rel)
    if p not in sys.path:
        sys.path.insert(0, p)

from audit_log import build_audit_event, to_audit_json
from ot_guard import OtCommand, evaluate_ot_command

class TestE2EPipeline(unittest.TestCase):
    def test_ot_decision_emits_audit_json(self):
        cmd = OtCommand("plc-1", "grid-substation-a", "close_breaker", True, True)
        allowed, reason = evaluate_ot_command(cmd, {"grid-substation-a"})
        event = build_audit_event("05-edge-ot-bridge", "ot_guard.py", allowed, reason)
        payload = json.loads(to_audit_json(event))
        self.assertTrue(allowed)
        self.assertEqual(payload["decision"], "ALLOW")
        self.assertEqual(payload["reason"], reason)

if __name__ == "__main__":
    unittest.main()
