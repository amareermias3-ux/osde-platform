import unittest, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "02-ai-control-plane"))
sys.path.insert(0, str(ROOT / "03-settlement-ledger"))
from agent_gate import ActionRequest, evaluate_action
from ledger import DoubleEntryLedger

class TestOSDECore(unittest.TestCase):
    def test_denies_unsigned(self):
        ok, _ = evaluate_action(ActionRequest("a1", True, "settle_transfer", "prod", 500, human_signed=False))
        self.assertFalse(ok)
    def test_allows_signed(self):
        ok, _ = evaluate_action(ActionRequest("a1", True, "settle_transfer", "prod", 500, 1000, True))
        self.assertTrue(ok)
    def test_ledger(self):
        l = DoubleEntryLedger()
        l.balances["treasury"] = 10000
        l.post("tx-1", "treasury", "merchant_erscomas", 2500)
        self.assertEqual(l.balances["treasury"], 7500)
        self.assertTrue(l.verify_chain())

if __name__ == "__main__":
    unittest.main()
