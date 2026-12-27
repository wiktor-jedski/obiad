"""Build synthetic recipes and animations from the application-owned dummy catalog."""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def prepare(work: Path, *, release: bool = False) -> None:
    """Use the same fixtures for browser tests and synthetic Docker builds."""
    (work / "meals").mkdir(parents=True)
    (work / "ingredients").mkdir()
    catalog = json.loads((ROOT / "backend/catalog/dummy.json").read_text())
    if release:
        (work / "images").mkdir()
        shutil.copyfile(ROOT / "frontend/src/lib/assets/rage-faces/boss.png", work / "images/test.png")
    for index, names in enumerate([
        {"en": "Flour", "pl": "Mąka"},
        {"en": "Tomato", "pl": "Pomidor"},
        {"en": "Basil", "pl": "Bazylia"},
        {"en": "Water", "pl": "Woda"},
    ], 1):
        (work / "ingredients" / f"{index}.json").write_text(json.dumps({"id": index, "names": names}))
    for food in catalog["foodObjects"]:
        meal_id = food["id"]
        food["source"] = f"https://example.org/recipes/{meal_id}"
        meal = {
            "id": meal_id, "names": food["names"], "source": food["source"],
            "yield": {"method": "summed_input_mass", "value": 800},
            "nutrition_basis": food["nutritionBasis"],
            "composition": [{"ingredient_id": 1, "quantity_g": 600}, {"ingredient_id": 2, "quantity_g": 200}],
            "steps": [
                {"en": "Mix in 200 g of tomato.", "pl": "Dodaj 200 g pomidora i wymieszaj."},
                {"en": "Cook for 15 minutes.", "pl": "Gotuj przez 15 minut."},
            ],
        }
        if release and "imageKey" in food:
            food["imageKey"] = f"meal-{meal_id}"
            meal["image_path"] = "images/test.png"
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
        elif meal_id == 2:
            meal["steps"] = [
                {"en": "Knead the dough.", "pl": "Wyrób ciasto."},
                {
                    "en": "Cover the dough with a clean kitchen towel and let it rise in a warm place until it doubles in size.",
                    "pl": "Przykryj ciasto czystą ściereczką i odstaw w ciepłe miejsce, aż podwoi swoją objętość.",
                },
                {
                    "en": "Sprinkle flour on the work surface. Transfer the dough to the floured surface and gently press it into a disc. Use your fingertips to stretch the dough from the center to the edges. Turn the disc after each stretch. Leave a thick rim around the edge so the sauce stays on the pizza.",
                    "pl": "Posyp blat mąką. Przenieś ciasto na oprószony mąką blat i delikatnie uformuj z niego okrągły placek. Opuszkami palców rozciągaj ciasto od środka do brzegów. Po każdym rozciągnięciu obróć placek. Pozostaw grubszy brzeg, aby sos nie spłynął z pizzy podczas pieczenia.",
                },
            ]
        else:
            meal["steps"] = [
                {"en": "Preheat the oven to gas mark 4.", "pl": "Rozgrzej piekarnik do gazu 4."},
                {"en": "Braise for 2 hours and heat the oil to 190°C.", "pl": "Duś przez 2 godziny i rozgrzej olej do 190°C."},
                {"en": "Use the cook's timer on the gas hob. Cook for 5 minutes.", "pl": "Użyj minutnika na kuchence gazowej. Gotuj przez 5 minut."},
            ]
        (work / "meals" / f"{meal_id}.json").write_text(json.dumps(meal))
    catalog_path = work / "catalog.json"
    catalog_path.write_text(json.dumps(catalog))
    subprocess.run([sys.executable, str(ROOT / "scripts/recipe_assets.py"), "--data", str(work),
                    "--catalog", str(catalog_path), "--output", str(work / "bundle")], check=True)
    bundle = work / "bundle"
    drawings = bundle / "animations"
    drawings.mkdir()
    shutil.copyfile(Path(__file__).parent / "fixtures/ReviewLabels.svelte", drawings / "ReviewLabels.svelte")
    (bundle / "generated-meal-animations.ts").write_text(
        'export const scenes = new Map([[3, () => import("./animations/ReviewLabels.svelte")]]);\n'
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("--release", action="store_true")
    args = parser.parse_args()
    prepare(args.work, release=args.release)
