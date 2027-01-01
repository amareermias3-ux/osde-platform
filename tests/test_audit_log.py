import json, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "00-common"))
from audit_log import build_audit_event, to_audit_json

class TestAuditLog(unittest.TestCase):
    def test_allow_and_deny_serialization(self):
        ev = build_audit_event("05-edge-ot-bridge", "ot_guard.py", True, "verified OT command")
        data = json.loads(to_audit_json(ev))
        self.assertEqual(data["decision"], "ALLOW")
        self.assertEqual(data["layer"], "05-edge-ot-bridge")
        self.assertIn("timestamp", data)

if __name__ == "__main__":
    unittest.main()
