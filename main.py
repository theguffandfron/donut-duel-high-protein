"""One baked protein-donut recipe; standard library only."""

INGREDIENTS = (
    # Name, grams, protein grams per 100 g (representative label values).
    ("Unflavoured whey protein isolate", 160, 90),
    ("Unflavoured micellar casein", 60, 80),
    ("Oat flour", 100, 13),
    ("Vital wheat gluten", 30, 75),
    ("Plain nonfat Greek yogurt", 300, 10),
    ("Liquid egg whites", 250, 10.5),
    ("Whole egg, without shell", 100, 12.6),
    ("Neutral oil", 20, 0),
    ("Granulated erythritol", 40, 0),
    ("Baking powder", 12, 0),
    ("Fine salt", 3, 0),
    ("Vanilla extract", 5, 0),
)
DONUTS = 20


def recipe():
    """Return the complete printable recipe, including calculated nutrition."""
    dough = sum(grams for _, grams, _ in INGREDIENTS)
    protein = sum(grams * per_100 / 100 for _, grams, per_100 in INGREDIENTS)
    lines = [
        "Vanilla Triple-Protein Baked Donuts - About 1 kg",
        "Yield: 20 baked donuts; approximately 1,000 g cooled (not kitchen-tested).",
        "", "Ingredients (protein values are estimates per 100 g):",
    ]
    lines += [f"- {name}: {grams} g ({per_100:g} g protein/100 g)"
              for name, grams, per_100 in INGREDIENTS]
    lines += [
        "", f"Total dough weight: {dough} g",
        f"Dough per donut: {dough / DONUTS:.1f} g",
        f"Total protein: {protein:.2f} g",
        f"Protein per donut: {protein / DONUTS:.2f} g",
        f"Target cooled weight per donut: {1000 / DONUTS:.1f} g",
        f"Target baking/cooling water loss: {dough - 1000} g "
        f"({(dough - 1000) / dough * 100:.2f}% of dough weight)",
        "Practical target range: 950-1,050 g cooled; oven and mold size affect water loss.",
        "", "Method:",
        "1. Heat oven to 170 C conventional / 150 C fan. Set ungreased nonstick silicone",
        "   donut molds on a tray: 20 cavities of at least 75 ml each. No topping is needed.",
        "2. Weigh the egg without its shell. Whisk yogurt, whites, egg, oil and vanilla",
        "   until smooth; do not whip air into the whites.",
        "3. In a separate bowl, whisk whey, casein, oat flour, gluten, erythritol,",
        "   baking powder and salt thoroughly to distribute the raising agent.",
        "4. Fold dry into wet just until no dry pockets remain. Rest 5 minutes for",
        "   the oats and casein to hydrate. Expect thick, pipeable batter; do not knead.",
        f"5. Scrape all batter into a piping bag; divide into 20 rings, {dough / DONUTS:.1f} g each.",
        "   Keep cavities no more than three-quarters full; bake in batches if needed.",
        "6. Bake 15-20 minutes, checking at 15. Centers should spring back gently,",
        "   a skewer should have moist crumbs but no wet batter, and centers must reach",
        "   at least 74 C. Avoid extra baking merely to force a target weight.",
        "7. Rest in molds 5 minutes, unmold, then cool on a rack about 30 minutes.",
        "   Weigh all 20 cooled donuts together: aim for about 1 kg, not an exact yield.",
        "8. Refrigerate airtight within 2 hours and eat within 3 days, or freeze.",
        "", "Nutrition and yield notes:",
        "Protein = sum(ingredient grams x its protein per 100 g / 100).",
        "Values are representative label estimates, not laboratory measurements;",
        "use your own product labels in INGREDIENTS for a more specific estimate.",
        "Totals assume all batter is used, equal portions, and negligible protein loss.",
        "Water evaporation changes weight, not the calculated batch protein.",
        "This is a formulation, not a kitchen-tested yield or a proven protein maximum.",
        "Casein and yogurt support moisture; oats, egg and a little gluten provide",
        "structure, while oil limits dryness. Expect cake donuts, not fried yeast donuts.",
        "Allergens: milk, egg, wheat/gluten. Erythritol may cause digestive discomfort.",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    print(recipe())
