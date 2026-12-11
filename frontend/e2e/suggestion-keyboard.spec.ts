import { languageSummary } from "./header";
import { expect, test, type Page } from "@playwright/test";
import { isLandingDialogueRequest } from "./request-purpose";
import { openSubstitutionsFromMeal } from "./navigation";
import { SEEDED_SUGGESTIONS } from "./seeded-suggestions";
import type { SubstituteSearchRequest } from "../src/client/types.gen";

const CHICKEN_SUGGESTIONS = SEEDED_SUGGESTIONS.en.chicken;
const OPTION_COUNT = CHICKEN_SUGGESTIONS.length;

const PRIMARY_RGB = "rgb(74, 222, 128)";
const TEXT_ON_BRIGHT_RGB = "rgb(10, 15, 10)";
const TEXT_PRIMARY_RGB = "rgb(243, 244, 246)";

const COPY = {
  en: {
    search: "Search",
    listbox: "Suggestions",
    selectedFood: "Selected food",
    languageControl: "Interface language",
  },
} as const;

const CHICKEN_SOUP_DEFAULT = { value: 1, unit: "serving" } as const;

function optionId(foodObjectId: number): string {
  return `food-suggestion-option-${foodObjectId}`;
}

async function useBrowserLanguages(
  page: Page,
  languages: string[],
): Promise<void> {
  await page.addInitScript((tags: string[]) => {
    Object.defineProperty(window.navigator, "languages", {
      configurable: true,
      get: () => tags,
    });
  }, languages);
}

interface SubstitutePost {
  body: SubstituteSearchRequest;

  status: number | null;
}

function trackSubstitutePosts(page: Page): SubstitutePost[] {
  const posts: SubstitutePost[] = [];
  page.on("request", (request) => {
    if (
      !isLandingDialogueRequest(request) &&
      request.method() === "POST" &&
      request.url().includes("/api/v1/substitutes/search")
    ) {
      posts.push({
        // SAFETY: The request payload matches the generated API contract.
        body: request.postDataJSON() as SubstituteSearchRequest,
        status: null,
      });
    }
  });
  page.on("response", (response) => {
    const request = response.request();
    if (
      !isLandingDialogueRequest(request) &&
      request.method() === "POST" &&
      request.url().includes("/api/v1/substitutes/search")
    ) {
      const post = posts.find((entry) => entry.status === null);
      if (post !== undefined) {
        post.status = response.status();
      }
    }
  });
  return posts;
}

function trackSuggestionDefaults(
  page: Page,
): Map<number, { value: number; unit: string }> {
  const defaults = new Map<number, { value: number; unit: string }>();
  page.on("response", (response) => {
    if (isLandingDialogueRequest(response.request())) {
      return;
    }
    if (response.url().includes("/api/v1/food-suggestions")) {
      void response.json().then(
        (body: {
          items: Array<{
            foodObjectId: number;
            defaultQuantity: { value: number; unit: string };
          }>;
        }) => {
          for (const item of body.items) {
            defaults.set(item.foodObjectId, item.defaultQuantity);
          }
        },
      );
    }
  });
  return defaults;
}

async function expectOpenPanel(page: Page): Promise<void> {
  const search = page.getByRole("combobox", { name: COPY.en.search });
  const panel = page.getByRole("listbox", { name: COPY.en.listbox });
  const options = panel.getByRole("option");

  await expect(panel).toBeVisible();
  await expect(options).toHaveCount(OPTION_COUNT);
  for (let index = 0; index < OPTION_COUNT; index += 1) {
    await expect(options.nth(index)).toHaveText(
      CHICKEN_SUGGESTIONS[index].name,
    );
    await expect(options.nth(index)).toHaveAttribute(
      "id",
      optionId(CHICKEN_SUGGESTIONS[index].foodObjectId),
    );
  }
  await expect(search).toHaveAttribute("aria-expanded", "true");
}

async function expectActiveOption(page: Page, index: number): Promise<void> {
  const search = page.getByRole("combobox", { name: COPY.en.search });
  const options = page
    .getByRole("listbox", { name: COPY.en.listbox })
    .getByRole("option");

  await expect(
    page.locator('[role="option"][aria-selected="true"]'),
  ).toHaveCount(1);
  await expect(options.nth(index)).toHaveAttribute("aria-selected", "true");
  await expect(options.nth(index)).toHaveCSS("background-color", PRIMARY_RGB);
  await expect(options.nth(index)).toHaveCSS("color", TEXT_ON_BRIGHT_RGB);
  const inactiveIndex = index === 0 ? 1 : 0;
  await expect(options.nth(inactiveIndex)).toHaveAttribute(
    "aria-selected",
    "false",
  );
  await expect(options.nth(inactiveIndex)).toHaveCSS("color", TEXT_PRIMARY_RGB);
  await expect(search).toHaveAttribute(
    "aria-activedescendant",
    optionId(CHICKEN_SUGGESTIONS[index].foodObjectId),
  );
}

function selectedInput(page: Page) {
  return page.locator("[data-selected-food-summary]");
}

test.describe("suggestion keyboard control", () => {
  test("arrow keys reach every suggestion and stop at both ends", async ({
    page,
  }) => {
    await useBrowserLanguages(page, ["en-US"]);
    await page.goto("/");
    const search = page.getByRole("combobox", { name: COPY.en.search });
    await search.fill("chicken");
    await expectOpenPanel(page);
    await search.press("ArrowUp");
    await expectActiveOption(page, 0);
    for (let index = 1; index < OPTION_COUNT; index++) {
      await search.press("ArrowDown");
      await expectActiveOption(page, index);
    }
    await search.press("ArrowDown");
    await expectActiveOption(page, OPTION_COUNT - 1);
    for (let index = OPTION_COUNT - 2; index >= 0; index--) {
      await search.press("ArrowUp");
      await expectActiveOption(page, index);
    }
  });

  test("keyboard selection opens the meal page without a search; the meal-page entry loads results, then draft typing keeps those results and overlays fresh suggestions without another POST", async ({
    page,
  }) => {
    await useBrowserLanguages(page, ["en-US"]);
    const posts = trackSubstitutePosts(page);
    const observedDefaults = trackSuggestionDefaults(page);

    await page.goto("/");
    const search = page.getByRole("combobox", { name: COPY.en.search });

    await search.fill("chicken");
    await expectOpenPanel(page);
    await expectActiveOption(page, 0);
    await expect(search).toBeFocused();

    await search.press("ArrowDown");
    await search.press("ArrowDown");
    await expectActiveOption(page, 2);

    await search.press("Enter");

    await expect(page).toHaveURL(/\/meals\/17$/);
    await expect(page.locator('[data-meal-page="17"]')).toBeVisible();
    await expect(page.getByRole("combobox")).toHaveCount(0);
    expect(
      posts,
      "keyboard selection starts no Substitution Search",
    ).toHaveLength(0);

    await openSubstitutionsFromMeal(page, 17);

    await expect(search).toHaveValue("Polish chicken soup");
    await expect(search).not.toHaveAttribute("aria-activedescendant");
    await expect(search).toHaveAttribute("aria-expanded", "false");
    await expect(page.locator("main")).toHaveAttribute(
      "data-interaction-state",
      "results",
    );

    expect(posts, "exactly one Substitution Search POST").toHaveLength(1);
    expect(posts[0].body).toEqual({
      foodObjectId: 17,
      pageIndex: 0,
    });

    await expect
      .poll(() => observedDefaults.get(17))
      .toEqual(CHICKEN_SOUP_DEFAULT);
    await expect.poll(() => posts[0]?.status ?? null).toBe(200);

    await expect(page.locator("[data-selected-food-heading]")).toHaveText(
      COPY.en.selectedFood.replace(/:$/, ""),
    );
    await expect(selectedInput(page).locator("h3")).toHaveText(
      "Polish chicken soup",
    );
    await expect(page.locator("[data-nutrition-editor=quantity]")).toHaveValue(
      "1",
    );
    await expect(page.locator("[data-result-card]").first()).toBeVisible();
    await expect(page.locator("[data-selected-food-heading]")).toBeFocused();
    await expect(page.locator('[data-card-reveal-state="shown"]')).toHaveCount(
      4,
    );

    const committedSearchBox = await search.boundingBox();
    const committedSelectedBox = await selectedInput(page).boundingBox();
    await search.fill("olive");
    const draftPanel = page.getByRole("listbox", {
      name: COPY.en.listbox,
    });
    await expect(draftPanel).toBeVisible();
    await expect(draftPanel.getByRole("option")).toHaveCount(OPTION_COUNT);
    await expect(page.locator("main")).toHaveAttribute(
      "data-interaction-state",
      "results",
    );
    await expect(selectedInput(page).locator("h3")).toHaveText(
      "Polish chicken soup",
    );
    await expect(page.locator("[data-result-card]").first()).toBeVisible();

    const draftSearchBox = await search.boundingBox();
    const panelBox = await draftPanel.boundingBox();
    const selectedBox = await selectedInput(page).boundingBox();
    expect(draftSearchBox?.y).toBe(committedSearchBox?.y);
    expect(selectedBox).toEqual(committedSelectedBox);
    expect(
      Math.abs(
        (panelBox?.y ?? 0) -
          ((draftSearchBox?.y ?? 0) + (draftSearchBox?.height ?? 0)),
      ),
    ).toBeLessThanOrEqual(1);
    expect((panelBox?.y ?? 0) + (panelBox?.height ?? 0)).toBeGreaterThan(
      selectedBox?.y ?? Number.POSITIVE_INFINITY,
    );
    await expect(page.locator("[data-suggestion-panel]")).toHaveCSS(
      "z-index",
      "20",
    );
    expect(
      posts,
      "no second submit action after the successful page",
    ).toHaveLength(1);
  });

  test("Escape closes the list while retaining the Search Query text and Search focus, starts zero Substitution Searches, and typing reopens all seeded options", async ({
    page,
  }) => {
    await useBrowserLanguages(page, ["en-US"]);
    const posts = trackSubstitutePosts(page);

    await page.goto("/");
    const search = page.getByRole("combobox", { name: COPY.en.search });

    await search.fill("chicken");
    await expectOpenPanel(page);
    await expectActiveOption(page, 0);

    await search.press("Escape");
    await expect(page.getByRole("listbox")).toHaveCount(0);
    await expect(search).toHaveValue("chicken");
    await expect(search).toBeFocused();
    await expect(search).not.toHaveAttribute("aria-activedescendant");
    await expect(search).toHaveAttribute("aria-expanded", "false");
    expect(posts, "Escape must not start a Substitution Search").toHaveLength(
      0,
    );

    await search.fill("pizza");
    await expect(page.getByRole("listbox")).toBeVisible();
    await expect(page.getByRole("listbox").getByRole("option")).toHaveCount(
      OPTION_COUNT,
    );
    expect(posts).toHaveLength(0);
  });

  test("Tab closes the list, moves focus natively to the next control, and starts zero Substitution Searches", async ({
    page,
  }) => {
    await useBrowserLanguages(page, ["en-US"]);
    const posts = trackSubstitutePosts(page);

    await page.goto("/");
    const search = page.getByRole("combobox", { name: COPY.en.search });

    await search.fill("chicken");
    await expectOpenPanel(page);
    await expectActiveOption(page, 0);

    await search.press("Tab");
    await expect(page.getByRole("listbox")).toHaveCount(0);
    await expect(search).not.toHaveAttribute("aria-activedescendant");
    await expect(search).toHaveAttribute("aria-expanded", "false");
    await expect(languageSummary(page)).toHaveAccessibleName(
      COPY.en.languageControl,
    );
    await expect(languageSummary(page)).toBeFocused();
    expect(posts, "Tab must not start a Substitution Search").toHaveLength(0);
  });
});
