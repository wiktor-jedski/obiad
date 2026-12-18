#!/usr/bin/env python3
"""Package the pinned catalog, images, recipes, and optional animation sources."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

from recipe_assets import read_records, write_recipe_assets

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUTPUT = ROOT / ".release"


def git(directory: Path, *arguments: str) -> str:
    """Read one Git value without changing the checkout."""
    return subprocess.check_output(
        ["git", "-C", str(directory), *arguments], text=True
    ).strip()


def data_commit() -> str:
    """Require a clean data checkout at the application's pinned revision."""
    entry = git(ROOT, "ls-tree", "HEAD", "data").split()
    if len(entry) != 4 or entry[:2] != ["160000", "commit"]:
        raise ValueError("data must be a committed Git submodule")
    commit = git(DATA, "rev-parse", "HEAD")
    if commit != entry[2] or re.fullmatch(r"[0-9a-f]{40}", commit) is None:
        raise ValueError("run git submodule update --init data to use the pinned data revision")
    if git(DATA, "status", "--porcelain", "--untracked-files=all"):
        raise ValueError("the data checkout must be clean before release preparation")
    return commit


def digest(path: Path) -> str:
    """Hash a release file without loading it into memory."""
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def export_catalog(path: Path) -> list[dict]:
    """Read the validated Food Objects calculated by the data exporter."""
    subprocess.run(
        ["uv", "run", "--project", str(DATA), "--frozen", "obiad-data",
         "export-catalog", "--ingredients-dir", str(DATA / "ingredients"),
         "--meals-dir", str(DATA / "meals"), "--schema", str(ROOT / "api/catalog.schema.json"),
         "--output", str(path)],
        cwd=ROOT, check=True,
    )
    return json.loads(path.read_text())["foodObjects"]


def stage_animations(data: Path, commit: str, entries: set[str], output: Path) -> None:
    """Include pinned sibling components for the selected animation entry points."""
    if not entries:
        return
    with tempfile.TemporaryFile() as archive:
        subprocess.run(
            ["git", "-C", str(data), "archive", "--format=tar", commit, "--",
             ":(top,glob)animations/*.svelte"],
            stdout=archive, check=True,
        )
        archive.seek(0)
        staged = set()
        with tarfile.open(fileobj=archive, mode="r:") as sources:
            for source in sources:
                if source.isdir():
                    continue
                if not source.isfile() or Path(source.name).parent != Path("animations"):
                    raise ValueError("animation sources must be regular files directly under data/animations")
                sources.extract(source, output, filter="data")
                staged.add(source.name)
    if missing := entries - staged:
        raise ValueError(f"animation sources absent from the pinned revision: {sorted(missing)}")


def write_meal_images(
    output: Path, data: Path, objects: list[dict], meals: dict[int, dict], *, stage_images: bool
) -> dict[str, dict[str, str]]:
    """Import selected originals for preview, or stage and checksum them for release."""
    originals = data.resolve() / "images"
    staged = (output.parent if stage_images else output) / "images"
    if stage_images:
        staged.mkdir()
    manifest = {}
    imports = []
    entries = []
    for item in sorted(objects, key=lambda row: row["id"]):
        key = item.get("imageKey")
        if key is None:
            continue
        identifier = item["id"]
        if key != f"meal-{identifier}":
            raise ValueError("catalog image key does not match the Meal ID")
        image = (data / meals[identifier]["image_path"]).resolve(strict=True)
        if not image.is_relative_to(originals) or not image.is_file():
            raise ValueError("Meal image must be a file within the data images directory")
        # A Vite import is a URL: delimiters, escapes and stripped whitespace are not literal.
        if stage_images or re.search(r"[?#%\t\r\n]", str(image)):
            if not stage_images:
                staged.mkdir(exist_ok=True)
            target = staged / f"{key}{image.suffix.lower()}"
            shutil.copyfile(image, target)
            image = target
        if stage_images:
            # A fresh checkout must produce the same photo layer as the previous build.
            image.chmod(0o644)
            os.utime(image, (0, 0))
            manifest[key] = {"file": image.relative_to(output.parent).as_posix(), "sha256": digest(image)}
            url = f"/images/{image.name}?v={manifest[key]['sha256']}"
            entries.append(f"  [{json.dumps(key)}, {json.dumps(url)}],")
            continue
        relative = Path(os.path.relpath(image, output)).as_posix()
        if not relative.startswith(("./", "../")):
            relative = f"./{relative}"
        variable = f"mealImage{identifier}"
        imports.append(f"import {variable} from {json.dumps(relative)};")
        entries.append(f"  [{json.dumps(key)}, {variable}],")
    if stage_images:
        staged.chmod(0o755)
        os.utime(staged, (0, 0))
    (output / "generated-meal-images.ts").write_text("\n".join([
        *imports, "", "/** Maps selected Meal keys to their bundled images. */",
        "export const mealImages: ReadonlyMap<string, string> = new Map([",
        *entries, "]);", "",
    ]), encoding="utf-8")
    return manifest


def write_recipe_bundle(
    output: Path, data: Path, commit: str, objects: list[dict], meals: dict[int, dict],
    *, stage_images: bool = False,
) -> dict[str, dict[str, str]]:
    """Build recipes and artwork from one selection, returning any staged image manifest."""
    write_recipe_assets(output, objects, meals, data / "ingredients")
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json") as selection:
        json.dump({"foodObjects": [{"id": item["id"]} for item in objects]}, selection)
        selection.flush()
        subprocess.run(
            ["uv", "run", "--project", str(data), "--frozen", "obiad-generate-meal-animations",
             "--output", str(output / "generated-meal-animations.ts"), "--catalog", selection.name],
            cwd=data, check=True,
        )
    selected = (meals[item["id"]] for item in objects)
    entries = {meal["animation_path"] for meal in selected if "animation_path" in meal}
    stage_animations(data, commit, entries, output)
    return write_meal_images(output, data, objects, meals, stage_images=stage_images)


def matching_preview_meals(selected: list[dict], pinned: list[dict]) -> list[dict]:
    """An ID or source URL alone cannot establish that two recipes are the same."""
    canonical = {item["id"]: item for item in pinned}
    return [item for item in selected if item == canonical.get(item["id"])]


def prepare_preview_recipes(catalog: Path, temporary: Path) -> Path | None:
    """Prepare details only for selected rows identical to the pinned export."""
    if not (DATA / "meals").is_dir():
        return None
    commit = data_commit()
    pinned = export_catalog(temporary / "pinned.json")
    selected = json.loads(catalog.read_text())["foodObjects"]
    matches = matching_preview_meals(selected, pinned)
    if not matches:
        return None
    output = temporary / "recipe-assets"
    write_recipe_bundle(output, DATA, commit, matches, read_records(DATA / "meals"))
    if data_commit() != commit:
        raise ValueError("data changed during preview preparation")
    return output


def prepare_synthetic(release: Path) -> tuple[list[dict], dict[str, dict[str, str]]]:
    """Stage only public fixtures, even if a private checkout exists locally."""
    with tempfile.TemporaryDirectory(prefix="obiad-fixtures-") as directory:
        work = Path(directory)
        subprocess.run(
            [sys.executable, str(ROOT / "frontend/e2e/prepare_recipes.py"), directory, "--release"],
            check=True,
        )
        catalog = (work / "catalog.json").rename(release / "catalog.json")
        objects = json.loads(catalog.read_text())["foodObjects"]
        recipes = (work / "bundle").rename(release / "recipe-assets")
        meals = read_records(work / "meals")
        return objects, write_meal_images(recipes, work, objects, meals, stage_images=True)


def prepare(*, synthetic: bool = False) -> None:
    """Export validated Meals and publish the completed build inputs."""
    commit = git(ROOT, "rev-parse", "HEAD") if synthetic else data_commit()
    with tempfile.TemporaryDirectory(prefix="obiad-release-") as temporary:
        release = Path(temporary)
        recipes = release / "recipe-assets"
        if synthetic:
            objects, images = prepare_synthetic(release)
        else:
            objects = export_catalog(release / "catalog.json")
            meals = read_records(DATA / "meals")
            if set(meals) != {item["id"] for item in objects}:
                raise ValueError("catalog IDs do not match the pinned Meal records")
            images = write_recipe_bundle(recipes, DATA, commit, objects, meals, stage_images=True)
            if data_commit() != commit:
                raise ValueError("data changed during release preparation")
        (release / "catalog.json").chmod(0o644)
        if len(objects) < 10:
            raise ValueError("production requires at least ten validated Meals")
        manifest = {
            "schemaVersion": 2, "dataCommit": commit,
            "catalogSha256": digest(release / "catalog.json"),
            "recipeIndexSha256": digest(recipes / "index.json"),
            "mealIds": sorted(item["id"] for item in objects), "images": images,
        }
        (release / "release.json").write_text(json.dumps(manifest, indent=2) + "\n")
        staged = ROOT / ".release-next"
        if staged.exists():
            raise ValueError("remove the incomplete .release-next directory before retrying")
        try:
            shutil.copytree(release, staged)
            staged.chmod(0o755)
            if OUTPUT.exists():
                shutil.rmtree(OUTPUT)
            os.replace(staged, OUTPUT)
        finally:
            if staged.exists():
                shutil.rmtree(staged)
    print(f"Prepared {len(objects)} Meals from {commit} in .release/")


def main() -> int:
    """Prepare release inputs without accepting them for publication."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--synthetic", action="store_true", help="use only the browser test fixtures")
    args = parser.parse_args()
    try:
        prepare(synthetic=args.synthetic)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        print(f"release preparation failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
