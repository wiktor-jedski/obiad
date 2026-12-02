import type { SceneLoader } from "@animation-tools/scene-types";

/** Supply no drawings when the selected catalog has no animation map. */
export const scenes: ReadonlyMap<number, SceneLoader> = new Map();
