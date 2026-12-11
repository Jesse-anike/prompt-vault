import sys, unittest, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import render, variables, save_prompt
class PromptVaultTests(unittest.TestCase):
 def test_render_and_variables(self):
  self.assertEqual(variables("Hi {{name}}"), ["name"])
  self.assertEqual(render("Hi {{name}}", {"name":"Ada"}), "Hi Ada")
 def test_missing_variable(self):
  with self.assertRaises(ValueError): render("{{a}} {{b}}", {"a":"x"})
 def test_registry_versions(self):
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/"p.json"; save_prompt("demo-prompt", "Hi", path); save_prompt("demo-prompt", "Hello", path)
   self.assertEqual(len(__import__("json").loads(path.read_text())["demo-prompt"]), 2)
