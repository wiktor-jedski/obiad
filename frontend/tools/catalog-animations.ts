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
const registry = resolve(
  assets ?? resolve(frontend, "src/lib/assets"),
  "generated-meal-animations.ts",
);
// Use a supplied bundle's code only when its caller has enabled it.
const enabled = process.env.OBIAD_CATALOG_ANIMATIONS ?? (assets ? "0" : "1");
/** Generated imports for this build, or the empty map for a catalog without artwork. */
export const animationRegistry =
  enabled === "1" && existsSync(registry)
    ? realpathSync(registry)
    : resolve(frontend, "src/lib/empty-scenes.ts");
