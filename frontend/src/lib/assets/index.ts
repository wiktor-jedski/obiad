import foodPlaceholderPng from "./food-placeholder.png";
import { mealImages } from "@catalog-images";
import type { SelectedFood } from "../../client/types.gen";

/** Bundled image for meals without a usable image. */
export const foodPlaceholderUrl: string = foodPlaceholderPng;

/** An unrelated food can reuse a selected meal's image key in a partial catalog. */
export function resolveFoodImage({
  foodObjectId,
  imageKey,
}: Pick<SelectedFood, "foodObjectId" | "imageKey">): string {
  return imageKey !== undefined && imageKey === `meal-${foodObjectId}`
    ? (mealImages.get(imageKey) ?? foodPlaceholderUrl)
    : foodPlaceholderUrl;
}
