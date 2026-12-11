import { chooseLanguage } from "./header";
import { expect, test } from "@playwright/test";
import { isLandingDialogueRequest } from "./request-purpose";
import { openSubstitutions } from "./navigation";

test("pending pagination permits local edits and keeps one page per request", async ({
  page,
}) => {
  const pageGate = Promise.withResolvers<void>();
  const requests: unknown[] = [];
  await page.route("**/api/v1/substitutes/search", async (route) => {
    if (isLandingDialogueRequest(route.request())) return route.continue();
    requests.push(route.request().postDataJSON());
    if (requests.length === 2) await pageGate.promise;
    await route.continue();
  });
  await page.goto("/");
  await chooseLanguage(page, "en");
  await openSubstitutions(page, "margherita", 1);
  await expect(page.locator("[data-result-card]")).toHaveCount(3);
  await expect(page.locator('[data-card-reveal-state="shown"]')).toHaveCount(4);
  const quantity = page.locator("[data-nutrition-editor=quantity]");
  await expect(quantity).toHaveValue("1");
  await page.locator("[data-pagination-sentinel]").scrollIntoViewIfNeeded();
  await expect.poll(() => requests.length).toBe(2);
  await expect(page.locator("[data-pagination-spinner]")).toBeVisible();
  await expect(page.locator("[data-result-card]")).toHaveCount(3);
  await quantity.fill("2");
  await expect(quantity).toBeFocused();
  await quantity.press("Enter");
  await expect(quantity).toHaveValue("2");
  await expect(page.locator("[data-nutrition-editor=calories]")).toHaveValue(
    "1750",
  );
  await expect(page.locator("[data-result-card-calories]")).toHaveText([
    "1750 kcal",
    "1750 kcal",
    "1750 kcal",
  ]);
  await page.locator("[data-pagination-sentinel]").scrollIntoViewIfNeeded();
  await page.waitForTimeout(1100);
  expect(requests).toHaveLength(2);
  pageGate.resolve();
  await expect(page.locator("[data-result-card]")).toHaveCount(6);
  await expect(page.locator("[data-pagination-spinner]")).toHaveCount(0);
  await expect(page.locator("[data-result-card-calories]")).toHaveText(
    Array(6).fill("1750 kcal"),
  );
  expect(requests).toEqual([
    { foodObjectId: 1, pageIndex: 0 },
    { foodObjectId: 1, pageIndex: 1 },
  ]);
});
