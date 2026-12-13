import unittest
from yamllint import validate_and_convert

class TestYamlLint(unittest.TestCase):
    def test_toml_and_json(self):
        d = validate_and_convert('[app]\nname = "demo"\nport = 8080\n', "toml")
        self.assertEqual(d["app"]["name"], "demo")
        self.assertEqual(d["app"]["port"], 8080)
        j = validate_and_convert('{"ok": true}', "json")
        self.assertTrue(j["ok"])

if __name__ == "__main__":
    unittest.main()
