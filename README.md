# Ethiopian Macros

An open, source-traceable collection of Ethiopian recipes and prepared-food references designed for accurate food logging, with a first-class import path into MacroFactor.

The first release is organized around an Ethiopian winter holiday table:

- **Fasting table:** shiro wot, misir wot, and tikil gomen.
- **Feast table:** doro wot, kitfo, beef tibs, and gomen kitfo.
- **Everyday foundations:** brown and white teff injera, genfo, kinche, and chechebsa.

This is an independent community project. It is not affiliated with or endorsed by MacroFactor, Stronger By Science Technologies, EPHI, or FAO.

## Why this repository exists

MacroFactor currently accepts community database submissions for branded, barcoded foods through Open Food Facts, but not for common foods or recipes. It does, however, support importing a recipe from a public URL. This repository uses that supported route: structured recipe data is turned into simple public webpages with standard `Recipe` metadata that can be pasted into **New Recipe -> Import from Link**.

The recipe formulations and reference nutrition values come from the **Ethiopian Food Composition Table 2025** and **Ethiopian Foods Recipe Book 2025**, published by the Ethiopian Public Health Institute with FAO technical support. Preparation language in this repository is paraphrased; gram weights, food codes, yields, and reference nutrition are retained with attribution.

## Initial catalog

| ID | Dish | Collection | Reference kcal / 100 g | Status |
|---|---|---:|---:|---|
| `injera-brown-teff` | Brown teff injera | staple | 153 | reference food |
| `injera-white-teff` | White teff injera | staple | 150 | reference food |
| `genfo-barley-butter` | Barley genfo with butter | staple | 112 | recipe |
| `kinche-barley-butter` | Barley kinche with butter | staple | 174 | recipe |
| `chechebsa-brown-teff` | Brown teff chechebsa | staple | 338 | recipe |
| `shiro-wot-keye-field-pea` | Keye shiro wot | fasting | 133 | recipe |
| `misir-kik-wot-keye` | Keye misir kik wot | fasting | 131 | recipe |
| `tikil-gomen-carrot` | Tikil gomen with carrot | fasting | 114 | recipe |
| `doro-wot` | Doro wot | feast | 219 | recipe |
| `kitfo` | Kitfo | feast | 215 | recipe |
| `beef-tibs` | Beef tibs | feast | 191 | recipe |
| `gomen-kitfo` | Gomen kitfo | feast | 315 | recipe |

## Use with MacroFactor

1. Open a recipe page from the [Ethiopian Macros catalog](https://yemanesg.github.io/ethiopian-macros/).
2. Copy its URL.
3. In MacroFactor, choose **+ -> New Recipe -> Import from Link**.
4. Paste the URL and tap **Import**.
5. Review every ingredient match. Ethiopian ingredients such as shiro flour, berbere, mitmita, and niter kibbeh can vary by household and brand.
6. Enter the actual cooked weight of your batch. The national reference yield is supplied as a starting point, not a substitute for weighing your own pot.

See [the MacroFactor workflow](docs/macrofactor-workflow.md) for the full quality-control checklist.

The catalog also includes [brown teff injera](https://yemanesg.github.io/ethiopian-macros/foods/injera-brown-teff.html) and [white teff injera](https://yemanesg.github.io/ethiopian-macros/foods/injera-white-teff.html) as prepared foods with per-100-g values for manual entry.

## Accuracy model

This project separates three things that food trackers often blur together:

1. **Canonical formulation:** ingredient weights and preparation from the national recipe book.
2. **Reference composition:** analyzed or compiled nutrition per 100 g from the national tables.
3. **Your logged batch:** nutrition calculated from the exact ingredients MacroFactor matches and the cooked weight you measure.

Those values will not always be identical. Oil absorption, evaporation, ingredient brands, meat trim, injera formulation, and household technique all matter. The national value is a benchmark for review, not a promise that every home recipe has the same macros.

## Repository map

```text
recipes/                 Canonical recipe JSON files
data/staples.json        Prepared-food references for injera
data/menu_observations.csv
                         Small diaspora-menu prioritization sample
scripts/validate.py      Source and nutrition consistency checks
scripts/build_site.py    Generates GitHub Pages and Recipe JSON-LD
docs/                    Generated site plus methodology documents
tests/                   Repository-level tests
```

## Local verification

```bash
python3 scripts/validate.py
python3 scripts/build_site.py --check
python3 -m unittest discover -s tests -v
```

## Publish and verify

Run `python3 scripts/build_site.py` after changing a source record and commit the generated changes in `docs/`. The GitHub Pages publishing source is `main` and `/docs`. Before sharing a release, open a live recipe URL and test **Import from Link** in MacroFactor. Check title, serving count, every ingredient and its unit, and preparation steps before saving.

## Food safety

The source recipe book describes raw, lightly cooked, and well-cooked kitfo. This project presents the well-cooked option as the default for home preparation. USDA guidance is to cook ground beef to **160 F / 71 C** and poultry to **165 F / 74 C**, measured with a food thermometer. Cultural documentation is not a replacement for food-safety advice.

## Contributing

Heritage knowledge is essential here. Please see [CONTRIBUTING.md](CONTRIBUTING.md) for the evidence standard, transliteration policy, regional-variation fields, and review checklist. A recipe should never be flattened into a single “authentic” version when meaningful household or regional variants exist.

## Sources and licensing

- Ethiopian Public Health Institute and FAO. *Ethiopian Food Composition Table 2025*. [FAO catalog record](https://www.fao.org/food-composition/tables-and-databases/detail/ethiopian-food-comporition-table/en)
- Ethiopian Public Health Institute. *Ethiopian Foods Recipe Book 2025*. [EPHI publication page](https://ephi.gov.et/research/nutrition-food-science-research/)
- MacroFactor. [Import Recipes from Link](https://help.macrofactorapp.com/en/articles/259-import-recipes-from-link), [Share Custom Recipes and Custom Foods](https://help.macrofactorapp.com/en/articles/114-share-custom-recipes-and-custom-foods), and [How to Submit New or Updated Foods](https://help.macrofactorapp.com/en/articles/246-how-to-submit-new-or-updated-foods)
- USDA FSIS. [Safe internal temperatures for meat and poultry](https://ask.fsis.usda.gov/article/What-is-a-safe-internal-temperature-for-cooking-meat-and-poultry)

Code is MIT licensed. The transformed dataset and original commentary are offered under CC BY 4.0; source attribution and source-specific rights remain in force. See [DATA_LICENSE.md](DATA_LICENSE.md).

