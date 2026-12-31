import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "05-edge-ot-bridge"))
from ot_guard import OtCommand, evaluate_ot_command

class TestOtGuard(unittest.TestCase):
    def test_allowed_cmd(self):
        c = OtCommand("plc-1", "grid-substation-a", "close_breaker", True, True)
        self.assertTrue(evaluate_ot_command(c, {"grid-substation-a"})[0])
    def test_denied_cmd(self):
        c = OtCommand("plc-1", "grid-substation-a", "open_breaker", False, False)
        self.assertFalse(evaluate_ot_command(c, {"grid-substation-a"})[0])

if __name__ == "__main__":
    unittest.main()
