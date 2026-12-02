"""Exercise production and preview animation selection without the production catalog."""

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main

from prepare_release import git, matching_preview_meals, stage_animations


class ReleaseAnimationsTest(TestCase):
    def setUp(self) -> None:
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.data = self.root / "data"
        self.data.mkdir()
        git(self.data, "init", "--quiet")
        self.animations = self.data / "animations"

    def stage(self, name: str) -> Path:
        target = self.root / name
        stage_animations(self.data, git(self.data, "write-tree"), target)
        return target

    def test_missing_directory_or_registry_stages_an_empty_directory(self) -> None:
        self.assertEqual(list(self.stage("no-directory").iterdir()), [])
        self.animations.mkdir()
        (self.animations / "Plate.svelte").write_text("<svg/>")
        git(self.data, "add", "animations/Plate.svelte")
        # A local, untracked registry must not activate orphaned artwork from the pin.
        (self.animations / "scenes.ts").write_text("export const scenes = {};")
        self.assertEqual(list(self.stage("no-registry").iterdir()), [])

    def test_registry_stages_only_its_checked_in_tree(self) -> None:
        self.animations.mkdir()
        sources = {"scenes.ts": "export const scenes = {};", "Plate.svelte": "<svg/>"}
        for name, content in sources.items():
            (self.animations / name).write_text(content)
        (self.data / ".gitignore").write_text("Leftover.svelte\n")
        (self.animations / "Leftover.svelte").write_text("unrelated artwork")
        git(self.data, "add", ".")
        self.assertEqual({path.name: path.read_text() for path in self.stage("release").iterdir()}, sources)

    def test_registry_cannot_stage_a_link_to_another_checkout(self) -> None:
        self.animations.mkdir()
        (self.animations / "scenes.ts").write_text("export const scenes = {};")
        unrelated = self.root / "Unrelated.svelte"
        unrelated.write_text("<svg/>")
        (self.animations / "Plate.svelte").symlink_to(unrelated)
        git(self.data, "add", "animations")
        with self.assertRaisesRegex(ValueError, "regular files"):
            self.stage("release")

    def test_preview_selects_only_whole_matching_pinned_rows(self) -> None:
        first = {"id": 1, "source": "https://example.org/1", "macroProfile": {"fat": 2}}
        second = {"id": 2, "source": "https://example.org/2", "macroProfile": {"fat": 3}}
        unrelated = {**first, "macroProfile": {"fat": 4}}
        self.assertEqual(matching_preview_meals([unrelated], [first, second]), [])
        self.assertEqual(matching_preview_meals([unrelated, second], [first, second]), [second])


if __name__ == "__main__":
    main()
