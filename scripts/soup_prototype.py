"""Run the throwaway soup guide on the real meal page, without a database."""

import json
import os
import subprocess
import tempfile
from pathlib import Path

from recipe_assets import write_recipe_assets

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="obiad-soup-prototype-") as directory:
        scratch = Path(directory)
        catalog = DATA / "catalogs/catalog.json"
        if not catalog.exists():
            catalog = scratch / "catalog.json"
            subprocess.run(["uv", "run", "obiad-data", "export-catalog", "--output", str(catalog)], cwd=DATA, check=True)
        item = next(item for item in json.loads(catalog.read_text())["foodObjects"] if item["id"] == 280)
        meal = json.loads((DATA / "meals/280-mushroom-soup-with-buckwheat.json").read_text())
        assets = scratch / "assets"
        write_recipe_assets(assets, [item], {280: meal}, DATA / "ingredients")
        print("Soup prototype: http://127.0.0.1:5180/meals/280?variant=A#meal-recipe-heading", flush=True)
        subprocess.run(["bun", "run", "dev", "--host", "127.0.0.1", "--port", "5180", "--strictPort"],
                       cwd=ROOT / "frontend", env={**os.environ, "OBIAD_RECIPE_ASSETS": str(assets)}, check=True)


if __name__ == "__main__":
    main()
