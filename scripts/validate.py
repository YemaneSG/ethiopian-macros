#!/usr/bin/env python3
"""Validate the Ethiopian Macros source dataset using only the standard library."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RECIPES = ROOT / "recipes"
REQUIRED_RECIPE_KEYS = {
    "id", "kind", "name", "source_name", "aliases", "description",
    "food_code", "collections", "dietary", "time_minutes", "servings",
    "prepared_weight_g", "ingredients", "steps",
    "reference_nutrition_per_100g", "provenance", "macrofactor",
}
REQUIRED_NUTRIENTS = {"energy_kcal", "protein_g", "fat_g", "carbohydrate_g"}
ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FOOD_CODE_PATTERN = re.compile(r"^\d{6}$")


def fail(errors: list[str], location: str, message: str) -> None:
    errors.append(f"{location}: {message}")


def load_json(path: Path, errors: list[str]):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(errors, str(path.relative_to(ROOT)), f"cannot parse JSON: {exc}")
        return None


def validate_recipe(path: Path, recipe: dict, errors: list[str]) -> None:
    loc = str(path.relative_to(ROOT))
    missing = REQUIRED_RECIPE_KEYS - set(recipe)
    if missing:
        fail(errors, loc, f"missing keys: {sorted(missing)}")
        return

    if recipe["kind"] != "recipe":
        fail(errors, loc, "kind must be 'recipe'")
    if recipe["id"] != path.stem:
        fail(errors, loc, "id must match filename")
    if not ID_PATTERN.fullmatch(recipe["id"]):
        fail(errors, loc, "id is not URL-safe kebab case")
    if not FOOD_CODE_PATTERN.fullmatch(str(recipe["food_code"])):
        fail(errors, loc, "food_code must contain six digits")
    if not isinstance(recipe["servings"], (int, float)) or recipe["servings"] <= 0:
        fail(errors, loc, "servings must be positive")
    if not isinstance(recipe["prepared_weight_g"], (int, float)) or recipe["prepared_weight_g"] <= 0:
        fail(errors, loc, "prepared_weight_g must be positive")
    if not recipe["ingredients"]:
        fail(errors, loc, "ingredients cannot be empty")
    for index, ingredient in enumerate(recipe["ingredients"], 1):
        iloc = f"{loc} ingredient {index}"
        for key in ("name", "grams", "macrofactor_search"):
            if key not in ingredient:
                fail(errors, iloc, f"missing {key}")
        if not isinstance(ingredient.get("grams"), (int, float)) or ingredient.get("grams", 0) <= 0:
            fail(errors, iloc, "grams must be positive")
    if not recipe["steps"] or any(not str(step).strip() for step in recipe["steps"]):
        fail(errors, loc, "steps must contain non-empty text")

    nutrition = recipe["reference_nutrition_per_100g"]
    nutrient_missing = REQUIRED_NUTRIENTS - set(nutrition)
    if nutrient_missing:
        fail(errors, loc, f"missing core nutrients: {sorted(nutrient_missing)}")
    else:
        atwater = 4 * nutrition["protein_g"] + 9 * nutrition["fat_g"] + 4 * nutrition["carbohydrate_g"]
        tolerance = max(40, nutrition["energy_kcal"] * 0.25)
        if abs(atwater - nutrition["energy_kcal"]) > tolerance:
            fail(errors, loc, f"Atwater plausibility check failed ({atwater:.1f} vs {nutrition['energy_kcal']} kcal)")

    provenance = recipe["provenance"]
    if not provenance.get("verified_from_rendered_pdf"):
        fail(errors, loc, "source pages must be visually verified")
    if not provenance.get("pdf_pages") or not provenance.get("printed_pages"):
        fail(errors, loc, "source page arrays are required")
    if "contains-meat" in recipe["dietary"] and not recipe.get("food_safety"):
        fail(errors, loc, "meat recipes require a food_safety note")


def main() -> int:
    errors: list[str] = []
    recipe_paths = sorted(RECIPES.glob("*.json"))
    if not recipe_paths:
        fail(errors, "recipes", "no recipe files found")

    seen_ids: set[str] = set()
    seen_codes: set[str] = set()
    for path in recipe_paths:
        recipe = load_json(path, errors)
        if not isinstance(recipe, dict):
            continue
        validate_recipe(path, recipe, errors)
        if recipe.get("id") in seen_ids:
            fail(errors, str(path.relative_to(ROOT)), "duplicate id")
        seen_ids.add(recipe.get("id"))
        if recipe.get("food_code") in seen_codes:
            fail(errors, str(path.relative_to(ROOT)), "duplicate food_code")
        seen_codes.add(recipe.get("food_code"))

    staples_path = ROOT / "data" / "staples.json"
    staples = load_json(staples_path, errors)
    if isinstance(staples, list):
        for index, item in enumerate(staples, 1):
            loc = f"data/staples.json item {index}"
            for key in ("id", "name", "food_code", "reference_nutrition_per_100g", "provenance"):
                if key not in item:
                    fail(errors, loc, f"missing {key}")
            if item.get("id") in seen_ids:
                fail(errors, loc, "duplicate id")
            seen_ids.add(item.get("id"))
            if item.get("food_code") in seen_codes:
                fail(errors, loc, "duplicate food_code")
            seen_codes.add(item.get("food_code"))
    else:
        fail(errors, "data/staples.json", "must be a JSON array")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validated {len(recipe_paths)} recipes and {len(staples)} prepared-food references.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

