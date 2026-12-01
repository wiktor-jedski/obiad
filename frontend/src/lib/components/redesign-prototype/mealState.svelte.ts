import { loadMealRecipe, type MealRecipe } from "../../recipes";
import {
  projectSubstitutePage,
  type ProjectedMacronutrients,
} from "../../substituteProjection";
import type { LocalizedNames } from "../../../client/types.gen";

/** Load state of one meal recipe. */
export type MealStatus = "loading" | "ready" | "missing" | "error";

/** One ingredient of the recipe at the selected portion. */
export interface MealIngredient {
  readonly names: LocalizedNames;
  readonly grams?: number;
  readonly amount?: LocalizedNames;
  readonly toTaste: boolean;
}

/** Recipe state with the scaled ingredient list and nutrition values. */
export interface MealState {
  /** Load state of the recipe. */
  readonly status: MealStatus;
  /** The loaded recipe. */
  readonly recipe: MealRecipe | undefined;
  /** Selected portion amount in base units. */
  readonly portion: number;
  /** Maximum accepted portion in base units. */
  readonly maximum: number;
  /** Scale factor applied to the authored ingredient amounts. */
  readonly scale: number;
  /** Calories of the selected portion. */
  readonly calories: number;
  /** Macronutrients of the selected portion. */
  readonly macros: ProjectedMacronutrients;
  /** Ingredients scaled to the selected portion. */
  readonly ingredients: readonly MealIngredient[];
  /** Applies a new portion amount. */
  setPortion: (value: number) => boolean;
}

const MAXIMUM_PORTION = 100_000;

/** Creates the meal state of one recipe id. */
export function createMealState(id: number): MealState {
  let status = $state<MealStatus>("loading");
  let recipe = $state<MealRecipe | undefined>(undefined);
  let portion = $state<number | undefined>(undefined);

  const scale = $derived(
    recipe === undefined || portion === undefined
      ? 1
      : portion / recipe.quantity.value,
  );
  const projection = $derived(
    recipe === undefined
      ? undefined
      : projectSubstitutePage(
          {
            foodObjectId: recipe.id,
            names: recipe.names,
            imageKey: recipe.imageKey,
            baseUnit: recipe.quantity.unit,
            macroProfile: recipe.macroProfile,
          },
          [],
          {
            value: portion ?? recipe.quantity.value,
            unit: recipe.quantity.unit,
          },
        ),
  );

  $effect(() => {
    let cancelled = false;
    status = "loading";
    void loadMealRecipe(id).then(
      (loaded) => {
        if (cancelled) return;
        if (loaded === undefined) {
          status = "missing";
          return;
        }
        recipe = loaded;
        portion = loaded.quantity.value;
        status = "ready";
      },
      () => {
        if (cancelled) return;
        status = "error";
      },
    );
    return () => {
      cancelled = true;
    };
  });

  return {
    get status() {
      return status;
    },
    get recipe() {
      return recipe;
    },
    get portion() {
      return portion ?? recipe?.quantity.value ?? 100;
    },
    maximum: MAXIMUM_PORTION,
    get scale() {
      return scale;
    },
    get calories() {
      return projection?.inputCalories ?? 0;
    },
    get macros() {
      return (
        projection?.inputMacronutrients ?? {
          protein: 0,
          carbohydrate: 0,
          fat: 0,
        }
      );
    },
    get ingredients() {
      if (recipe === undefined) return [];
      return recipe.ingredients.map((ingredient) => {
        if ("grams" in ingredient) {
          return {
            names: ingredient.names,
            grams: ingredient.grams * scale,
            toTaste: false,
          };
        }
        if ("amount" in ingredient) {
          return {
            names: ingredient.names,
            amount: ingredient.amount,
            toTaste: false,
          };
        }
        return { names: ingredient.names, toTaste: true };
      });
    },
    setPortion(value: number) {
      if (!Number.isFinite(value) || value <= 0 || value > MAXIMUM_PORTION) {
        return false;
      }
      portion = value;
      return true;
    },
  };
}
