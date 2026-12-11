/// <reference types="vite/client" />

/** Values supplied by the frontend build. */
interface ImportMetaEnv {
  readonly VITE_DATA_COMMIT?: string;
  readonly OBIAD_MEAL_IDS?: readonly number[];
  readonly OBIAD_RECIPE_INDEX?: readonly [
    number,
    import("./client/types.gen").LocalizedNames,
    string,
  ][];
}

declare module "@catalog-images" {
  /** Image URLs for the catalog selected by the build. */
  export const mealImages: ReadonlyMap<string, string>;
}

declare module "@catalog-animations" {
  /** Scene loaders for the catalog selected by the build. */
  export const scenes: ReadonlyMap<
    number,
    import("./lib/components/scene-types").SceneLoader
  >;
}
