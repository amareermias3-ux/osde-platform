import unittest
from pathlib import Path

class TestComposeSmoke(unittest.TestCase):
    def test_compose_file_exists_and_has_services(self):
        compose_path = Path(__file__).resolve().parents[1] / "docker-compose.yml"
        self.assertTrue(compose_path.exists(), "docker-compose.yml missing")
        content = compose_path.read_text(encoding="utf-8")
        self.assertIn("services:", content)

if __name__ == "__main__":
    unittest.main()
