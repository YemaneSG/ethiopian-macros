#!/usr/bin/env python3
"""Build static GitHub Pages with schema.org Recipe metadata."""

from __future__ import annotations

import argparse
import html
import json
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "recipes"
DOCS_DIR = ROOT / "docs"
STATIC_FILES = ("index.html", "catalog.json", "assets/style.css")
RECORD_FOLDERS = ("recipes", "foods")


def load_recipes() -> list[dict]:
    return [json.loads(path.read_text(encoding="utf-8")) for path in sorted(SOURCE_DIR.glob("*.json"))]


def load_staples() -> list[dict]:
    return json.loads((ROOT / "data" / "staples.json").read_text(encoding="utf-8"))


def grams(value: float) -> str:
    return f"{value:g} g"


def nutrition_line(n: dict) -> str:
    return f"{n['energy_kcal']} kcal per 100 g"


def recipe_json_ld(recipe: dict) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "Recipe",
        "name": recipe["name"],
        "description": recipe["description"],
        "recipeCuisine": "Ethiopian",
        "recipeCategory": ", ".join(recipe["collections"]),
        "totalTime": f"PT{recipe['time_minutes']}M",
        "recipeYield": f"{recipe['servings']:g} servings",
        "recipeIngredient": [f"{grams(item['grams'])} {item['name']}" for item in recipe["ingredients"]],
        "recipeInstructions": [{"@type": "HowToStep", "text": step} for step in recipe["steps"]],
    }


def render_recipe(recipe: dict) -> str:
    n = recipe["reference_nutrition_per_100g"]
    ingredient_rows = "\n".join(
        f"<li><strong>{grams(item['grams'])}</strong> {html.escape(item['name'])}"
        f"<br><small>Search hint: {html.escape(item['macrofactor_search'])}"
        f"{html.escape(' — ' + item['match_note']) if item.get('match_note') else ''}</small></li>"
        for item in recipe["ingredients"]
    )
    step_rows = "\n".join(f"<li>{html.escape(step)}</li>" for step in recipe["steps"])
    aliases = ", ".join(html.escape(alias) for alias in recipe["aliases"])
    safety = ""
    if recipe.get("food_safety"):
        safety = f'<aside class="safety"><h2>Food safety</h2><p>{html.escape(recipe["food_safety"])}</p></aside>'
    source_pages = ", ".join(str(page) for page in recipe["provenance"]["printed_pages"])
    json_ld = json.dumps(recipe_json_ld(recipe), ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    note_rows = "".join(f"<li>{html.escape(note)}</li>" for note in recipe.get("validation_notes", []))
    notes = f'<ul>{note_rows}</ul>' if note_rows else ""
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(recipe['name'])} | Ethiopian Macros</title>
  <meta name="description" content="{html.escape(recipe['description'])}">
  <link rel="stylesheet" href="../assets/style.css">
  <script type="application/ld+json">{json_ld}</script>
</head>
<body>
  <header class="site-header"><a href="../index.html">Ethiopian Macros</a><span>fast + feast + staples</span></header>
  <main class="recipe-page">
    <p class="eyebrow">{html.escape(' / '.join(recipe['collections']))}</p>
    <h1>{html.escape(recipe['name'])}</h1>
    <p class="source-name">{html.escape(recipe.get('name_amharic', ''))} · {html.escape(recipe['source_name'])}</p>
    <p class="lede">{html.escape(recipe['description'])}</p>
    <div class="facts">
      <div><span>Time</span><strong>{recipe['time_minutes']} min</strong></div>
      <div><span>Reference yield</span><strong>{recipe['prepared_weight_g']:g} g</strong></div>
      <div><span>Portions</span><strong>{recipe['servings']:g}</strong></div>
      <div><span>Food code</span><strong>{recipe['food_code']}</strong></div>
    </div>
    <section class="import-callout">
      <h2>Import into MacroFactor</h2>
      <p>Copy this page URL, then choose <strong>New Recipe -> Import from Link</strong>. Review every ingredient match and enter your batch's measured final weight.</p>
      <button type="button" aria-live="polite" onclick="copyRecipeUrl(this)">Copy page URL</button>
      <script>
        async function copyRecipeUrl(button) {{
          try {{
            await navigator.clipboard.writeText(location.href);
            button.textContent = 'URL copied';
          }} catch {{
            button.textContent = 'Copy the URL from your address bar';
          }}
        }}
      </script>
    </section>
    <div class="two-column">
      <section><h2>Ingredients</h2><ul class="ingredients">{ingredient_rows}</ul></section>
      <section><h2>Preparation</h2><ol>{step_rows}</ol></section>
    </div>
    {safety}
    <section>
      <h2>National reference per 100 g</h2>
      <div class="macro-grid">
        <div><strong>{n['energy_kcal']}</strong><span>kcal</span></div>
        <div><strong>{n['protein_g']:g} g</strong><span>protein</span></div>
        <div><strong>{n['fat_g']:g} g</strong><span>fat</span></div>
        <div><strong>{n['carbohydrate_g']:g} g</strong><span>available carbs</span></div>
      </div>
      <p class="fine-print">This is a published benchmark, not the calculated nutrition of every home batch. Oil, meat trim, ingredient brands, and cooked yield can materially change the result.</p>
      {notes}
    </section>
    <section class="provenance">
      <h2>Source and naming</h2>
      <p><a href="{html.escape(recipe['provenance']['source_url'])}">{html.escape(recipe['provenance']['source'])}</a>, printed page(s) {source_pages}. Food code {recipe['food_code']}.</p>
      <p><strong>Also searched as:</strong> {aliases}</p>
    </section>
  </main>
  <footer>Independent community project · verify ingredient matches · weigh your cooked batch</footer>
</body>
</html>
"""


def render_food(food: dict) -> str:
    n = food["reference_nutrition_per_100g"]
    provenance = food["provenance"]
    us_total_carbs = n["available_carbohydrate_g"] + n["fiber_g"]
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(food['name'])} | Ethiopian Macros</title>
  <link rel="stylesheet" href="../assets/style.css">
</head>
<body>
  <header class="site-header"><a href="../index.html">Ethiopian Macros</a></header>
  <main class="recipe-page">
    <h1>{html.escape(food['name'])}</h1>
    <p class="lede">Prepared-food reference for plain injera made with {html.escape(food['grain'])} teff.</p>
    <section class="import-callout">
      <h2>Log as a custom food in MacroFactor</h2>
      <p>Choose <strong>New Food → Build from Scratch</strong>, set the nutrition basis to <strong>100 g</strong>, and use the <strong>US Labels</strong> entry order. Weigh the piece you eat.</p>
      <div class="macro-grid">
        <div><strong>{n['energy_kcal']:g}</strong><span>kcal</span></div>
        <div><strong>{grams(n['protein_g'])}</strong><span>Protein</span></div>
        <div><strong>{grams(n['fat_g'])}</strong><span>Fat</span></div>
        <div><strong>{grams(us_total_carbs)}</strong><span>Total carbohydrate</span></div>
        <div><strong>{grams(n['fiber_g'])}</strong><span>Dietary fiber</span></div>
      </div>
      <p>US-style total carbohydrate here is the table's available carbohydrate ({grams(n['available_carbohydrate_g'])}) plus dietary fiber. Use the product label when you have it, especially for wheat blends.</p>
    </section>
    <section class="provenance">
      <h2>Source</h2>
      <p><a href="{html.escape(provenance['source_url'])}#page={provenance['pdf_page']}">{html.escape(provenance['source'])}</a>, printed page {provenance['printed_page']}. Food code {food['food_code']}.</p>
    </section>
  </main>
</body>
</html>
"""


def render_index(recipes: list[dict], staples: list[dict]) -> str:
    groups = [("fasting", "Fasting table"), ("feast", "Feast table"), ("staple", "Everyday foundations")]
    sections = []
    for tag, title in groups:
        cards = []
        for recipe in recipes:
            if tag in recipe["collections"]:
                n = recipe["reference_nutrition_per_100g"]
                cards.append(f"""<a class="card" href="recipes/{recipe['id']}.html">
  <span class="eyebrow">{html.escape(recipe['source_name'])}</span>
  <h3>{html.escape(recipe['name'])}</h3>
  <p>{html.escape(recipe['description'])}</p>
  <span class="card-macro">{nutrition_line(n)}</span>
</a>""")
        if cards:
            sections.append(f'<section><h2>{title}</h2><div class="cards">{"".join(cards)}</div></section>')
    food_cards = "".join(
        f'<a class="card" href="foods/{food["id"]}.html"><h3>{html.escape(food["name"])}</h3>'
        f'<p>Prepared-food reference and MacroFactor custom-food values.</p>'
        f'<span class="card-macro">{nutrition_line(food["reference_nutrition_per_100g"])}</span></a>'
        for food in staples
    )
    sections.append(f'<section><h2>Injera references</h2><div class="cards">{food_cards}</div></section>')
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Ethiopian Macros</title>
  <meta name="description" content="Source-traceable Ethiopian recipes for accurate food logging and MacroFactor URL import.">
  <link rel="stylesheet" href="assets/style.css">
</head>
<body>
  <header class="site-header"><a href="index.html">Ethiopian Macros</a><span>fast + feast + staples</span></header>
  <main>
    <section class="hero"><p class="eyebrow">Winter collection</p><h1>Ethiopian recipes and nutrition references</h1><p>Browse recipes for fasting days, holiday meals, and everyday cooking. To log a recipe in MacroFactor, copy its page URL and choose <strong>New Recipe → Import from Link</strong>.</p><a class="button" href="https://help.macrofactorapp.com/en/articles/259-import-recipes-from-link">MacroFactor import guide</a></section>
    {''.join(sections)}
    <section class="method"><h2>Log your own batch</h2><p>Review the app's ingredient matches and enter the final weight of the cooked food. The per-100-g benchmarks come from EPHI's national food composition table and recipe book.</p><a href="catalog.json">Download the source-linked catalog</a></section>
  </main>
  <footer>Independent community project · Ethiopian Public Health Institute source data · not affiliated with MacroFactor</footer>
</body>
</html>
"""


STYLE = """\
:root{--ink:#17201a;--muted:#5f6e63;--cream:#f7f1e4;--paper:#fffdf8;--green:#1e6b45;--gold:#d6a73a;--red:#9e2f2b;--line:#d9dfd8}*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.6 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}a{color:var(--green)}.site-header{display:flex;justify-content:space-between;align-items:center;padding:1rem max(5vw,1.25rem);border-bottom:1px solid var(--line);background:#fff}.site-header a{font-size:1.15rem;font-weight:800;text-decoration:none}.site-header span{color:var(--muted);font-size:.85rem}main{width:min(1100px,90vw);margin:auto;padding:4rem 0}.hero{max-width:780px;padding:2rem 0 5rem}.hero h1{font-size:clamp(2.6rem,8vw,5.8rem);line-height:.98;letter-spacing:-.06em;margin:.5rem 0 1.5rem}.hero p{font-size:1.15rem}.eyebrow{text-transform:uppercase;letter-spacing:.12em;font-size:.72rem;font-weight:800;color:var(--red)}.button,.import-callout button{display:inline-block;border:0;border-radius:999px;background:var(--green);color:white;padding:.75rem 1.1rem;text-decoration:none;font-weight:750;cursor:pointer}section{margin-bottom:4rem}h2{font-size:1.6rem;margin:0 0 1rem}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:1rem}.card{display:flex;flex-direction:column;min-height:260px;padding:1.4rem;border:1px solid var(--line);border-radius:18px;color:var(--ink);text-decoration:none;background:#fff;transition:.18s transform,.18s box-shadow}.card:hover{transform:translateY(-3px);box-shadow:0 14px 34px #17201a12}.card h3{font-size:1.4rem;margin:.4rem 0}.card p{color:var(--muted)}.card-macro{margin-top:auto;padding-top:1rem;border-top:1px solid var(--line);font-size:.78rem;color:var(--green);font-weight:700}.method,.import-callout{background:var(--cream);padding:2rem;border-radius:20px}.recipe-page{max-width:900px}.recipe-page h1{font-size:clamp(2.5rem,7vw,5rem);line-height:1;letter-spacing:-.045em;margin:.5rem 0}.source-name{font-size:1.15rem;color:var(--green)}.lede{font-size:1.22rem;max-width:720px}.facts,.macro-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:.75rem;margin:2rem 0}.facts div,.macro-grid div{padding:1rem;border:1px solid var(--line);border-radius:14px;background:#fff}.facts span,.macro-grid span{display:block;color:var(--muted);font-size:.75rem;text-transform:uppercase;letter-spacing:.08em}.facts strong,.macro-grid strong{font-size:1.15rem}.two-column{display:grid;grid-template-columns:1fr 1fr;gap:3rem;margin:4rem 0}.two-column section{margin:0}.ingredients{list-style:none;padding:0}.ingredients li{padding:.7rem 0;border-bottom:1px solid var(--line)}li+li{margin-top:.55rem}.safety{border-left:5px solid var(--red);background:#fff2ef;padding:1.2rem 1.4rem;margin:2rem 0 4rem}.safety h2{color:var(--red)}.fine-print,.provenance{color:var(--muted);font-size:.9rem}footer{padding:2rem max(5vw,1.25rem);border-top:1px solid var(--line);color:var(--muted);font-size:.8rem}@media(max-width:700px){main{padding-top:2rem}.two-column{grid-template-columns:1fr;gap:2rem}.site-header span{display:none}}\
"""


def generate(destination: Path) -> None:
    recipes = load_recipes()
    staples = load_staples()
    for folder in RECORD_FOLDERS:
        (destination / folder).mkdir(parents=True, exist_ok=True)
    (destination / "assets").mkdir(parents=True, exist_ok=True)
    (destination / "index.html").write_text(render_index(recipes, staples), encoding="utf-8")
    (destination / "assets" / "style.css").write_text(STYLE, encoding="utf-8")
    catalog = []
    for recipe in recipes:
        (destination / "recipes" / f"{recipe['id']}.html").write_text(render_recipe(recipe), encoding="utf-8")
        catalog.append({
            "id": recipe["id"], "name": recipe["name"], "food_code": recipe["food_code"],
            "kind": recipe["kind"],
            "collections": recipe["collections"], "path": f"recipes/{recipe['id']}.html",
            "reference_nutrition_per_100g": recipe["reference_nutrition_per_100g"],
            "provenance": recipe["provenance"],
        })
    for food in staples:
        (destination / "foods" / f"{food['id']}.html").write_text(render_food(food), encoding="utf-8")
        catalog.append({
            "id": food["id"], "name": food["name"], "food_code": food["food_code"],
            "kind": food["kind"],
            "collections": food["collections"], "path": f"foods/{food['id']}.html",
            "reference_nutrition_per_100g": food["reference_nutrition_per_100g"],
            "provenance": food["provenance"],
        })
    (destination / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def compare_generated(candidate: Path) -> list[str]:
    problems = []
    for relative in STATIC_FILES:
        current = DOCS_DIR / relative
        expected = candidate / relative
        if not current.exists() or current.read_bytes() != expected.read_bytes():
            problems.append(relative)
    for folder in RECORD_FOLDERS:
        expected_pages = {p.name for p in (candidate / folder).glob("*.html")}
        current_pages = {p.name for p in (DOCS_DIR / folder).glob("*.html")}
        problems.extend(f"{folder}/{name}" for name in sorted(expected_pages ^ current_pages))
        for name in sorted(expected_pages & current_pages):
            if (candidate / folder / name).read_bytes() != (DOCS_DIR / folder / name).read_bytes():
                problems.append(f"{folder}/{name}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail if generated pages are stale")
    args = parser.parse_args()
    if args.check:
        with tempfile.TemporaryDirectory() as temp:
            candidate = Path(temp)
            generate(candidate)
            problems = compare_generated(candidate)
        if problems:
            print("Generated site is stale: " + ", ".join(problems))
            return 1
        print("Generated site is current.")
        return 0

    generate(DOCS_DIR)
    print(f"Built {len(load_recipes())} recipe pages and {len(load_staples())} prepared-food pages in {DOCS_DIR}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

