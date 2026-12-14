# Methodology

## Selection

The initial catalog combines three signals:

1. dishes identified as winter-holiday or special-occasion foods in Ethiopian public sources;
2. fasting dishes suitable for the Orthodox fast preceding Genna;
3. repeated appearances on a small sample of Ethiopian restaurant menus and public menu summaries in Washington, DC, and Los Angeles.

The menu sample helps prioritize work. A candidate recipe ID points to a dish family for discovery. For example, a restaurant's chickpea shiro can motivate coverage of shiro without matching the field-pea recipe we publish. Menu observations provide no nutrition or recipe evidence.

## Primary nutrition source

The 2025 Ethiopian Food Composition Table contains 727 entries, including 145 mixed dishes. The companion recipe book gives standardized gram weights, yields, food codes, and reference nutrition for Ethiopian recipes. Relevant source pages were rendered and visually checked before transcription.

## Data model

Each recipe stores:

- identity, names, aliases, and collection tags;
- national food code and source page;
- ingredient gram weights;
- paraphrased steps;
- national cooked yield and reference nutrition per 100 g;
- dietary flags and safety notes;
- MacroFactor-oriented search terms;
- provenance and verification date.

## Nutrition interpretation

Reference nutrition is kept exactly as reported, subject to transcription checks. A broad Atwater check (`4 * protein + 4 * carbohydrate + 9 * fat`) catches obvious data-entry mistakes, but it is deliberately tolerant because available carbohydrate, fiber, organic acids, rounding, and analytical methods can make label-style calorie math differ from the published energy value.

MacroFactor calculates a user's recipe from the foods it matches. Review those matches and enter the actual final cooked weight. National benchmarks remain visible on recipe pages and in the catalog. Recipe metadata supplies ingredients, preparation, and serving count so the reference nutrition cannot be mistaken for the estimate for one serving of the recipe.

The table's mixed-dish carbohydrate is available carbohydrate. The recipe record's `carbohydrate_g` preserves that source value. The two injera records include both available carbohydrate and fiber, and their custom-food pages show the sum for US-style total carbohydrate entry.

## Known limitations

- The first release represents a small set of formulations, not the full diversity of Ethiopia's regions and peoples.
- Restaurant-menu observations are a convenience sample of public US menus.
- Some source ingredients are categories rather than retail products; fat percentage, spice blends, and brands vary.
- Final cooked yield is sensitive to pot size, heat, evaporation, trimming, and technique.
- The national reference should not be used to diagnose, treat, or prescribe a diet.

