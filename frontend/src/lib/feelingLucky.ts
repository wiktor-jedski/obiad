const embeddedMealIds = import.meta.env.OBIAD_MEAL_IDS;
if (embeddedMealIds === undefined || embeddedMealIds.length === 0) {
  throw new Error("OBIAD_MEAL_IDS must contain at least one catalog ID");
}

const mealIds: readonly number[] = embeddedMealIds;

/** Selects one embedded catalog ID uniformly at random. */
export function selectRandomMealId(): number {
  return mealIds[Math.floor(Math.random() * mealIds.length)];
}
