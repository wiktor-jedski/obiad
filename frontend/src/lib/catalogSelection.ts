import type { AllowedQuantity, SelectedFood } from "../client/types.gen";
import type { InterfaceLanguage } from "./i18n";
import type { QuantityUnit, SelectedFoodObject } from "./interactionState";

const MAX_BASE_QUANTITY = 100_000;

/** Derives the editable units the backend advertises for a catalog food. */
export function allowedQuantitiesFor(
  baseUnit: "g" | "ml",
  serving: number | undefined,
): AllowedQuantity[] {
  if (serving === undefined) {
    return [{ unit: baseUnit, maximumValue: MAX_BASE_QUANTITY }];
  }
  return [
    {
      unit: "serving",
      maximumValue: Math.floor(MAX_BASE_QUANTITY / serving),
    },
    { unit: baseUnit, maximumValue: MAX_BASE_QUANTITY },
  ];
}

/** Derives the catalog default quantity: 1 serving or 100 base units. */
export function defaultQuantityFor(
  baseUnit: "g" | "ml",
  serving: number | undefined,
): { value: number; unit: QuantityUnit } {
  return serving === undefined
    ? { value: 100, unit: baseUnit }
    : { value: 1, unit: "serving" };
}

/** Builds the selected-food basis from a Substitution Search response. */
export function selectionFromCatalog(
  food: SelectedFood,
  capturedLanguage: InterfaceLanguage,
): SelectedFoodObject {
  return {
    kind: "catalog",
    foodObjectId: food.foodObjectId,
    names: food.names,
    quantity: defaultQuantityFor(food.baseUnit, food.serving),
    allowedQuantities: allowedQuantitiesFor(food.baseUnit, food.serving),
    capturedLanguage,
  };
}
