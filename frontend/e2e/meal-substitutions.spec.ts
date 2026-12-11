import { chooseLanguage } from "./header";
import { expect, test, type Page } from "@playwright/test";
import { isLandingDialogueRequest } from "./request-purpose";
import { openSubstitutionsFromMeal } from "./navigation";

function trackSubstitutePosts(page: Page): string[] {
  const posts: string[] = [];
  page.on("request", (request) => {
    if (
      !isLandingDialogueRequest(request) &&
      request.method() === "POST" &&
      request.url().includes("/api/v1/substitutes/search")
    ) {
      posts.push(request.postData() ?? "");
    }
  });
  return posts;
}

function requestBodies(
  posts: readonly string[],
): { foodObjectId: number; pageIndex: number }[] {
  return posts.map((post) => {
    // SAFETY: The tracked request payload is the generated search body.
    return JSON.parse(post) as { foodObjectId: number; pageIndex: number };
  });
}

test.describe("meal substitution navigation", () => {
  test("click and Enter on a suggestion open the meal page and start no Substitution Search", async ({
    page,
  }) => {
    const posts = trackSubstitutePosts(page);
    await page.goto("/");
    const search = page.getByRole("combobox", { name: "Search" });
    await search.fill("chicken breast");
    await page.locator("#food-suggestion-option-5").click();
    await expect(page).toHaveURL(/\/meals\/5$/);
    await expect(page.locator('[data-meal-page="5"]')).toBeVisible();
    await expect(page.getByRole("combobox")).toHaveCount(0);
    expect(
      posts,
      "pointer selection starts no Substitution Search",
    ).toHaveLength(0);

    await page.goBack();
    await expect(page).toHaveURL("/");
    await page.getByRole("combobox", { name: "Search" }).fill("margherita");
    await expect(
      page.getByRole("listbox", { name: "Suggestions" }),
    ).toBeVisible();
    await page.getByRole("combobox", { name: "Search" }).press("Enter");
    await expect(page).toHaveURL(/\/meals\/1$/);
    await expect(page.locator('[data-meal-page="1"]')).toBeVisible();
    expect(
      posts,
      "keyboard selection starts no Substitution Search",
    ).toHaveLength(0);
  });

  test("the localized meal-page entry creates a history entry and starts one search with the catalog default instead of meal edits", async ({
    page,
  }) => {
    const posts = trackSubstitutePosts(page);
    await page.goto("/meals/1");
    await chooseLanguage(page, "pl");
    const button = page.getByRole("link", {
      name: "Znajdź zamienniki dla tego dania",
    });
    await expect(button).toBeVisible();
    await expect(page.locator('[data-card-reveal-state="shown"]')).toHaveCount(
      1,
    );
    const input = (field: string) =>
      page.locator(`[data-nutrition-editor=${field}]`);
    await expect(input("quantity")).toHaveValue("800");
    await input("protein").fill("40");
    await input("protein").press("Enter");
    await expect(input("quantity")).toHaveValue("400");
    await expect(input("calories")).toHaveValue("1000");
    const historyBefore = await page.evaluate(() => history.length);

    await button.click();
    await expect(page).toHaveURL(/\/meals\/1\/substitutions$/);
    expect(await page.evaluate(() => history.length)).toBe(historyBefore + 1);
    expect(posts, "one page-0 request").toHaveLength(1);
    expect(JSON.parse(posts[0] ?? "null")).toEqual({
      foodObjectId: 1,
      pageIndex: 0,
    });
    await expect(page.getByRole("combobox")).toHaveValue("Pizza margherita");
    await expect(page.locator("[data-nutrition-editor=quantity]")).toHaveValue(
      "1",
    );
    await expect(page.locator("[data-nutrition-editor=calories]")).toHaveValue(
      "875",
    );
    await expect(page.locator("[data-result-card]")).toHaveCount(3);

    await page.goBack();
    await expect(page).toHaveURL(/\/meals\/1$/);
    await expect(
      page.getByRole("link", { name: "Znajdź zamienniki dla tego dania" }),
    ).toBeVisible();
    expect(posts).toHaveLength(1);
  });

  test("direct visits and refreshes of a substitution URL start a working catalog-default search without earlier state", async ({
    page,
  }) => {
    const posts = trackSubstitutePosts(page);
    await page.goto("/meals/5/substitutions");
    await expect(page.locator("main")).toHaveAttribute(
      "data-interaction-state",
      "results",
    );
    await expect(page.getByRole("combobox")).toHaveValue("Chicken breast");
    await expect(page.locator("[data-nutrition-editor=quantity]")).toHaveValue(
      "100",
    );
    await expect(page.locator("[data-result-card]")).toHaveCount(3);
    expect(posts).toHaveLength(1);
    expect(JSON.parse(posts[0] ?? "null")).toEqual({
      foodObjectId: 5,
      pageIndex: 0,
    });

    await page.reload();
    await expect(page.locator("main")).toHaveAttribute(
      "data-interaction-state",
      "results",
    );
    await expect(page.locator("[data-nutrition-editor=quantity]")).toHaveValue(
      "100",
    );
    await expect(page.locator("[data-result-card]")).toHaveCount(3);
    expect(posts).toHaveLength(2);
    expect(JSON.parse(posts[1] ?? "null")).toEqual({
      foodObjectId: 5,
      pageIndex: 0,
    });
  });

  test("a fresh substitution search starts when the meal page button is activated after opening a meal from results", async ({
    page,
  }) => {
    const posts = trackSubstitutePosts(page);
    await page.goto("/");
    await page.getByRole("combobox", { name: "Search" }).fill("margherita");
    await page.locator("#food-suggestion-option-1").click();
    await expect(page).toHaveURL(/\/meals\/1$/);
    await openSubstitutionsFromMeal(page, 1);
    const lasagna = page
      .locator("[data-result-card]")
      .getByRole("link", { name: "Lasagna" });
    await expect(lasagna).toBeVisible();
    const margheritaPageZero = requestBodies(posts).filter(
      (post) => post.foodObjectId === 1 && post.pageIndex === 0,
    ).length;
    await lasagna.click();
    await expect(page).toHaveURL(/\/meals\/3$/);
    await openSubstitutionsFromMeal(page, 3);
    await expect(page.getByRole("combobox")).toHaveValue("Lasagna");
    await expect(page.locator("[data-selected-food-summary] h3")).toHaveText(
      "Lasagna",
    );
    const bodies = requestBodies(posts);
    expect(bodies).toContainEqual({ foodObjectId: 3, pageIndex: 0 });
    expect(
      bodies.some((post) => post.foodObjectId === 3 && post.pageIndex !== 0),
    ).toBe(false);
    await page.goBack();
    await expect(page).toHaveURL(/\/meals\/3$/);
    await page.goBack();
    await expect(page).toHaveURL(/\/meals\/1\/substitutions$/);
    await expect(page.locator("[data-selected-food-summary] h3")).toHaveText(
      "Pizza Margherita",
    );
    await expect(page.locator("[data-result-card]").first()).toBeVisible();
    expect(
      requestBodies(posts).filter(
        (post) => post.foodObjectId === 1 && post.pageIndex === 0,
      ).length,
    ).toBe(margheritaPageZero);
  });
});

test.describe("touch suggestion selection", () => {
  test.use({ hasTouch: true });

  test("tapping a suggestion opens the meal page and starts no Substitution Search", async ({
    page,
  }) => {
    const posts = trackSubstitutePosts(page);
    await page.goto("/");
    await page.getByRole("combobox", { name: "Search" }).fill("margherita");
    await page.locator("#food-suggestion-option-1").tap();
    await expect(page).toHaveURL(/\/meals\/1$/);
    await expect(page.locator('[data-meal-page="1"]')).toBeVisible();
    expect(posts).toHaveLength(0);
  });
});
