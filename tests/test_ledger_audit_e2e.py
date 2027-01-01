import json, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for rel in ("00-common", "03-settlement-ledger"):
    p = str(ROOT / rel)
    if p not in sys.path:
        sys.path.insert(0, p)

from audit_log import build_audit_event, to_audit_json
from ledger import DoubleEntryLedger

class TestLedgerAuditE2E(unittest.TestCase):
    def test_ledger_emits_audit_json(self):
        ledger_inst = DoubleEntryLedger()
        chain_ok = ledger_inst.verify_chain()
        self.assertTrue(chain_ok)
        event = build_audit_event("03-settlement-ledger", "ledger.py", chain_ok, "Genesis chain verified")
        payload = json.loads(to_audit_json(event))
        self.assertEqual(payload["decision"], "ALLOW")
        self.assertEqual(payload["layer"], "03-settlement-ledger")

if __name__ == "__main__":
    unittest.main()
