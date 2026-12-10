"""Build two synthetic recipe assets for the browser suite's dummy catalog."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def prepare(work: Path) -> None:
    """Use the release asset generator with the selected and second-page test meals."""
    (work / "meals").mkdir(parents=True)
    (work / "ingredients").mkdir()
    foods = json.loads((ROOT / "backend/catalog/dummy.json").read_text())["foodObjects"]
    selected = [food for food in foods if food["id"] in (1, 3)]
    for index, names in enumerate([
        {"en": "Flour", "pl": "Mąka"},
        {"en": "Tomato", "pl": "Pomidor"},
        {"en": "Basil", "pl": "Bazylia"},
        {"en": "Water", "pl": "Woda"},
    ], 1):
        (work / "ingredients" / f"{index}.json").write_text(json.dumps({"id": index, "names": names}))
    for food in selected:
        meal_id = food["id"]
        food["source"] = f"https://example.org/recipes/{meal_id}"
        meal = {
            "id": meal_id, "names": food["names"], "source": food["source"],
            "yield": {"method": "summed_input_mass", "value": 800}, "nutrition_basis": "g",
            "composition": [{"ingredient_id": 1, "quantity_g": 600}, {"ingredient_id": 2, "quantity_g": 200}],
            "steps": [
                {"en": "Mix in 200 g of tomato.", "pl": "Dodaj 200 g pomidora i wymieszaj."},
                {"en": "Cook for 15 minutes.", "pl": "Gotuj przez 15 minut."},
            ],
        }
        if meal_id == 1:
            meal["composition"][1] = {
                "ingredient_id": 2, "quantity_g": 180,
                "names": {"en": "Drained tomatoes", "pl": "Odsączone pomidory"},
            }
            meal["composition"].append(
                {"ingredient_id": 4, "quantity_g": 20, "portion": "retained", "estimated": True}
            )
            meal["to_taste"] = [3]
            meal["recipe_only"] = [{
                "ingredient_id": 4, "portion": "discarded",
                "amount": {"en": "remaining cooking water", "pl": "reszta wody z gotowania"},
            }]
        else:
            meal["steps"] = [
                {"en": "Preheat the oven to gas mark 4.", "pl": "Rozgrzej piekarnik do gazu 4."},
                {"en": "Braise for 2 hours and heat the oil to 190°C.", "pl": "Duś przez 2 godziny i rozgrzej olej do 190°C."},
                {"en": "Use the cook's timer on the gas hob. Cook for 5 minutes.", "pl": "Użyj minutnika na kuchence gazowej. Gotuj przez 5 minut."},
            ]
        (work / "meals" / f"{meal_id}.json").write_text(json.dumps(meal))
    catalog = work / "catalog.json"
    catalog.write_text(json.dumps({"foodObjects": selected}))
    subprocess.run([sys.executable, str(ROOT / "scripts/recipe_assets.py"), "--data", str(work),
                    "--catalog", str(catalog), "--output", str(work / "bundle")], check=True)
    bundle = work / "bundle"
    drawings = bundle / "animations"
    drawings.mkdir()
    shutil.copyfile(Path(__file__).parent / "fixtures/ReviewLabels.svelte", drawings / "ReviewLabels.svelte")
    (bundle / "generated-meal-animations.ts").write_text(
        'export const scenes = new Map([[3, () => import("./animations/ReviewLabels.svelte")]]);\n'
    )


if __name__ == "__main__":
    prepare(Path(sys.argv[1]))
