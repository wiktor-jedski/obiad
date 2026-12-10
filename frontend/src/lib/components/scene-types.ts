import type { Component } from "svelte";

/** Load the catalog drawing that accepts a meal step and its playback progress. */
export type SceneLoader = () => Promise<{
  default: Component<{ step: number; progress: number }>;
}>;
