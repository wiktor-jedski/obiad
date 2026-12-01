import { client } from "../../../client/client.gen";
import { searchSubstitutes } from "../../substitutionSearch";
import {
  projectSubstitutePage,
  type ProjectedMacronutrients,
} from "../../substituteProjection";
import type {
  FoodQuantity,
  GetRandomFoodResponses,
  LocalizedNames,
} from "../../../client/types.gen";

/** One meal of the live example pair. */
export interface ExampleMeal {
  /** Localized meal names. */
  readonly names: LocalizedNames;
  /** Bundled image key of the meal. */
  readonly imageKey?: string;
  /** Portion of the meal. */
  readonly quantity: FoodQuantity;
  /** Calories of the portion. */
  readonly calories: number;
  /** Macronutrients of the portion. */
  readonly macros: ProjectedMacronutrients;
}

/** Load state of the live example. */
export type ExampleStatus = "loading" | "ready" | "error";

/** The live example pair shown next to the search field. */
export interface ExampleState {
  /** Load state of the example. */
  readonly status: ExampleStatus;
  /** The meal the visitor already ate. */
  readonly original: ExampleMeal | undefined;
  /** The suggested replacement. */
  readonly swap: ExampleMeal | undefined;
}

/** Loads one random meal with its first substitute. */
export async function loadExample(): Promise<ExampleState> {
  try {
    const selected = await client.get<
      GetRandomFoodResponses,
      never,
      true,
      "data"
    >({
      url: "/api/v1/food-objects/random",
      headers: { "X-Obiad-Request-Purpose": "landing-dialogue" },
      throwOnError: true,
      responseStyle: "data",
    });
    const response = await searchSubstitutes({
      foodObjectId: selected.foodObjectId,
      pageIndex: 0,
      headers: { "X-Obiad-Request-Purpose": "landing-dialogue" },
    });
    const quantity: FoodQuantity =
      response.selectedFood.serving !== undefined
        ? { value: 1, unit: "serving" }
        : { value: 100, unit: response.selectedFood.baseUnit };
    const projected = projectSubstitutePage(
      response.selectedFood,
      response.items,
      quantity,
    );
    const alternative = projected.items[0];
    if (!alternative)
      return { status: "error", original: undefined, swap: undefined };
    return {
      status: "ready",
      original: {
        names: response.selectedFood.names,
        imageKey: response.selectedFood.imageKey,
        quantity,
        calories: projected.inputCalories,
        macros: projected.inputMacronutrients,
      },
      swap: {
        names: alternative.names,
        imageKey: alternative.imageKey,
        quantity: {
          value: alternative.matchedQuantity.value,
          unit: alternative.matchedQuantity.unit,
        },
        calories: alternative.calories,
        macros: alternative.macronutrients,
      },
    };
  } catch {
    return { status: "error", original: undefined, swap: undefined };
  }
}
