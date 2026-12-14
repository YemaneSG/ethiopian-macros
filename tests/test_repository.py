import json
import re
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class RepositoryTests(unittest.TestCase):
    def test_validator(self):
        result = subprocess.run([sys.executable, "scripts/validate.py"], cwd=ROOT, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_generated_site_is_current(self):
        result = subprocess.run([sys.executable, "scripts/build_site.py", "--check"], cwd=ROOT, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_every_page_has_recipe_json_ld(self):
        for source in sorted((ROOT / "recipes").glob("*.json")):
            with self.subTest(recipe=source.stem):
                recipe = json.loads(source.read_text(encoding="utf-8"))
                page = (ROOT / "docs" / "recipes" / f"{source.stem}.html").read_text(encoding="utf-8")
                match = re.search(r'<script type="application/ld\+json">(.*?)</script>', page, re.DOTALL)
                self.assertIsNotNone(match)
                payload = json.loads(match.group(1))
                self.assertEqual(payload["@type"], "Recipe")
                self.assertEqual(payload["name"], recipe["name"])
                self.assertEqual(payload["recipeYield"], f"{recipe['servings']:g} servings")
                self.assertEqual(payload["recipeIngredient"], [
                    f"{item['grams']:g} g {item['name']}" for item in recipe["ingredients"]
                ])
                self.assertEqual([step["text"] for step in payload["recipeInstructions"]], recipe["steps"])
                self.assertNotIn("nutrition", payload)

    def test_catalog_matches_recipe_sources(self):
        catalog = json.loads((ROOT / "docs" / "catalog.json").read_text(encoding="utf-8"))
        source_ids = {path.stem for path in (ROOT / "recipes").glob("*.json")}
        staples = json.loads((ROOT / "data" / "staples.json").read_text(encoding="utf-8"))
        source_ids.update(food["id"] for food in staples)
        self.assertEqual({item["id"] for item in catalog}, source_ids)
        index = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        for item in catalog:
            with self.subTest(food=item["id"]):
                self.assertTrue((ROOT / "docs" / item["path"]).is_file())
                self.assertIn(f'href="{item["path"]}"', index)


if __name__ == "__main__":
    unittest.main()

