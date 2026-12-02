import { existsSync, realpathSync } from "node:fs";
import { resolve } from "node:path";
import process from "node:process";
import { fileURLToPath } from "node:url";

const frontend = fileURLToPath(new URL("../", import.meta.url));
/** Directory containing the frontend's shared drawing tools. */
export const animationTools = resolve(frontend, "src/lib/components");
const assets = process.env.OBIAD_RECIPE_ASSETS;
/** Directory containing the scene files selected for this build. */
export const sceneFiles = assets
  ? resolve(assets, "animations")
  : resolve(frontend, "../data/animations");
// Explicit bundles are opt-in. Never fall back to another catalog's registries.
const enabled = process.env.OBIAD_CATALOG_ARTWORK ?? (assets ? "0" : "1");
const registryDir = assets || resolve(frontend, "src/lib/assets");

function registry(generated: string, fallback: string): string {
  const path = resolve(registryDir, generated);
  return enabled === "1" && existsSync(path)
    ? realpathSync(path)
    : resolve(frontend, "src/lib", fallback);
}

/** Generated scene imports for the selected catalog. */
export const animationRegistry = registry(
  "generated-meal-animations.ts",
  "empty-scenes.ts",
);
/** Generated photo imports for the selected catalog. */
export const imageRegistry = registry(
  "generated-meal-images.ts",
  "empty-images.ts",
);
