import { afterAll, beforeAll, expect, test } from "bun:test";
import {
  copyFileSync,
  mkdirSync,
  mkdtempSync,
  rmSync,
  symlinkSync,
  writeFileSync,
} from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";

const frontend = resolve(import.meta.dir, "../../..");
const root = mkdtempSync(join(tmpdir(), "obiad-catalog-artwork-"));
const bundle = join(root, "bundle");
const emptyBundle = join(root, "empty-bundle");

beforeAll(() => {
  // Exercise the real preload, aliases and app resolver without touching a
  // developer's manually generated registry (even if it doesn't exist).
  for (const file of [
    "tsconfig.json",
    "tools/catalog-artwork.ts",
    "src/lib/test-setup.ts",
    "src/lib/assets/index.ts",
    "src/lib/assets/food-placeholder.png",
    "src/lib/empty-images.ts",
  ]) {
    mkdirSync(dirname(join(root, file)), { recursive: true });
    copyFileSync(join(frontend, file), join(root, file));
  }
  symlinkSync(join(frontend, "node_modules"), join(root, "node_modules"));
  mkdirSync(bundle);
  mkdirSync(emptyBundle);
  for (const [dir, url] of [
    [join(root, "src/lib/assets"), "/standalone.png"],
    [bundle, "/selected.png"],
  ]) {
    writeFileSync(
      join(dir, "generated-meal-images.ts"),
      `export const mealImages = new Map([["meal-7", "${url}"]]);`,
    );
  }
});

afterAll(() => rmSync(root, { recursive: true, force: true }));

function resolveImages(assets?: string, artwork?: string): string[] {
  // Selectors and imported registries are cached per process, as in a launch.
  const env = { ...process.env };
  if (assets === undefined) delete env.OBIAD_RECIPE_ASSETS;
  else env.OBIAD_RECIPE_ASSETS = assets;
  if (artwork === undefined) delete env.OBIAD_CATALOG_ARTWORK;
  else env.OBIAD_CATALOG_ARTWORK = artwork;
  const result = Bun.spawnSync(
    [
      process.execPath,
      "--preload",
      "./src/lib/test-setup.ts",
      "--eval",
      `import { resolveFoodImage, foodPlaceholderUrl } from "./src/lib/assets";
       console.log(JSON.stringify([
         { foodObjectId: 7, imageKey: "meal-7" },
         { foodObjectId: 8, imageKey: "meal-7" },
         { foodObjectId: 8, imageKey: "meal-8" },
         { foodObjectId: 7 },
       ].map(food => {
         const url = resolveFoodImage(food);
         return url === foodPlaceholderUrl ? "placeholder" : url;
       })));`,
    ],
    { cwd: root, env },
  );
  if (result.exitCode !== 0) throw new Error(result.stderr.toString());
  return JSON.parse(result.stdout.toString());
}

const placeholders = Array<string>(4).fill("placeholder");

test("standalone development uses its optional locally generated map", () => {
  expect(resolveImages()).toEqual([
    "/standalone.png",
    ...placeholders.slice(1),
  ]);
});

test("an opted-in bundle supplies artwork only for the owning food", () => {
  expect(resolveImages(bundle, "1")).toEqual([
    "/selected.png",
    ...placeholders.slice(1),
  ]);
});

test("dummy mode, a bundle without opt-in and a missing bundle map do not inherit local photos", () => {
  expect(resolveImages(undefined, "0")).toEqual(placeholders);
  expect(resolveImages(bundle)).toEqual(placeholders);
  expect(resolveImages(emptyBundle, "1")).toEqual(placeholders);
});
