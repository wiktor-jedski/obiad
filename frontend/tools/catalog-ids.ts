import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import process from "node:process";
import { fileURLToPath } from "node:url";

const frontend = fileURLToPath(new URL("../", import.meta.url));
const dummyCatalog = resolve(frontend, "../backend/catalog/dummy.json");
const releaseManifest = resolve(frontend, "../.release/release.json");

interface CatalogFile {
  foodObjects: { id: number }[];
}

interface ReleaseManifest {
  mealIds: number[];
}

function validIds(ids: readonly number[], source: string): number[] {
  if (ids.length === 0) {
    throw new Error(`${source} contains no catalog IDs`);
  }
  if (new Set(ids).size !== ids.length) {
    throw new Error(`${source} contains duplicate catalog IDs`);
  }
  for (const id of ids) {
    if (!Number.isSafeInteger(id) || id < 1) {
      throw new Error(`${source} contains an invalid catalog ID: ${id}`);
    }
  }
  return [...ids];
}

function readCatalogIds(path: string): number[] {
  // SAFETY: The backend validates the selected or dummy catalog before use.
  const catalog = JSON.parse(readFileSync(path, "utf8")) as CatalogFile;
  if (!Array.isArray(catalog.foodObjects)) {
    throw new Error(`${path} has no foodObjects array`);
  }
  return validIds(
    catalog.foodObjects.map((food) => food.id),
    path,
  );
}

function readReleaseIds(): number[] {
  // SAFETY: validate_release.py checks the manifest before publication.
  const manifest = JSON.parse(
    readFileSync(releaseManifest, "utf8"),
  ) as ReleaseManifest;
  if (!Array.isArray(manifest.mealIds)) {
    throw new Error(`${releaseManifest} has no mealIds array`);
  }
  return validIds(manifest.mealIds, releaseManifest);
}

/** Returns the catalog IDs for a build; a release manifest wins over dummy data. */
export function buildMealIds(command: "build" | "serve"): number[] {
  const catalog = process.env.OBIAD_CATALOG_PATH;
  if (catalog !== undefined) {
    return readCatalogIds(resolve(catalog));
  }
  if (command === "build" && existsSync(releaseManifest)) {
    return readReleaseIds();
  }
  return readCatalogIds(dummyCatalog);
}
