# MacroFactor workflow

## Route A: import a public recipe page

1. Open the recipe page on the project's GitHub Pages site and copy its URL.
2. In MacroFactor, tap **+**, then **New Recipe**.
3. Choose **Import from Link**, paste the URL, and import.
4. Confirm the name, number of servings, ingredient quantities, and preparation steps.
5. Inspect every food match. Pay special attention to shiro flour, teff bread, berbere, mitmita, butter/niter kibbeh, meat cut, and raw-versus-cooked ingredient state.
6. Prepare the dish and weigh the finished food without the pot.
7. Enter that measured number in **Total Weight**. Logging by grams is usually more repeatable than assuming equal ladles.
8. Compare per-100-g energy, protein, and fat with the national reference. The Ethiopian table reports available carbohydrate, which excludes fiber. Compare it with the app's net carbs where appropriate.

If the app cannot read a link, choose **New Recipe → Build from Scratch** and enter the gram weights and preparation details from the page. Save it to your recipe library with **Create**. [MacroFactor recipe creation instructions](https://help.macrofactorapp.com/en/articles/6-create-and-add-a-custom-recipe)

## Route B: create a per-100-g custom food

Use this for a restaurant meal, family batch, or prepared food when the ingredient recipe is unavailable but a reliable composition reference exists.

1. Choose **+ -> New Food -> Build from Scratch**.
2. Enter a descriptive name that includes the formulation, such as `Injera - brown teff - EFCT 2025`.
3. Choose nutrition **per 100 g**.
4. For the injera pages, choose **US Labels** and use the entry values shown there. These pages add available carbohydrate and fiber to derive US-style total carbohydrate. Enter the fiber amount separately.
5. Keep the item private. Common foods without a brand and barcode are not eligible for MacroFactor's community database submission flow.

## Route C: share from MacroFactor

After importing and reviewing a recipe, use MacroFactor's **Share** action to generate its native deep link. A maintainer can add that link to the matching JSON record in a later release. Native links are convenient, while the public recipe page remains the auditable source.

## Route D: contribute an Ethiopian packaged product

Use the submission path for a real branded package, such as bagged teff flour or a jar of spice blend. Scan the barcode first. If it is missing or outdated, create or update the food from the packaging and confirm the brand, product name, barcode, serving mass or volume, calories, and macros. Opt in to submit it to Open Food Facts through MacroFactor. Check the original label after any scan and correct misread values before submitting. [MacroFactor food submission instructions](https://help.macrofactorapp.com/en/articles/246-how-to-submit-new-or-updated-foods)

## Batch accuracy notes

- Weigh oils and butter; spoon measures are especially unreliable for energy-dense ingredients.
- For bone-in chicken, match the source's edible/inedible assumptions as closely as possible and document deviations.
- Use the actual finished weight each time a recipe's water loss changes materially.
- A restaurant portion may differ substantially from the national formulation even when the dish name is identical.

