import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "04-infra-compute"))
from compute_guard import ComputeNode, evaluate_node

class TestComputeGuard(unittest.TestCase):
    def test_healthy_node(self):
        n = ComputeNode("n1", "af-east-1", True, 18.5, 8)
        self.assertTrue(evaluate_node(n)[0])
    def test_unattested_or_slow_node(self):
        n = ComputeNode("n2", "af-east-1", False, 120.0, 1)
        self.assertFalse(evaluate_node(n)[0])

if __name__ == "__main__":
    unittest.main()
