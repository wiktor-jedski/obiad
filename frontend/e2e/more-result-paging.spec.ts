import { chooseLanguage } from "./header";
import { expect, test } from "@playwright/test";
import { isLandingDialogueRequest } from "./request-purpose";
import type { SubstituteSearchRequest } from "../src/client/types.gen";

const PIZZA_ALL_PAGES: readonly (readonly number[])[] = [
  [13, 29, 3],
  [26, 35, 10],
  [21, 30, 14],
  [33, 4, 34],
  [15, 28, 36],
  [24, 32, 25],
  [31, 17, 16],
  [12, 38, 8],
  [22, 20, 37],
  [27, 7, 6],
  [9, 11, 5],
  [18, 19, 23],
] as const;

const CHICKEN_ALL_PAGES: readonly (readonly number[])[] = [
  [23, 11, 20],
  [6, 7, 17],
  [12, 38, 16],
  [22, 33, 27],
  [10, 15, 30],
  [29, 3, 21],
  [34, 2, 13],
  [1, 4, 28],
  [26, 24, 36],
  [14, 35, 25],
  [32, 31, 18],
  [19, 8, 37],
  [9],
] as const;

for (const fixture of [
  {
    language: "en",
    query: "margherita",
    id: 1,
    pages: PIZZA_ALL_PAGES,
    quantity: "2",
    calories: "1750 kcal",
  },
  {
    language: "pl",
    query: "kurczaka",
    id: 5,
    pages: CHICKEN_ALL_PAGES,
    quantity: "200",
    calories: "313 kcal",
  },
] as const) {
  test(`${fixture.language}: bottom scrolling appends every page and a new search resets the portion`, async ({
    page,
  }) => {
    test.setTimeout(90000);
    const posts: SubstituteSearchRequest[] = [];
    page.on("request", (request) => {
      if (
        !isLandingDialogueRequest(request) &&
        request.method() === "POST" &&
        request.url().includes("/substitutes/search")
      )
        posts.push(request.postDataJSON());
    });
    await page.goto("/");
    await chooseLanguage(page, fixture.language);
    const search = page.getByRole("combobox", { name: /^(Search|Szukaj)$/ });
    await search.fill(fixture.query);
    await page.locator(`#food-suggestion-option-${fixture.id}`).click();
    const cards = page.locator("[data-result-card]");
    await expect(cards).toHaveCount(3);
    await cards
      .first()
      .evaluate((card) => card.setAttribute("data-retained-card", "true"));
    for (let index = 1; index < fixture.pages.length; index += 1) {
      await page.locator("[data-pagination-sentinel]").scrollIntoViewIfNeeded();
      await expect(cards).toHaveCount(
        fixture.pages.slice(0, index + 1).flat().length,
      );
      await expect(page.locator("[data-pagination-spinner]")).toHaveCount(0);
      expect(
        await cards.evaluateAll((elements) =>
          elements.map((element) =>
            Number(element.getAttribute("data-food-object-id")),
          ),
        ),
      ).toEqual(fixture.pages.slice(0, index + 1).flat());
      await expect(cards.first()).toHaveAttribute("data-retained-card", "true");
      expect(await page.evaluate(() => window.scrollY)).toBeGreaterThan(0);
    }
    await page.locator("[data-pagination-sentinel]").scrollIntoViewIfNeeded();
    await page.waitForTimeout(1100);
    await expect(page.locator("[data-pagination-spinner]")).toHaveCount(0);
    expect(posts).toEqual(
      fixture.pages.map((_, pageIndex) => ({
        foodObjectId: fixture.id,
        pageIndex,
      })),
    );
    expect(new Set(fixture.pages.flat()).size).toBe(
      fixture.pages.flat().length,
    );
    const quantity = page.locator("[data-nutrition-editor=quantity]");
    await quantity.fill(fixture.quantity);
    await quantity.press("Enter");
    await expect(page.locator("[data-result-card-calories]")).toHaveText(
      Array(fixture.pages.flat().length).fill(fixture.calories),
    );
    expect(posts).toHaveLength(fixture.pages.length);
    await search.fill(fixture.query);
    await page.locator(`#food-suggestion-option-${fixture.id}`).click();
    await expect(cards).toHaveCount(3);
    await expect(quantity).toHaveValue(fixture.id === 1 ? "1" : "100");
    await expect(page.locator("[data-selected-food-heading]")).toBeFocused();
    expect(posts.at(-1)).toEqual({ foodObjectId: fixture.id, pageIndex: 0 });
  });
}
