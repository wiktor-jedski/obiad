import { expect, test } from "@playwright/test";
import { chooseLanguage } from "./header";
import { isLandingDialogueRequest } from "./request-purpose";

test("open a full recipe, scale its ingredients, then return to paged results", async ({
  page,
}) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  let searches = 0;
  page.on("request", (request) => {
    if (
      !isLandingDialogueRequest(request) &&
      request.url().endsWith("/substitutes/search")
    )
      searches++;
  });
  await page.goto("/");
  await chooseLanguage(page, "en");
  const search = page.getByRole("combobox");
  await search.fill("margherita");
  await page.getByRole("option", { name: "Pizza Margherita" }).click();
  const input = (field: string) =>
    page.locator(`[data-nutrition-editor=${field}]`);
  await input("quantity").fill("2");
  await input("quantity").press("Enter");
  const selectedLink = page.getByRole("link", { name: "Pizza Margherita" });
  await expect(selectedLink).toHaveAttribute("href", "/meals/1");
  await selectedLink.click();
  await expect(page).toHaveURL(/\/meals\/1$/);
  await expect(input("quantity")).toHaveValue("800");
  const source = page.getByRole("region", { name: "Source", exact: true });
  await expect(
    source.getByRole("link", { name: "example.org" }),
  ).toHaveAttribute("href", "https://example.org/recipes/1");
  const ingredients = page
    .locator("section[aria-labelledby=meal-ingredients-heading]")
    .getByRole("listitem");
  const steps = page.locator("ol").getByRole("button");
  const directions = {
    en: ["Mix in 200 g of tomato.", "Cook for 15 minutes."],
    pl: ["Dodaj 200 g pomidora i wymieszaj.", "Gotuj przez 15 minut."],
  };
  const caption = page.locator("figcaption");
  await expect(caption).toHaveText(directions.en[0]);
  await expect(steps.nth(0)).toHaveAccessibleName(directions.en[0]);
  await expect(
    page.getByText("Animation not yet available.", { exact: true }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Next recipe step" }).click();
  await expect(caption).toHaveText(directions.en[1]);
  await expect(steps.nth(1)).toHaveAttribute("aria-current", "step");
  await expect(
    page.getByRole("button", { name: "Next recipe step" }),
  ).toHaveCount(0);
  await input("protein").fill("40");
  await input("protein").press("Enter");
  await expect(input("quantity")).toHaveValue("400");
  await expect(input("calories")).toHaveValue("1000");
  await expect(input("carbohydrate")).toHaveValue("120");
  await expect(input("fat")).toHaveValue("40");
  await expect(ingredients).toHaveText([
    /Flour.*300\s*g/,
    /Drained tomatoes.*90\s*g/,
    /Water \(retained in food\).*10\s*g/,
    "Basil — to taste",
    "Water (discarded after cooking) — remaining cooking water",
  ]);
  await expect(caption).toHaveText(directions.en[1]);
  const scalingNote = page.getByText(
    /amounts in the steps are for the original recipe/i,
  );
  await expect(scalingNote).toBeVisible();
  await input("calories").fill("1502");
  await input("calories").press("Enter");
  await expect(input("quantity")).toHaveValue("601");
  await expect(ingredients).toHaveText([
    /Flour.*451\s*g/,
    /Drained tomatoes.*135\s*g/,
    /Water \(retained in food\).*15\s*g/,
    "Basil — to taste",
    "Water (discarded after cooking) — remaining cooking water",
  ]);
  await page.reload();
  await expect(input("quantity")).toHaveValue("800");
  await expect(scalingNote).toHaveCount(0);
  await steps.nth(1).click();
  await chooseLanguage(page, "pl");
  await expect(
    page.getByRole("heading", { name: "Przepis", exact: true }),
  ).toBeVisible();
  await expect(
    page.getByRole("listitem").filter({ hasText: "Mąka" }),
  ).toContainText("600 g");
  await expect(
    page.getByRole("listitem").filter({ hasText: "Bazylia" }),
  ).toHaveText("Bazylia — do smaku");
  await expect(ingredients.nth(1)).toHaveText("Odsączone pomidory — 180 g");
  await expect(ingredients.nth(2)).toContainText(
    "Woda (część pozostająca w daniu)",
  );
  await expect(ingredients.nth(4)).toHaveText(
    "Woda (część odrzucana) — reszta wody z gotowania",
  );
  await expect(steps.nth(0)).toHaveAccessibleName(directions.pl[0]);
  await expect(steps.nth(1)).toHaveAccessibleName(directions.pl[1]);
  await expect(steps.nth(1)).toHaveAttribute("aria-current", "step");
  await expect(caption).toHaveText(directions.pl[1]);
  await chooseLanguage(page, "en");
  await expect(caption).toHaveText(directions.en[1]);
  await expect(steps.nth(1)).toHaveAccessibleName(directions.en[1]);
  await page.goBack();
  await expect(search).toHaveValue("Pizza Margherita");
  await expect(input("quantity")).toHaveValue("2");
  const cards = page.locator("[data-result-card]");
  await page.locator("[data-pagination-sentinel]").scrollIntoViewIfNeeded();
  await expect(cards).toHaveCount(6);
  await expect(page.locator("[data-pagination-spinner]")).toHaveCount(0);
  const substitute = cards.getByRole("link", { name: "Lasagna" });
  await substitute.scrollIntoViewIfNeeded();
  const loaded = await cards.count();
  const requests = searches;
  const scroll = await page.evaluate(() => window.scrollY);
  await substitute.click();
  await expect(page).toHaveURL(/\/meals\/3$/);
  await expect(input("quantity")).toHaveValue("800");
  await page.goBack();
  await expect(cards).toHaveCount(loaded);
  await expect(input("quantity")).toHaveValue("2");
  await expect.poll(() => page.evaluate(() => window.scrollY)).toBe(scroll);
  expect(searches).toBe(requests);
});

test.describe("ingredient estimates", () => {
  test.use({ hasTouch: true });

  test("explains an estimated amount on hover, focus and touch", async ({
    page,
  }) => {
    await page.goto("/meals/1");
    await chooseLanguage(page, "en");
    const retained = page.getByRole("listitem").filter({
      hasText: "Water (retained in food)",
    });
    const marker = retained.getByRole("button", { name: "Estimated amount" });
    const explanation = page.getByRole("tooltip");
    const message = "This is an estimation. Read recipe for details.";
    await expect(explanation).toBeHidden();
    await marker.hover();
    await expect(explanation).toHaveText(message);
    await page.getByRole("heading", { name: "Ingredients" }).hover();
    await expect(explanation).toBeHidden();
    await marker.focus();
    await expect(marker).toHaveAccessibleDescription(message);
    await expect(explanation).toBeVisible();
    await marker.press("Escape");
    await expect(explanation).toBeHidden();
    await chooseLanguage(page, "pl");
    await page.getByRole("button", { name: "Ilość szacunkowa" }).tap();
    await expect(explanation).toHaveText(
      "To jest wartość szacunkowa. Szczegóły znajdziesz w przepisie.",
    );
  });
});
