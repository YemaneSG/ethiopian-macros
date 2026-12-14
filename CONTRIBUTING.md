# Contributing

Contributions are welcome from Ethiopian cooks, nutrition professionals, MacroFactor users, and data maintainers.

## Evidence standard

Every recipe or prepared-food record must include:

- a stable name plus common English transliterations;
- ingredient amounts in grams;
- final cooked weight in grams, measured rather than estimated when possible;
- the number of portions if the dish has natural portions;
- a primary source or a clearly labeled household/community formulation;
- nutrition per 100 g, with the calculation or publication source identified;
- notes about regional, religious, or household variation without claiming one version is universally authentic.

Menu appearances can help prioritize a dish, but a restaurant menu is not a nutrition source.

## Pull-request checklist

- [ ] JSON passes `python3 scripts/validate.py`.
- [ ] Generated pages are current (`python3 scripts/build_site.py --check`).
- [ ] Ingredient names are searchable in MacroFactor or include a documented substitution.
- [ ] Cooked yield and nutrition are expressed per 100 g.
- [ ] Calories pass the repository's broad Atwater plausibility check.
- [ ] Meat and egg recipes include appropriate food-safety notes.
- [ ] Source language is paraphrased unless quotation is necessary and permitted.
- [ ] A heritage reviewer has checked names, context, and preparation when available.

## Transliteration and names

Keep the source's transliteration in `source_name`. Put other spellings in `aliases`; do not silently replace one system with another. Include Ethiopic-script names when they are verified from the source. Search-friendly variants such as `wat`, `wot`, and `wet` belong in aliases.

## Nutrition review

Do not “correct” a national reference value merely because it differs from a tracker calculation. Instead, record the discrepancy in `validation_notes`. The national value and the app-calculated batch answer different questions.

## Cultural review

The project welcomes variants. A contribution should say what it is: national-reference formulation, regional formulation, restaurant style, fasting version, household version, or fitness-oriented adaptation. Adaptations should not overwrite the source formulation.

