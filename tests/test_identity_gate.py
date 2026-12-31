import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "01-identity"))
from identity_gate import IdentityToken, validate_identity

class TestIdentityGate(unittest.TestCase):
    def test_valid(self):
        t = IdentityToken("a1", "https://auth.osde.local", "spiffe://osde.local/a1", True, 2000)
        self.assertTrue(validate_identity(t, 1000, {"https://auth.osde.local"}, "osde.local")[0])
    def test_denied(self):
        t = IdentityToken("a1", "https://evil.local", "spiffe://osde.local/a1", True, 500)
        self.assertFalse(validate_identity(t, 1000, {"https://auth.osde.local"}, "osde.local")[0])

if __name__ == "__main__":
    unittest.main()
