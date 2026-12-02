import type { Component } from "svelte";

/** Load the drawing for steps up to and including lastStep. */
export type SceneRange = readonly [
  lastStep: number,
  load: () => Promise<{ default: Component<{ step: number; progress: number }> }>,
];
