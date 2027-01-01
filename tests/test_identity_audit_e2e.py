import json, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for rel in ("00-common", "01-identity"):
    p = str(ROOT / rel)
    if p not in sys.path:
        sys.path.insert(0, p)

from audit_log import build_audit_event, to_audit_json
import identity_gate

class TestIdentityAuditE2E(unittest.TestCase):
    def test_identity_module_emits_audit_json(self):
        has_token = hasattr(identity_gate, "IdentityToken")
        self.assertTrue(has_token)
        event = build_audit_event("01-identity", "identity_gate.py", has_token, "IdentityToken available")
        payload = json.loads(to_audit_json(event))
        self.assertEqual(payload["decision"], "ALLOW")
        self.assertEqual(payload["layer"], "01-identity")

if __name__ == "__main__":
    unittest.main()
