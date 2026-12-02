"""Exercise production and preview animation selection without the production catalog."""

import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main, skipUnless

from prepare_release import DATA, git, matching_preview_meals, stage_animations, write_recipe_bundle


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

    @skipUnless((DATA / "pyproject.toml").is_file(), "requires the pinned data authoring tools")
    def test_selected_bundle_generates_private_imports_only_for_matching_meals(self) -> None:
        # Use the real generator with three synthetic Meals, not a production catalog.
        for name in ("pyproject.toml", "uv.lock"):
            shutil.copyfile(DATA / name, self.data / name)
        shutil.copytree(DATA / "src", self.data / "src", ignore=shutil.ignore_patterns("__pycache__"))
        for directory in ("meals", "ingredients", "animations"):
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
                "composition": [{"ingredient_id": 1, "quantity_g": 100}], "steps": ["Cook."],
                "yield": {"method": "summed_input_mass", "value": 100},
            }
            if artwork:
                meal["animation_path"] = f"animations/{artwork}"
                (self.animations / artwork).write_text("<svg/>")
            meals[identifier] = meal
            (self.data / "meals" / f"{identifier}-meal-{identifier}.json").write_text(json.dumps(meal))
            pinned.append({
                "id": identifier, "source": source, "names": names, "nutritionBasis": "g",
                "macroProfile": {"protein": 2, "availableCarbohydrate": 12, "fat": 1},
            })
        git(self.data, "add", "animations", "meals", "ingredients")
        commit = git(self.data, "write-tree")
        selected = [pinned[0], {**pinned[1], "source": "https://example.org/different"}, pinned[2]]
        output = self.root / "recipe-assets"
        write_recipe_bundle(output, self.data, commit, matching_preview_meals(selected, pinned), meals)
        module = (output / "generated-meal-animations.ts").read_text()
        self.assertIn("@catalog-scene-files/Plate.svelte", module)
        self.assertNotIn("Bowl.svelte", module)
        self.assertEqual([row[0] for row in json.loads((output / "index.json").read_text())], [1, 3])
        self.assertTrue((output / "animations" / "Plate.svelte").is_file())
        for path in (output / "public" / "recipes").iterdir():
            self.assertNotIn("animation_path", json.loads(path.read_text()))

        plain = self.root / "plain-assets"
        write_recipe_bundle(plain, self.data, commit, [pinned[2]], meals)
        self.assertNotIn("@catalog-scene-files/", (plain / "generated-meal-animations.ts").read_text())
        self.assertFalse((plain / "animations").exists())


if __name__ == "__main__":
    main()
