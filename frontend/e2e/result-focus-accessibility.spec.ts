import { expect, test, type Page, type Request } from "@playwright/test";
import type {
  SubstituteSearchRequest,
  SubstituteSearchResponse,
} from "../src/client/types.gen";
import { isLandingDialogueRequest } from "./request-purpose";
import { openSubstitutions } from "./navigation";

const COPY = {
  en: {
    searchPlaceholder: "Search foods",
    selectedFood: "Selected food",
  },
  pl: {
    searchPlaceholder: "Szukaj potraw",
    selectedFood: "Wybrany produkt",
  },
} as const;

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

interface LiveRegionEntry {
  readonly kind: "insert" | "update";
  readonly text: string;
}

declare global {
  interface Window {
    __liveRegionEntries?: LiveRegionEntry[];
  }
}

const RESULT_COUNT_OR_STATUS =
  /(found|znaleziono|showing|wyświetlono|substitutions?|results?|zamiennik|wynik)/i;

async function trackLiveRegions(page: Page): Promise<void> {
  await page.addInitScript(() => {
    const LIVE_SELECTOR = '[aria-live], [role="status"], [role="alert"]';
    const entries: LiveRegionEntry[] = [];
    window.__liveRegionEntries = entries;
    const record = (kind: LiveRegionEntry["kind"], node: Element): void => {
      const text = (node.textContent ?? "").trim();
      if (text !== "") {
        entries.push({ kind, text });
      }
    };
    const observer = new MutationObserver((mutations) => {
      for (const mutation of mutations) {
        for (const added of mutation.addedNodes) {
          if (!(added instanceof Element)) {
            continue;
          }
          if (added.matches(LIVE_SELECTOR)) {
            record("insert", added);
          }
          added
            .querySelectorAll(LIVE_SELECTOR)
            .forEach((node) => record("insert", node));
        }
        if (mutation.type === "characterData") {
          const parent = mutation.target.parentElement;
          if (parent !== null && parent.matches(LIVE_SELECTOR)) {
            record("update", parent);
          }
        }
      }
    });
    observer.observe(document.documentElement, {
      childList: true,
      subtree: true,
      characterData: true,
    });
  });
}

async function liveRegionEntries(
  page: Page,
): Promise<readonly LiveRegionEntry[]> {
  return page.evaluate(() => {
    const store = window.__liveRegionEntries;
    return store === undefined ? [] : store;
  });
}

function expectNoResultLiveAnnouncements(
  entries: readonly LiveRegionEntry[],
  label: string,
): void {
  const offenders = entries.filter((entry) =>
    RESULT_COUNT_OR_STATUS.test(entry.text),
  );
  expect(
    offenders,
    `${label}: no result-count or result-status live-region insertion or update (REQ-085)`,
  ).toEqual([]);
}

async function renderedCardIDs(page: Page): Promise<number[]> {
  const cards = page.locator("[data-result-card]");
  return cards.evaluateAll((elements) =>
    elements.map((element) =>
      Number(element.getAttribute("data-food-object-id")),
    ),
  );
}

function isSubstitutionSearch(request: Request) {
  return (
    request.method() === "POST" &&
    request.url().includes("/api/v1/substitutes/search") &&
    !isLandingDialogueRequest(request)
  );
}

async function nextSearchResponse(
  page: Page,
): Promise<SubstituteSearchResponse> {
  const response = await page.waitForResponse((response) =>
    isSubstitutionSearch(response.request()),
  );
  expect(response.status()).toBe(200);
  return response.json();
}

for (const fixture of [
  {
    language: "en",
    query: "margherita",
    id: 1,
    lastPageSize: 3,
    defaultQuantity: "1",
    quantity: "2",
    calories: "1750 kcal",
  },
  {
    language: "pl",
    query: "kurczaka",
    id: 5,
    lastPageSize: 1,
    defaultQuantity: "100",
    quantity: "200",
    calories: "313 kcal",
  },
] as const) {
  test(`${fixture.language}: scrolling appends every page in order, preserves focus without announcements and resets the portion on a new search`, async ({
    page,
  }) => {
    test.setTimeout(60_000);
    const copy = COPY[fixture.language];
    await useBrowserLanguages(page, [fixture.language]);
    await trackLiveRegions(page);

    const posts: SubstituteSearchRequest[] = [];
    const initial = Promise.withResolvers<void>();
    const more = Promise.withResolvers<void>();
    await page.route("**/api/v1/substitutes/search", async (route) => {
      const request = route.request();
      if (isSubstitutionSearch(request)) {
        posts.push(request.postDataJSON());
        if (posts.length === 1) await initial.promise;
        if (posts.length === 2) await more.promise;
      }
      await route.continue();
    });

    await page.goto("/");
    const main = page.locator("main");
    const heading = page.locator("[data-selected-food-heading]");
    const editor = page.locator("[data-nutrition-editor=quantity]");
    const cards = page.locator("[data-result-card]");
    const sentinel = page.locator("[data-pagination-sentinel]");
    const loadingCard = page.locator("[data-pagination-card]");
    await openSubstitutions(page, fixture.query, fixture.id);
    await expect(main).toHaveAttribute("data-interaction-state", "loadingNew");
    await expect(page.getByPlaceholder(copy.searchPlaceholder)).toBeFocused();
    await expect(heading).toHaveText(copy.selectedFood);
    await expect(heading).not.toBeFocused();

    const first = nextSearchResponse(page);
    initial.resolve();
    let result = await first;
    const ids = result.items.map((item) => item.foodObjectId);
    await expect(main).toHaveAttribute("data-interaction-state", "results");
    await expect(cards).toHaveCount(3);
    await expect(heading).toBeFocused();
    expectNoResultLiveAnnouncements(
      await liveRegionEntries(page),
      "new search",
    );
    await expect(page.locator('[data-card-reveal-state="shown"]')).toHaveCount(
      4,
    );
    await editor.focus();
    await cards
      .first()
      .evaluate((card) => card.setAttribute("data-retained-card", "true"));

    expect(result.hasMore).toBe(true);
    let pageIndex = 0;
    while (result.hasMore) {
      pageIndex++;
      const next = nextSearchResponse(page);
      await sentinel.scrollIntoViewIfNeeded();
      const scrollBefore = await page.evaluate(() => scrollY);
      if (pageIndex === 1) {
        await expect(main).toHaveAttribute(
          "data-interaction-state",
          "loadingMore",
        );
        await expect(editor).toBeFocused();
        await expect(heading).not.toBeFocused();
        more.resolve();
      }
      result = await next;
      expect(result.pageIndex).toBe(pageIndex);
      ids.push(...result.items.map((item) => item.foodObjectId));
      await expect(cards).toHaveCount(ids.length);
      await expect(loadingCard).toHaveCount(0);
      expect(await renderedCardIDs(page)).toEqual(ids);
      await expect(cards.first()).toHaveAttribute("data-retained-card", "true");
      await expect(editor).toBeFocused();
      const scrollAfter = await page.evaluate(() => scrollY);
      expect(scrollAfter).toBeGreaterThan(0);
      if (pageIndex === 1) {
        expect(Math.abs(scrollAfter - scrollBefore)).toBeLessThan(2);
      }
    }

    expect(result.items).toHaveLength(fixture.lastPageSize);
    expect(ids).toHaveLength(result.totalEligibleCount);
    expect(new Set(ids).size).toBe(ids.length);
    await expect(heading).toHaveText(copy.selectedFood);
    expectNoResultLiveAnnouncements(await liveRegionEntries(page), "all pages");
    await sentinel.scrollIntoViewIfNeeded();
    await expect(sentinel).toBeInViewport();
    await expect(loadingCard).toHaveCount(0);
    expect(posts).toEqual(
      Array.from({ length: pageIndex + 1 }, (_, index) => ({
        foodObjectId: fixture.id,
        pageIndex: index,
      })),
    );

    await editor.fill(fixture.quantity);
    await editor.press("Enter");
    await expect(page.locator("[data-result-card-calories]")).toHaveText(
      Array(ids.length).fill(fixture.calories),
    );
    expect(posts).toHaveLength(pageIndex + 1);
    await openSubstitutions(page, fixture.query, fixture.id);
    await expect(cards).toHaveCount(3);
    await expect(editor).toHaveValue(fixture.defaultQuantity);
    await expect(heading).toBeFocused();
    expect(posts).toHaveLength(pageIndex + 2);
    expect(posts.at(-1)).toEqual({ foodObjectId: fixture.id, pageIndex: 0 });
  });
}

for (const language of ["en-US", "pl-PL"]) {
  test(`${language}: failed pagination and failed new searches do not move focus`, async ({
    page,
  }) => {
    await useBrowserLanguages(page, [language]);
    const copy = language === "en-US" ? COPY.en : COPY.pl;
    await page.goto("/");
    await openSubstitutions(page, "margherita", 1);
    await expect(page.locator('[data-card-reveal-state="shown"]')).toHaveCount(
      4,
    );
    await page.route("**/api/v1/substitutes/search", async (route) => {
      if (isLandingDialogueRequest(route.request())) await route.continue();
      else await route.abort();
    });
    const editor = page.locator("[data-nutrition-editor=quantity]");
    await editor.focus();
    await page.locator("[data-pagination-sentinel]").scrollIntoViewIfNeeded();
    const scrollBefore = await page.evaluate(() => scrollY);
    await expect(page.locator("[data-retry-message]")).toBeVisible();
    await expect(editor).toBeFocused();
    expect(
      Math.abs((await page.evaluate(() => scrollY)) - scrollBefore),
    ).toBeLessThan(2);
    await expect(page.locator("[data-result-card]")).toHaveCount(3);
    await openSubstitutions(
      page,
      language === "en-US" ? "chicken" : "kurczak",
      5,
    );
    await expect(page.locator("main")).toHaveAttribute(
      "data-interaction-state",
      "newSearchFailure",
    );
    await expect(page.getByPlaceholder(copy.searchPlaceholder)).toBeFocused();
  });
}
