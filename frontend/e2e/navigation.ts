import { expect, type Page } from "@playwright/test";

const SUBSTITUTES_BUTTON =
  /^(Find substitutes for this meal|Znajdź zamienniki dla tego dania)$/;

/** Selects a suggestion and waits for its meal page. */
export async function selectMealFromSearch(
  page: Page,
  query: string,
  foodObjectId: number,
): Promise<void> {
  const search = page.getByRole("combobox", { name: /^(Search|Szukaj)$/ });
  await search.fill(query);
  await page.locator(`#food-suggestion-option-${foodObjectId}`).click();
  await expect(page).toHaveURL(new RegExp(`/meals/${foodObjectId}$`));
  await expect(
    page.locator(`[data-meal-page="${foodObjectId}"]`),
  ).toBeVisible();
}

/** Activates the meal-page entry that opens the substitution view. */
export async function openSubstitutionsFromMeal(
  page: Page,
  foodObjectId: number,
): Promise<void> {
  await page.getByRole("link", { name: SUBSTITUTES_BUTTON }).click();
  await expect(page).toHaveURL(
    new RegExp(`/meals/${foodObjectId}/substitutions$`),
  );
}

/** Selects a suggestion, opens its meal page, and enters the substitutions. */
export async function openSubstitutions(
  page: Page,
  query: string,
  foodObjectId: number,
): Promise<void> {
  await selectMealFromSearch(page, query, foodObjectId);
  await openSubstitutionsFromMeal(page, foodObjectId);
}
