"""Exercise production and preview artwork selection without the production catalog."""

import base64
import hashlib
import json
import re
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main, skipUnless

from prepare_release import (
    DATA, git, matching_preview_meals, stage_animations, write_meal_images, write_recipe_bundle,
)

PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+a"
    "H1sAAAAASUVORK5CYII="
)


def image_imports(bundle: Path) -> list[Path]:
    module = (bundle / "generated-meal-images.ts").read_text()
    specifiers = re.findall(r'^import \w+ from (".*");$', module, re.MULTILINE)
    return [(bundle / json.loads(specifier)).resolve(strict=True) for specifier in specifiers]


class ReleaseAnimationsTest(TestCase):
    def setUp(self) -> None:
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.data = self.root / "data"
        self.data.mkdir()
        git(self.data, "init", "--quiet")
        self.animations = self.data / "animations"

    def test_selection_without_animation_stages_no_sources(self) -> None:
        commit = git(self.data, "write-tree")
        stage_animations(self.data, commit, set(), self.root)
        self.assertFalse((self.root / "animations").exists())
        self.animations.mkdir()
        (self.animations / "Orphan.svelte").write_text("<svg/>")
        git(self.data, "add", "animations")
        stage_animations(self.data, git(self.data, "write-tree"), set(), self.root)
        self.assertFalse((self.root / "animations").exists())

    def test_stages_only_flat_pinned_svelte_blobs_including_dependencies(self) -> None:
        self.animations.mkdir()
        sources = {
            "Plate.svelte": "<script>import Garnish from './Garnish.svelte';</script><Garnish/>",
            "Garnish.svelte": "<svg/>",
        }
        for name, content in sources.items():
            (self.animations / name).write_text(content)
        (self.animations / "notes.ts").write_text("export {};")
        (self.animations / "nested").mkdir()
        (self.animations / "nested" / "Other.svelte").write_text("<svg/>")
        git(self.data, "add", "animations")
        commit = git(self.data, "write-tree")
        (self.animations / "Plate.svelte").write_text("local edits")
        (self.animations / "Leftover.svelte").write_text("untracked artwork")
        stage_animations(self.data, commit, {"animations/Plate.svelte"}, self.root)
        staged = self.root / "animations"
        self.assertEqual({path.name: path.read_text() for path in staged.iterdir()}, sources)

    def test_untracked_entry_cannot_fill_a_gap_in_the_pin(self) -> None:
        self.animations.mkdir()
        (self.animations / "Garnish.svelte").write_text("<svg/>")
        git(self.data, "add", "animations")
        (self.animations / "Local.svelte").write_text("<svg/>")
        with self.assertRaisesRegex(ValueError, "absent from the pinned revision"):
            stage_animations(self.data, git(self.data, "write-tree"), {"animations/Local.svelte"}, self.root)

    def test_cannot_stage_a_link_to_another_checkout(self) -> None:
        self.animations.mkdir()
        unrelated = self.root / "Unrelated.svelte"
        unrelated.write_text("<svg/>")
        (self.animations / "Plate.svelte").symlink_to(unrelated)
        git(self.data, "add", "animations")
        with self.assertRaisesRegex(ValueError, "regular files"):
            stage_animations(self.data, git(self.data, "write-tree"), {"animations/Plate.svelte"}, self.root)

    def test_preview_selects_only_whole_matching_pinned_rows(self) -> None:
        first = {"id": 1, "source": "https://example.org/1", "macroProfile": {"fat": 2}}
        second = {"id": 2, "source": "https://example.org/2", "macroProfile": {"fat": 3}}
        unrelated = {**first, "macroProfile": {"fat": 4}}
        self.assertEqual(matching_preview_meals([unrelated], [first, second]), [])
        self.assertEqual(matching_preview_meals([unrelated, second], [first, second]), [second])

    def test_release_urls_select_the_checksummed_photo_layer(self) -> None:
        (self.data / "images").mkdir()
        (self.data / "images" / "Photo.PNG").write_bytes(PNG)
        release = self.root / "staging"
        bundle = release / "recipe-assets"
        bundle.mkdir(parents=True)
        identifiers = (7, 2)
        manifest = write_meal_images(
            bundle, self.data, [{"id": i, "imageKey": f"meal-{i}"} for i in identifiers],
            {i: {"image_path": "images/Photo.PNG"} for i in identifiers}, stage_images=True,
        )
        self.assertEqual(manifest, {
            f"meal-{i}": {"file": f"images/meal-{i}.png", "sha256": hashlib.sha256(PNG).hexdigest()}
            for i in identifiers
        })
        published = release.rename(self.root / ".release")
        staged = [published / manifest[f"meal-{i}"]["file"] for i in sorted(identifiers)]
        for path in staged:
            self.assertEqual(path.read_bytes(), PNG)
        registry = (published / "recipe-assets/generated-meal-images.ts").read_text()
        for key, image in manifest.items():
            self.assertIn(f'["{key}", "/{image["file"]}?v={image["sha256"]}"]', registry)

    def test_preview_stages_only_images_with_url_significant_paths(self) -> None:
        originals = self.data / "images"
        originals.mkdir()
        names = {1: "photo#1.png", 2: "photo?2.png", 3: "photo%203.png", 4: "photo 4.png"}
        for name in names.values():
            (originals / name).write_bytes(PNG)
        bundle = self.root / "recipe-assets"
        bundle.mkdir()
        write_meal_images(
            bundle, self.data, [{"id": i, "imageKey": f"meal-{i}"} for i in names],
            {i: {"image_path": f"images/{name}"} for i, name in names.items()}, stage_images=False,
        )
        copies = [bundle / "images" / f"meal-{i}.png" for i in (1, 2, 3)]
        self.assertEqual(image_imports(bundle), [*copies, originals / names[4]])
        self.assertEqual(sorted((bundle / "images").iterdir()), copies)
        for path in copies:
            self.assertEqual(path.read_bytes(), PNG)

    def test_image_link_cannot_escape_the_data_directory(self) -> None:
        outside = self.root / "outside"
        outside.mkdir()
        (outside / "photo.png").write_bytes(PNG)
        (self.data / "images").symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "within the data images directory"):
            write_meal_images(
                self.root, self.data, [{"id": 1, "imageKey": "meal-1"}],
                {1: {"image_path": "images/photo.png"}}, stage_images=False,
            )

    @skipUnless((DATA / "pyproject.toml").is_file(), "requires the pinned data authoring tools")
    def test_selected_bundle_generates_private_imports_only_for_matching_meals(self) -> None:
        # Use the real generator with three synthetic Meals, not a production catalog.
        for name in ("pyproject.toml", "uv.lock"):
            shutil.copyfile(DATA / name, self.data / name)
        shutil.copytree(DATA / "src", self.data / "src", ignore=shutil.ignore_patterns("__pycache__"))
        for directory in ("meals", "ingredients", "animations", "images"):
            (self.data / directory).mkdir()
        (self.data / "ingredients" / "1.json").write_text(json.dumps({
            "id": 1, "names": {"en": "Rice", "pl": "Ryż"},
        }))
        meals = {}
        pinned = []
        for identifier, artwork in enumerate(("Plate.svelte", "Bowl.svelte", None), start=1):
            names = {"en": f"Meal {identifier}", "pl": f"Posiłek {identifier}"}
            source = f"https://example.org/{identifier}"
            meal = {
                "id": identifier, "names": names, "source": source, "nutrition_basis": "g",
                "composition": [{"ingredient_id": 1, "quantity_g": 100}],
                "steps": [{"en": "Cook.", "pl": "Ugotuj."}],
                "yield": {"method": "summed_input_mass", "value": 100},
            }
            if artwork:
                meal["animation_path"] = f"animations/{artwork}"
                (self.animations / artwork).write_text("<svg/>")
                meal["image_path"] = f'images/"Meal {identifier}".png'
                (self.data / meal["image_path"]).write_bytes(PNG)
            meals[identifier] = meal
            (self.data / "meals" / f"{identifier}-meal-{identifier}.json").write_text(json.dumps(meal))
            pinned.append({
                "id": identifier, "source": source, "names": names, "nutritionBasis": "g",
                "macroProfile": {"protein": 2, "availableCarbohydrate": 12, "fat": 1},
            })
            if artwork:
                pinned[-1]["imageKey"] = f"meal-{identifier}"
        git(self.data, "add", "animations", "images", "meals", "ingredients")
        commit = git(self.data, "write-tree")
        selected = [pinned[0], {**pinned[1], "source": "https://example.org/different"}, pinned[2]]
        output = self.root / "recipe-assets"
        write_recipe_bundle(output, self.data, commit, matching_preview_meals(selected, pinned), meals)
        module = (output / "generated-meal-animations.ts").read_text()
        self.assertIn("@catalog-scene-files/Plate.svelte", module)
        self.assertNotIn("Bowl.svelte", module)
        self.assertEqual([row[0] for row in json.loads((output / "index.json").read_text())], [1, 3])
        self.assertTrue((output / "animations" / "Plate.svelte").is_file())
        self.assertEqual(image_imports(output), [self.data / meals[1]["image_path"]])
        image_module = (output / "generated-meal-images.ts").read_text()
        self.assertIn('["meal-1", mealImage1]', image_module)
        self.assertNotIn("meal-2", image_module)
        self.assertFalse((output.parent / "images").exists())
        for path in (output / "public" / "recipes").iterdir():
            recipe = json.loads(path.read_text())
            self.assertNotIn("animation_path", recipe)
            self.assertEqual(recipe["steps"], meals[recipe["id"]]["steps"])

        plain = self.root / "plain-assets"
        write_recipe_bundle(plain, self.data, commit, [pinned[2]], meals)
        self.assertNotIn("@catalog-scene-files/", (plain / "generated-meal-animations.ts").read_text())
        self.assertFalse((plain / "animations").exists())
        self.assertEqual(image_imports(plain), [])
        self.assertRegex((plain / "generated-meal-images.ts").read_text(), r"new Map\(\[\s*\]\)")


if __name__ == "__main__":
    main()
