import { chooseLanguage, wordmark } from "./header";
import { expect, test, type Page } from "@playwright/test";
import { isLandingDialogueRequest } from "./request-purpose";
import type {
  ProfileSubstituteSearchRequest,
  ProfileSubstituteSearchResponse,
} from "../src/client/types.gen";

interface ProfilePost {
  body: ProfileSubstituteSearchRequest;
  responseBody?: ProfileSubstituteSearchResponse;
}

const PROFILE_PATH = "/api/v1/substitutes/search-by-profile";

function trackProfilePosts(page: Page): ProfilePost[] {
  const posts: ProfilePost[] = [];
  page.on("request", (request) => {
    if (
      !isLandingDialogueRequest(request) &&
      request.method() === "POST" &&
      request.url().includes(PROFILE_PATH)
    ) {
      posts.push({
        // SAFETY: The request payload matches the generated API contract.
        body: request.postDataJSON() as ProfileSubstituteSearchRequest,
      });
    }
  });
  page.on("response", (response) => {
    const request = response.request();
    if (
      !isLandingDialogueRequest(request) &&
      request.method() === "POST" &&
      request.url().includes(PROFILE_PATH)
    ) {
      void response
        .json()
        .then((body) => {
          // SAFETY: A successful endpoint response matches the generated shape.
          posts.at(-1)!.responseBody = body as ProfileSubstituteSearchResponse;
        })
        .catch(() => undefined);
    }
  });
  return posts;
}

function field(page: Page, name: "protein" | "carbohydrate" | "fat") {
  return page.locator(`[data-macro-field=${name}]`);
}

async function fillProfile(
  page: Page,
  values: { protein: string; carbohydrate: string; fat: string },
): Promise<void> {
  await field(page, "protein").fill(values.protein);
  await field(page, "carbohydrate").fill(values.carbohydrate);
  await field(page, "fat").fill(values.fat);
}

async function openMacroSearch(page: Page): Promise<void> {
  await page.goto("/");
  await wordmark(page).click();
  await page.getByRole("link", { name: "Macro search", exact: true }).click();
  await expect(page).toHaveURL("/macro-search");
  await expect(
    page.getByRole("heading", {
      name: "Define macronutrient values for your meal per 100 g.",
    }),
  ).toBeVisible();
}

const PROFILE_QUERY = "protein=10&carbohydrates=30&fat=10";

async function openMacroResults(
  page: Page,
  query = PROFILE_QUERY,
): Promise<void> {
  await page.goto(`/macro-search/substitutions?${query}`);
  await expect(page.locator("main")).toHaveAttribute(
    "data-interaction-state",
    "results",
  );
  await expect(page.locator("[data-result-card]")).toHaveCount(3);
  await expect(
    page.locator("[data-card-reveal]", {
      has: page.locator("[data-selected-food-summary]"),
    }),
  ).toHaveAttribute("data-card-reveal-state", "shown");
}

test.describe("macro search form", () => {
  test("three numeric columns stay side by side at desktop and mobile widths", async ({
    page,
  }) => {
    await page.setViewportSize({ width: 1280, height: 720 });
    await openMacroSearch(page);
    await expect(field(page, "protein")).toHaveValue("");
    await expect(field(page, "carbohydrate")).toHaveValue("");
    await expect(field(page, "fat")).toHaveValue("");
    await expect(page.locator("[data-macro-field-error]")).toHaveCount(0);
    await expect(page.locator("[data-macro-group-error]")).toHaveCount(0);
    await expect(page.locator("[data-macro-submit]")).toBeDisabled();

    const expectedFields = ["protein", "carbohydrate", "fat"] as const;
    for (const width of [1280, 320]) {
      await page.setViewportSize({ width, height: 720 });
      const columns = await Promise.all(
        expectedFields.map(async (name) => {
          const box = await page
            .locator(`[data-macro-column=${name}]`)
            .boundingBox();
          if (box === null) throw new Error(`${name} has no bounding box`);
          return box;
        }),
      );
      expect(Math.abs(columns[0].y - columns[1].y)).toBeLessThanOrEqual(1);
      expect(Math.abs(columns[1].y - columns[2].y)).toBeLessThanOrEqual(1);
      expect(columns[1].x).toBeGreaterThan(columns[0].x);
      expect(columns[2].x).toBeGreaterThan(columns[1].x);
      const inputs = await Promise.all(
        expectedFields.map(async (name) => {
          const box = await field(page, name).boundingBox();
          if (box === null)
            throw new Error(`${name} input has no bounding box`);
          return box;
        }),
      );
      expect(inputs[1].x).toBeGreaterThan(inputs[0].x);
      expect(inputs[2].x).toBeGreaterThan(inputs[1].x);
      expect(inputs[0].width).toBeGreaterThan(40);
      expect(inputs[1].width).toBeGreaterThan(40);
      expect(inputs[2].width).toBeGreaterThan(40);
    }
  });

  test("validation waits for interaction and enforces the agreed grammar and bounds", async ({
    page,
  }) => {
    await openMacroSearch(page);
    const submit = page.locator("[data-macro-submit]");
    const proteinError = page.locator("[data-macro-field-error=protein]");
    const groupError = page.locator("[data-macro-group-error]");

    await field(page, "protein").fill("abc");
    await expect(proteinError).toHaveCount(0);
    await expect(submit).toBeDisabled();
    await field(page, "protein").press("Tab");
    await expect(proteinError).toBeVisible();
    const inputBox = (await field(page, "protein").boundingBox())!;
    const errorBox = (await proteinError.boundingBox())!;
    expect(errorBox.y).toBeGreaterThan(inputBox.y + inputBox.height - 1);

    for (const invalid of ["-1", "+1", "1e2", "1.25", "1.", "abc"]) {
      await field(page, "protein").fill(invalid);
      await expect(proteinError).toBeVisible();
      await expect(submit).toBeDisabled();
    }

    await field(page, "protein").fill(".5");
    await expect(proteinError).toHaveCount(0);

    await field(page, "protein").fill("1,5");
    await expect(proteinError).toHaveCount(0);
    await field(page, "carbohydrate").fill("30");
    await field(page, "fat").fill("0");
    await field(page, "fat").press("Tab");
    await expect(groupError).toHaveCount(0);
    await expect(submit).toBeEnabled();

    await field(page, "fat").fill("");
    await field(page, "fat").press("Tab");
    await expect(page.locator("[data-macro-field-error=fat]")).toBeVisible();
    await expect(submit).toBeDisabled();

    await field(page, "fat").fill("50");
    await field(page, "protein").fill("50");
    await field(page, "carbohydrate").fill("50");
    await expect(groupError).toContainText("at most 100 g");
    await expect(submit).toBeDisabled();

    await fillProfile(page, { protein: "0", carbohydrate: "0", fat: "0" });
    await field(page, "fat").press("Tab");
    await expect(groupError).toContainText("greater than 0 g");
    await expect(submit).toBeDisabled();

    await fillProfile(page, { protein: "10", carbohydrate: "30", fat: "10" });
    await expect(groupError).toHaveCount(0);
    await expect(page.locator("[data-macro-field-error]")).toHaveCount(0);
    await expect(submit).toBeEnabled();
  });

  test("a valid submission writes canonical history entries and opens page 0", async ({
    page,
  }) => {
    const posts = trackProfilePosts(page);
    await openMacroSearch(page);
    await fillProfile(page, { protein: "10,0", carbohydrate: "30", fat: "10" });
    await field(page, "fat").press("Tab");
    const historyBefore = await page.evaluate(() => history.length);

    await page.locator("[data-macro-submit]").click();
    await expect(page).toHaveURL(
      `/macro-search/substitutions?protein=10&carbohydrates=30&fat=10`,
    );
    await expect(page.locator("main")).toHaveAttribute(
      "data-interaction-state",
      "results",
    );
    expect(await page.evaluate(() => history.length)).toBe(historyBefore + 1);
    expect(posts).toHaveLength(1);
    expect(posts[0].body).toEqual({
      macroProfile: { protein: 10, carbohydrate: 30, fat: 10 },
      pageIndex: 0,
    });

    await page.goBack();
    await expect(page).toHaveURL(
      `/macro-search?protein=10&carbohydrates=30&fat=10`,
    );
    await expect(page.locator("[data-macro-form]")).toBeVisible();
    await expect(field(page, "protein")).toHaveValue("10");
    await expect(field(page, "carbohydrate")).toHaveValue("30");
    await expect(field(page, "fat")).toHaveValue("10");
    await expect(page.locator("[data-macro-submit]")).toBeEnabled();
    await expect(page.locator("[data-macro-field-error]")).toHaveCount(0);
    expect(posts).toHaveLength(1);
  });
});

test.describe("macro substitution results", () => {
  test("the custom meal card uses the placeholder, grams, derived calories, and no search form", async ({
    page,
  }) => {
    const posts = trackProfilePosts(page);
    await openMacroResults(page);
    const selected = page.locator("[data-selected-food-summary]");
    await expect(page.getByRole("combobox")).toHaveCount(0);
    await expect(page.locator("[data-search-region]")).toHaveCount(0);
    await expect(page.locator("[data-macro-form]")).toHaveCount(0);
    await expect(
      page.getByRole("heading", { name: "Selected food", exact: true }),
    ).toBeVisible();
    await expect(
      page.getByRole("heading", { name: "Substitutes", exact: true }),
    ).toBeVisible();
    await expect(selected.getByRole("heading", { level: 3 })).toHaveText(
      "Your Meal",
    );
    await expect(selected.getByRole("link")).toHaveCount(0);
    await expect(page.locator("[data-unit-toggle]")).toHaveCount(0);
    await expect(page.locator("[data-nutrition-editor=quantity]")).toHaveValue(
      "100",
    );
    await expect(page.locator("[data-nutrition-editor=calories]")).toHaveValue(
      "250",
    );
    await expect(page.locator("[data-nutrition-editor=protein]")).toHaveValue(
      "10",
    );
    await expect(
      page.locator("[data-nutrition-editor=carbohydrate]"),
    ).toHaveValue("30");
    await expect(page.locator("[data-nutrition-editor=fat]")).toHaveValue("10");
    const placeholder = await page
      .locator("main")
      .getAttribute("data-placeholder-url");
    await expect(selected.locator("[data-result-card-image]")).toHaveAttribute(
      "src",
      placeholder!,
    );
    const names = await page.locator("[data-result-card] h3").allTextContents();
    expect(names).toEqual(["Gyoza", "Pizza Margherita", "Pizza Capricciosa"]);
    const similarity = await page
      .locator("[data-result-card-similarity]")
      .allTextContents();
    expect(similarity).toEqual(["100%", "100%", "96%"]);
    await expect
      .poll(() => posts[0]?.responseBody?.totalEligibleCount)
      .toBe(38);
  });

  test("local portion edits change only the projection", async ({ page }) => {
    const posts = trackProfilePosts(page);
    await openMacroResults(page);
    const cards = page.locator("[data-result-card]");
    const order = await cards.evaluateAll((elements) =>
      elements.map((element) => element.getAttribute("data-food-object-id")),
    );
    const similarity = await page
      .locator("[data-result-card-similarity]")
      .allTextContents();

    const quantity = page.locator("[data-nutrition-editor=quantity]");
    await quantity.fill("200");
    await quantity.press("Enter");
    await expect(quantity).toHaveValue("200");
    await expect(page.locator("[data-nutrition-editor=calories]")).toHaveValue(
      "500",
    );
    await expect(
      page.locator("[data-result-card-matched-quantity]").first(),
    ).toHaveText("250 g");

    const calories = page.locator("[data-nutrition-editor=calories]");
    await calories.fill("400");
    await calories.press("Enter");
    await expect(quantity).toHaveValue("160");
    await expect(page.locator("[data-nutrition-editor=calories]")).toHaveValue(
      "400",
    );

    const protein = page.locator("[data-nutrition-editor=protein]");
    await protein.fill("20");
    await protein.press("Enter");
    await expect(quantity).toHaveValue("200");

    expect(
      await cards.evaluateAll((elements) =>
        elements.map((element) => element.getAttribute("data-food-object-id")),
      ),
    ).toEqual(order);
    expect(
      await page.locator("[data-result-card-similarity]").allTextContents(),
    ).toEqual(similarity);
    expect(posts).toHaveLength(1);
  });

  test("pagination, retry, and restored history match meal substitutions", async ({
    page,
  }) => {
    const posts = trackProfilePosts(page);
    await openMacroSearch(page);
    await fillProfile(page, { protein: "10", carbohydrate: "30", fat: "10" });
    await field(page, "fat").press("Tab");
    await page.locator("[data-macro-submit]").click();
    await expect(page).toHaveURL(
      `/macro-search/substitutions?${PROFILE_QUERY}`,
    );
    await expect(page.locator("[data-result-card]")).toHaveCount(3);
    await expect(
      page.locator("[data-card-reveal]", {
        has: page.locator("[data-selected-food-summary]"),
      }),
    ).toHaveAttribute("data-card-reveal-state", "shown");
    const sentinel = page.locator("[data-pagination-sentinel]");
    await sentinel.scrollIntoViewIfNeeded();
    await expect(page.locator("[data-result-card]")).toHaveCount(6);
    expect(posts.map((post) => post.body.pageIndex)).toEqual([0, 1]);
    await expect(
      page.locator("[data-result-card]").nth(3).getByRole("heading"),
    ).toHaveText("Paella");

    const lasagna = page
      .locator("[data-result-card]")
      .getByRole("link", { name: "Lasagna" });
    await lasagna.scrollIntoViewIfNeeded();
    const scrollY = await page.evaluate(() => window.scrollY);
    expect(scrollY).toBeGreaterThan(0);
    await lasagna.click();
    await expect(page).toHaveURL("/meals/3");
    await page.goBack();
    await expect(page).toHaveURL(
      `/macro-search/substitutions?${PROFILE_QUERY}`,
    );
    await expect(page.locator("[data-result-card]")).toHaveCount(6);
    await expect(
      page.locator("[data-result-card]").nth(4).getByRole("heading"),
    ).toHaveText("Lasagna");
    expect(posts).toHaveLength(2);
    await expect
      .poll(() => page.evaluate(() => window.scrollY))
      .toBeGreaterThanOrEqual(scrollY - 2);

    await page.goBack();
    await expect(page).toHaveURL(`/macro-search?${PROFILE_QUERY}`);
    await expect(page.locator("[data-macro-form]")).toBeVisible();
  });

  test("a failed first request and a failed next page expose localized retry", async ({
    page,
  }) => {
    let failFirst = true;
    let profileRequests = 0;
    await page.route(`**${PROFILE_PATH}`, async (route) => {
      // SAFETY: The tracked request payload is the generated search body.
      const body = route
        .request()
        .postDataJSON() as ProfileSubstituteSearchRequest;
      if (failFirst && body.pageIndex === 0) {
        profileRequests += 1;
        await route.fulfill({
          status: 503,
          contentType: "application/json",
          body: JSON.stringify({ code: "CATALOG_UNAVAILABLE" }),
        });
        return;
      }
      await route.continue();
    });

    await page.goto(`/macro-search/substitutions?${PROFILE_QUERY}`);
    await expect(page.locator("[data-retry-message]")).toHaveText(
      "Could not load substitutions. Try again.",
    );
    await expect(page.locator("[data-result-card]")).toHaveCount(0);
    await expect(
      page.getByRole("heading", { name: "Your Meal", level: 3 }),
    ).toBeVisible();
    failFirst = false;
    await page.getByRole("button", { name: "Try again", exact: true }).click();
    await expect(page.locator("[data-result-card]")).toHaveCount(3);
    expect(profileRequests).toBe(1);

    let failNext = true;
    await page.route(`**${PROFILE_PATH}`, async (route) => {
      // SAFETY: The tracked request payload is the generated search body.
      const body = route
        .request()
        .postDataJSON() as ProfileSubstituteSearchRequest;
      if (failNext && body.pageIndex === 1) {
        await route.fulfill({
          status: 503,
          contentType: "application/json",
          body: JSON.stringify({ code: "CATALOG_UNAVAILABLE" }),
        });
        return;
      }
      await route.continue();
    });
    await page.locator("[data-pagination-sentinel]").scrollIntoViewIfNeeded();
    await expect(page.locator("[data-retry-message]")).toHaveText(
      "Could not load substitutions. Try again.",
    );
    await expect(page.locator("[data-result-card]")).toHaveCount(3);
    failNext = false;
    await page.getByRole("button", { name: "Try again", exact: true }).click();
    await expect(page.locator("[data-result-card]")).toHaveCount(6);
  });
});

test.describe("macro search URL entry and language", () => {
  test("direct entry, refresh, and invalid URLs behave without earlier state", async ({
    page,
  }) => {
    const posts = trackProfilePosts(page);
    await openMacroResults(page, "protein=31&carbohydrates=0&fat=3.6");
    await expect(page.locator("[data-result-card]").first()).toContainText(
      "Chicken breast",
    );
    expect(posts[0].body).toEqual({
      macroProfile: { protein: 31, carbohydrate: 0, fat: 3.6 },
      pageIndex: 0,
    });
    await page.reload();
    await expect(page.locator("[data-result-card]")).toHaveCount(3);
    expect(posts).toHaveLength(2);
    expect(posts[1].body).toEqual(posts[0].body);

    await page.goto(
      "/macro-search/substitutions?protein=-1&carbohydrates=30&fat=10",
    );
    await expect(page.locator("[data-macro-form]")).toBeVisible();
    await expect(field(page, "protein")).toHaveValue("-1");
    await expect(
      page.locator("[data-macro-field-error=protein]"),
    ).toBeVisible();
    await expect(page.locator("[data-macro-submit]")).toBeDisabled();
    expect(posts).toHaveLength(2);

    await page.goto(
      "/macro-search/substitutions?protein=abc&carbohydrates=30&fat=10",
    );
    await expect(page.locator("[data-macro-form]")).toBeVisible();
    await expect(
      page.locator("[data-macro-field-error=protein]"),
    ).toBeVisible();
    await expect(page.locator("[data-macro-submit]")).toBeDisabled();
    expect(posts).toHaveLength(2);
  });

  test("the menu, form, results, and custom meal card are localized in Polish", async ({
    page,
  }) => {
    const posts = trackProfilePosts(page);
    await page.goto("/macro-search");
    await chooseLanguage(page, "pl");
    await expect(
      page.getByRole("heading", {
        name: "Określ wartości makroskładników swojego dania na 100 g.",
      }),
    ).toBeVisible();
    await expect(page.locator("[data-macro-submit]")).toHaveText("Szukaj");
    await field(page, "protein").fill("abc");
    await field(page, "protein").press("Tab");
    await expect(page.locator("[data-macro-field-error=protein]")).toHaveText(
      "Wpisz liczbę bez znaku, z kropką lub przecinkiem i co najwyżej jednym miejscem po przecinku.",
    );
    await fillProfile(page, { protein: "0", carbohydrate: "0", fat: "0" });
    await field(page, "fat").press("Tab");
    await expect(page.locator("[data-macro-group-error]")).toHaveText(
      "Co najmniej jedna wartość musi być większa od 0 g.",
    );
    await fillProfile(page, { protein: "50", carbohydrate: "50", fat: "50" });
    await field(page, "fat").press("Tab");
    await expect(page.locator("[data-macro-group-error]")).toHaveText(
      "Suma wartości nie może przekraczać 100 g.",
    );
    await fillProfile(page, { protein: "10", carbohydrate: "30", fat: "10" });
    await field(page, "fat").press("Tab");
    await page.locator("[data-macro-submit]").click();
    await expect(page).toHaveURL(
      `/macro-search/substitutions?${PROFILE_QUERY}`,
    );
    await expect(
      page.getByRole("heading", { name: "Wybrany produkt", exact: true }),
    ).toBeVisible();
    await expect(
      page.getByRole("heading", { name: "Zamienniki", exact: true }),
    ).toBeVisible();
    await expect(page.locator("[data-selected-food-summary] h3")).toHaveText(
      "Twoja potrawa",
    );
    await expect(
      page.locator("[data-result-card]").first().getByRole("heading"),
    ).toHaveText("Pierożki gyoza");
    expect(posts[0].body).toEqual({
      macroProfile: { protein: 10, carbohydrate: 30, fat: 10 },
      pageIndex: 0,
    });

    await wordmark(page).click();
    await expect(
      page.getByRole("link", { name: "Szukaj potraw", exact: true }),
    ).toHaveAttribute("href", "/");
    await expect(
      page.getByRole("link", { name: "Szukaj makro", exact: true }),
    ).toHaveAttribute("href", "/macro-search");
  });
});

test.describe("macro search form layout at mobile width", () => {
  test.use({ viewport: { width: 320, height: 720 } });

  test("the form remains three columns and validation stays under the affected column", async ({
    page,
  }) => {
    await openMacroSearch(page);
    await field(page, "protein").fill("1,5");
    await field(page, "protein").press("Tab");
    await expect(page.locator("[data-macro-field-error]")).toHaveCount(0);
    await field(page, "fat").fill("-1");
    await field(page, "fat").press("Tab");
    const error = page.locator("[data-macro-field-error=fat]");
    await expect(error).toBeVisible();
    const inputBox = (await field(page, "fat").boundingBox())!;
    const errorBox = (await error.boundingBox())!;
    expect(errorBox.x).toBeGreaterThanOrEqual(inputBox.x - 4);
    expect(errorBox.width).toBeLessThanOrEqual(320);
  });
});
