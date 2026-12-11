import { expect, test, type Locator, type Page } from "@playwright/test";
import { SEEDED_SUGGESTIONS } from "./seeded-suggestions";

const SUGGESTIONS = SEEDED_SUGGESTIONS.en.chicken;
const MAX_PANEL_HEIGHT = 8 * 36 + 1;
const VIEWPORT_GAP = 16;

async function openSuggestions(page: Page) {
  await page.goto("/");
  const search = page.getByRole("combobox", { name: "Search" });
  await search.fill("chicken");
  const panel = page.getByRole("listbox", { name: "Suggestions" });
  await expect(panel).toBeVisible();
  await expect(panel.getByRole("option")).toHaveCount(SUGGESTIONS.length);
  return {
    search,
    panel,
    scroll: page.locator("[data-suggestion-scroll]"),
    options: panel.getByRole("option"),
  };
}

async function expectPanelFitsVisibleSpace(page: Page): Promise<void> {
  const dimensions = await page.evaluate(() => {
    const panel = document.querySelector("[data-suggestion-panel]");
    const search = document.querySelector("#food-search");
    const viewport = window.visualViewport;
    if (!panel || !search || !viewport) {
      throw new Error("Search, panel, and visual viewport must exist");
    }
    const available = Math.max(
      0,
      Math.floor(
        viewport.offsetTop +
          viewport.height -
          search.getBoundingClientRect().bottom -
          16,
      ),
    );
    return {
      actual: panel.getBoundingClientRect().height,
      expected: Math.min(289, available),
      bottomGap:
        viewport.offsetTop +
        viewport.height -
        panel.getBoundingClientRect().bottom,
    };
  });
  expect(dimensions.actual).toBe(dimensions.expected);
  if (dimensions.actual > 0) {
    expect(dimensions.bottomGap).toBe(VIEWPORT_GAP);
  }
}

async function swipeVertical(
  page: Page,
  startY: number,
  endY: number,
): Promise<void> {
  const scroll = page.locator("[data-suggestion-scroll]");
  const box = await scroll.boundingBox();
  if (!box) {
    throw new Error("The suggestion scroll area must have a bounding box");
  }
  const x = box.x + box.width / 2;
  const start = box.y + startY;
  const end = box.y + endY;
  const session = await page.context().newCDPSession(page);
  await session.send("Input.dispatchTouchEvent", {
    type: "touchStart",
    touchPoints: [{ x, y: start }],
  });
  for (let step = 1; step <= 8; step++) {
    await session.send("Input.dispatchTouchEvent", {
      type: "touchMove",
      touchPoints: [{ x, y: start + ((end - start) * step) / 8 }],
    });
    await page.waitForTimeout(25);
  }
  await session.send("Input.dispatchTouchEvent", {
    type: "touchEnd",
    touchPoints: [],
  });
  await session.detach();
}

async function optionIsFullyVisible(option: Locator): Promise<boolean> {
  return option.evaluate((element) => {
    const scroll = element.closest("[data-suggestion-scroll]");
    if (!scroll) {
      return false;
    }
    const optionRect = element.getBoundingClientRect();
    const scrollRect = scroll.getBoundingClientRect();
    return (
      optionRect.top >= scrollRect.top && optionRect.bottom <= scrollRect.bottom
    );
  });
}

async function swipeUntilVisible(
  page: Page,
  option: Locator,
  towardsEnd: boolean,
): Promise<void> {
  for (let attempt = 0; attempt < 12; attempt++) {
    if (await optionIsFullyVisible(option)) {
      break;
    }
    const scroll = page.locator("[data-suggestion-scroll]");
    const box = await scroll.boundingBox();
    if (!box) {
      throw new Error("The suggestion scroll area must have a bounding box");
    }
    await swipeVertical(
      page,
      towardsEnd ? box.height - 24 : 24,
      towardsEnd ? 24 : box.height - 24,
    );
  }
  await expect.poll(() => optionIsFullyVisible(option)).toBe(true);
}

test.describe("desktop suggestion scrolling", () => {
  test("wheel scrolling reaches hidden results, returns to the top, and contains overscroll", async ({
    page,
  }) => {
    await page.setViewportSize({ width: 1280, height: 900 });
    const { scroll, options } = await openSuggestions(page);
    const bottomShadow = page.locator("[data-suggestion-bottom-shadow]");
    const topShadow = page.locator("[data-suggestion-top-shadow]");

    await expect(page.locator("[data-suggestion-panel]")).toHaveCSS(
      "height",
      `${MAX_PANEL_HEIGHT}px`,
    );
    await expect(scroll).toHaveCSS("scrollbar-width", "none");
    await expect(topShadow).toHaveCount(0);
    await expect(bottomShadow).toHaveCount(1);
    expect(
      await scroll.evaluate(
        (element) => element.scrollHeight > element.clientHeight,
      ),
    ).toBe(true);

    await scroll.hover();
    await page.mouse.wheel(0, 180);
    await expect(topShadow).toHaveCount(1);
    await expect(bottomShadow).toHaveCount(1);

    await page.mouse.wheel(0, 2_000);
    await expect(bottomShadow).toHaveCount(0);
    await expect(options.last()).toBeInViewport({ ratio: 1 });
    const pageScrollAtBottom = await page.evaluate(() => window.scrollY);
    await page.mouse.wheel(0, 2_000);
    expect(await page.evaluate(() => window.scrollY)).toBe(pageScrollAtBottom);

    await page.mouse.wheel(0, -4_000);
    await expect(topShadow).toHaveCount(0);
    await expect(options.first()).toBeInViewport({ ratio: 1 });
    await expect(bottomShadow).toHaveCount(1);

    await page.mouse.wheel(0, 4_000);
    const last = SUGGESTIONS.at(-1);
    if (last === undefined) throw new Error("Expected a last suggestion");
    await options.last().click();
    await expect(page).toHaveURL(new RegExp(`/meals/${last.foodObjectId}$`));
    await expect(
      page.locator(`[data-meal-page="${last.foodObjectId}"]`),
    ).toBeVisible();
  });

  test("a new query and a reopened panel reset scroll to the top", async ({
    page,
  }) => {
    const { search, scroll } = await openSuggestions(page);
    await scroll.evaluate((element) => {
      element.scrollTop = element.scrollHeight;
    });
    await expect
      .poll(() => scroll.evaluate((element) => element.scrollTop))
      .toBeGreaterThan(0);

    await search.fill("pizza");
    await expect
      .poll(() => scroll.evaluate((element) => element.scrollTop))
      .toBe(0);
    await scroll.evaluate((element) => {
      element.scrollTop = element.scrollHeight;
    });
    await search.blur();
    await expect(page.getByRole("listbox")).toHaveCount(0);
    await search.focus();
    const reopened = page.locator("[data-suggestion-scroll]");
    await expect(reopened).toBeVisible();
    expect(await reopened.evaluate((element) => element.scrollTop)).toBe(0);
  });
});

test.describe("mobile suggestion scrolling", () => {
  test.use({ hasTouch: true });

  test("touch scrolling survives keyboard resize and rotation", async ({
    page,
  }) => {
    await page.setViewportSize({ width: 360, height: 740 });
    await page.goto("/");
    await page.setViewportSize({ width: 360, height: 380 });
    const { search, panel, scroll, options } = await openSuggestions(page);
    await expectPanelFitsVisibleSpace(page);
    await expect(search).toBeInViewport({ ratio: 1 });
    await expect(panel).toBeInViewport({ ratio: 1 });

    await swipeUntilVisible(page, options.last(), true);
    await expect(options.last()).toBeInViewport({ ratio: 1 });
    await expect(page.locator("[data-suggestion-top-shadow]")).toHaveCount(1);

    await swipeUntilVisible(page, options.first(), false);
    await expect
      .poll(() => scroll.evaluate((element) => element.scrollTop))
      .toBe(0);
    await expect(options.first()).toBeInViewport({ ratio: 1 });

    await page.setViewportSize({ width: 740, height: 360 });
    await expect(search).toBeInViewport({ ratio: 1 });
    await expectPanelFitsVisibleSpace(page);
    await swipeUntilVisible(page, options.last(), true);
    await expect(options.last()).toBeInViewport({ ratio: 1 });

    const last = SUGGESTIONS.at(-1);
    if (last === undefined) throw new Error("Expected a last suggestion");
    await options.last().tap();
    await expect(page).toHaveURL(new RegExp(`/meals/${last.foodObjectId}$`));
    await expect(
      page.locator(`[data-meal-page="${last.foodObjectId}"]`),
    ).toBeVisible();
  });

  test("a viewport without space hides the panel without moving Search", async ({
    page,
  }) => {
    await page.setViewportSize({ width: 740, height: 360 });
    const { search, panel } = await openSuggestions(page);
    await page.setViewportSize({ width: 740, height: 120 });
    await expect(search).toBeInViewport({ ratio: 1 });
    await expect(panel).toBeHidden();
    expect(await page.evaluate(() => window.scrollY)).toBe(0);
  });
});
