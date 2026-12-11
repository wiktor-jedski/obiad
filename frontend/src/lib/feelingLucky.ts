const mealIds: readonly number[] = import.meta.env.OBIAD_MEAL_IDS ?? [];

/** Selects one embedded catalog ID uniformly at random. */
export function selectRandomMealId(): number {
  return mealIds[Math.floor(Math.random() * mealIds.length)];
}
