import { chooseLanguage } from "./header";
import { isLandingDialogueRequest } from "./request-purpose";
import { expect, test, type Locator, type Page } from "@playwright/test";
import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const DUMMY_CATALOG = resolve(
  dirname(fileURLToPath(import.meta.url)),
  "../../backend/catalog/dummy.json",
);

interface DummyCatalog {
  foodObjects: { id: number }[];
}

// SAFETY: The backend validates the application-owned dummy catalog before use.
const CATALOG_IDS = (
  JSON.parse(readFileSync(DUMMY_CATALOG, "utf8")) as DummyCatalog
).foodObjects.map((food) => food.id);

const PRIMARY_RGB = "rgb(74, 222, 128)";

const LUCKY_NAME = /^(I'm feeling lucky|Szczęśliwy traf)$/;

interface ActionAppearance {
  height: number;
  borderRadius: string;
  borderWidth: string;
  borderColor: string;
  paddingLeft: string;
  paddingRight: string;
  fontFamily: string;
  fontSize: string;
  fontWeight: string;
  lineHeight: string;
  color: string;
  backgroundColor: string;
  transitionDuration: string;
}

function trackUserApiRequests(page: Page): string[] {
  const requests: string[] = [];
  page.on("request", (request) => {
    if (
      !isLandingDialogueRequest(request) &&
      new URL(request.url()).pathname.startsWith("/api/")
    ) {
      requests.push(request.url());
    }
  });
  return requests;
}

async function setRandom(page: Page, value: number): Promise<void> {
  await page.evaluate((random) => {
    Math.random = () => random;
  }, value);
}

async function actionAppearance(locator: Locator): Promise<ActionAppearance> {
  await locator.hover();
  await expect
    .poll(() =>
      locator.evaluate((element) => getComputedStyle(element).backgroundColor),
    )
    .toBe(PRIMARY_RGB);
  return locator.evaluate((element) => {
    const style = getComputedStyle(element);
    return {
      height: element.getBoundingClientRect().height,
      borderRadius: style.borderRadius,
      borderWidth: style.borderTopWidth,
      borderColor: style.borderTopColor,
      paddingLeft: style.paddingLeft,
      paddingRight: style.paddingRight,
      fontFamily: style.fontFamily,
      fontSize: style.fontSize,
      fontWeight: style.fontWeight,
      lineHeight: style.lineHeight,
      color: style.color,
      backgroundColor: style.backgroundColor,
      transitionDuration: style.transitionDuration,
    };
  });
}

test("English landing shows the lucky action below Search and opens a valid meal page without an API request", async ({
  page,
}) => {
  const requests = trackUserApiRequests(page);
  await page.goto("/meals/1");
  const reference = page.getByRole("link", {
    name: "Find substitutes for this meal",
  });
  await expect(reference).toBeVisible();
  const referenceAppearance = await actionAppearance(reference);

  await page.goto("/");
  const search = page.getByRole("combobox", { name: "Search" });
  const lucky = page.getByRole("button", { name: "I'm feeling lucky" });
  await expect(lucky).toBeVisible();

  const searchBox = await search.boundingBox();
  const luckyBox = await lucky.boundingBox();
  if (searchBox === null || luckyBox === null) {
    throw new Error("Search and the lucky action must have bounding boxes");
  }
  expect(luckyBox.y).toBeGreaterThanOrEqual(searchBox.y + searchBox.height);
  expect(await actionAppearance(lucky)).toEqual(referenceAppearance);

  await search.press("Tab");
  await expect(lucky).toBeFocused();
  await expect(lucky).toHaveCSS("outline-width", "2px");
  await expect(lucky).toHaveCSS("outline-style", "solid");
  await expect(lucky).toHaveCSS("outline-offset", "2px");
  await expect(lucky).toHaveCSS("outline-color", PRIMARY_RGB);

  const historyBefore = await page.evaluate(() => history.length);
  await lucky.press("Enter");
  await expect(page).toHaveURL(/\/meals\/\d+$/);
  const selected = Number(new URL(page.url()).pathname.split("/").at(-1));
  expect(CATALOG_IDS).toContain(selected);
  await expect(page.locator(`[data-meal-page="${selected}"]`)).toBeVisible();
  expect(await page.evaluate(() => history.length)).toBe(historyBefore + 1);
  expect(requests, "activation starts no API request").toEqual([]);
});

test("Polish label and touch activation open a valid meal page", async ({
  browser,
}) => {
  const context = await browser.newContext({
    hasTouch: true,
    viewport: { width: 375, height: 667 },
  });
  const page = await context.newPage();
  const requests = trackUserApiRequests(page);
  await page.goto("/");
  await chooseLanguage(page, "pl");
  const lucky = page.getByRole("button", { name: "Szczęśliwy traf" });
  await expect(lucky).toBeVisible();
  const historyBefore = await page.evaluate(() => history.length);

  await lucky.tap();
  await expect(page).toHaveURL(/\/meals\/\d+$/);
  const selected = Number(new URL(page.url()).pathname.split("/").at(-1));
  expect(CATALOG_IDS).toContain(selected);
  await expect(page.locator(`[data-meal-page="${selected}"]`)).toBeVisible();
  expect(await page.evaluate(() => history.length)).toBe(historyBefore + 1);
  expect(requests, "activation starts no API request").toEqual([]);
  await context.close();
});

test("the lucky action is landing-only, ignores Search text, and may repeat an ID", async ({
  page,
}) => {
  const requests = trackUserApiRequests(page);
  await page.goto("/meals/1");
  await expect(page.locator('[data-meal-page="1"]')).toBeVisible();
  await expect(page.getByRole("button", { name: LUCKY_NAME })).toHaveCount(0);
  await page.goto("/meals/1/substitutions");
  await expect(page.getByRole("combobox")).toBeVisible();
  await expect(page.getByRole("button", { name: LUCKY_NAME })).toHaveCount(0);
  await page.goto("/sources");
  await expect(
    page.getByRole("heading", { level: 1, name: "Sources" }),
  ).toBeVisible();
  await expect(page.getByRole("button", { name: LUCKY_NAME })).toHaveCount(0);

  await page.goto("/");
  const search = page.getByRole("combobox", { name: "Search" });
  const lucky = page.getByRole("button", { name: "I'm feeling lucky" });
  await search.fill("margherita");
  await expect(
    page.getByRole("listbox", { name: "Suggestions" }),
  ).toBeVisible();
  await expect(lucky).toHaveCount(0);
  await search.press("Escape");
  await expect(lucky).toBeVisible();

  const lastId = CATALOG_IDS.at(-1);
  const firstId = CATALOG_IDS[0];
  if (lastId === undefined || firstId === undefined) {
    throw new Error("The dummy catalog must contain Food Object IDs");
  }
  await setRandom(page, 0.999999);
  const requestsBeforeClick = requests.length;
  await lucky.click();
  await expect(page).toHaveURL(`/meals/${lastId}`);
  await expect(page.locator(`[data-meal-page="${lastId}"]`)).toBeVisible();
  expect(lastId, "Search text does not restrict the selection").not.toBe(
    firstId,
  );
  expect(requests.length, "click starts no API request").toBe(
    requestsBeforeClick,
  );

  // Chromium does not grow history.length after a back navigation.
  await page.goBack();
  await expect(page).toHaveURL("/");
  await expect(lucky).toBeVisible();
  await search.fill("");
  await setRandom(page, 0);
  const requestsBeforeSecondClick = requests.length;
  await lucky.click();
  await expect(page).toHaveURL(`/meals/${firstId}`);
  await expect(page.locator(`[data-meal-page="${firstId}"]`)).toBeVisible();
  expect(requests.length, "second click starts no API request").toBe(
    requestsBeforeSecondClick,
  );

  await page.goBack();
  await expect(page).toHaveURL("/");
  await expect(lucky).toBeVisible();
  await search.fill("");
  await setRandom(page, 0);
  const requestsBeforeSpace = requests.length;
  await search.press("Tab");
  await expect(lucky).toBeFocused();
  await page.keyboard.press("Space");
  await expect(page).toHaveURL(`/meals/${firstId}`);
  await expect(page.locator(`[data-meal-page="${firstId}"]`)).toBeVisible();
  expect(requests.length, "Space starts no API request").toBe(
    requestsBeforeSpace,
  );

  await page.goBack();
  await expect(page).toHaveURL("/");
  await expect(lucky).toBeVisible();
});

test("suggestions hide the lucky action in mobile portrait and landscape", async ({
  page,
}) => {
  for (const viewport of [
    { width: 320, height: 568 },
    { width: 568, height: 320 },
  ]) {
    await page.setViewportSize(viewport);
    await page.goto("/");
    const search = page.getByRole("combobox", { name: "Search" });
    const lucky = page.getByRole("button", { name: "I'm feeling lucky" });
    await expect(lucky).toBeVisible();

    await search.fill("margherita");
    await expect(
      page.getByRole("listbox", { name: "Suggestions" }),
    ).toBeVisible();
    await expect(lucky).toHaveCount(0);

    await search.press("Escape");
    await expect(page.getByRole("listbox")).toHaveCount(0);
    await expect(lucky).toBeVisible();
  }
});
