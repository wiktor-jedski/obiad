import { existsSync, realpathSync } from "node:fs";
import { resolve } from "node:path";
import process from "node:process";
import { fileURLToPath } from "node:url";

const frontend = fileURLToPath(new URL("../", import.meta.url));
/** Directory containing the frontend's shared drawing tools. */
export const animationTools = resolve(frontend, "src/lib/components");
const registry = resolve(frontend, "../data/animations/scenes.ts");
// An explicit recipe bundle need not come from the sibling data checkout.
const useCheckout =
  process.env.OBIAD_CATALOG_ANIMATIONS ??
  (process.env.OBIAD_RECIPE_ASSETS ? "0" : "1");
/** Registry to use for this build or test run. */
export const animationRegistry =
  useCheckout === "1" && existsSync(registry)
    ? realpathSync(registry)
    : resolve(frontend, "src/lib/empty-scenes.ts");
