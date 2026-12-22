import { expectNoHorizontalOverflow, VIEWPORTS } from "./responsive";
import { isLandingDialogueRequest } from "./request-purpose";
import { openSubstitutionsFromMeal } from "./navigation";
import { cpSync, existsSync, mkdirSync } from "node:fs";
import { dirname } from "node:path";
import { expect, test, type Page, type TestInfo } from "@playwright/test";

const PIZZA_FOOD_OBJECT_ID = 1;

const PIZZA_PAGE_0_IDS = [13, 29, 3] as const;

const PIZZA_PAGE_1_IDS = [26, 35, 10] as const;

const REVIEW_COPY_DIR = "/tmp/obiad-task53-responsive-accessible-presentation";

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

async function renderedCardIDs(page: Page): Promise<number[]> {
  const cards = page.locator("[data-result-card]");
  return cards.evaluateAll((elements) =>
    elements.map((element) =>
      Number(element.getAttribute("data-food-object-id")),
    ),
  );
}

async function expectCardColumns(
  page: Page,
  vp: (typeof VIEWPORTS)[number],
): Promise<void> {
  const cards = page.locator(
    "[data-selected-food-summary], [data-result-card]",
  );
  await expect(page.locator('[data-card-reveal-state="waiting"]')).toHaveCount(
    0,
  );
  await expect(
    page.locator('[data-card-reveal-state="revealing"]'),
  ).toHaveCount(0);
  const boxes = await cards.evaluateAll((elements) =>
    elements.map((element) => {
      const box = element.getBoundingClientRect();
      const image = element
        .querySelector("[data-result-card-image]")
        ?.getBoundingClientRect();
      const content = element
        .querySelector("[data-card-content]")
        ?.getBoundingClientRect();
      return {
        x: box.x,
        y: box.y,
        width: box.width,
        radius: getComputedStyle(element).borderRadius,
        image: image && {
          x: image.x,
          y: image.y,
          width: image.width,
          height: image.height,
        },
        content: content && { x: content.x, y: content.y },
      };
    }),
  );
  expect(boxes.length).toBeGreaterThanOrEqual(4);
  for (const [index, box] of boxes.entries()) {
    expect(box.width).toBeLessThanOrEqual(920);
    expect(Math.abs(box.x - boxes[0]!.x)).toBeLessThanOrEqual(1);
    expect(Math.abs(box.width - boxes[0]!.width)).toBeLessThanOrEqual(1);
    expect(box.radius).toBe("28px");
    if (index > 0) expect(box.y).toBeGreaterThan(boxes[index - 1]!.y);
    expect(box.image).toBeDefined();
    expect(box.content).toBeDefined();
    if (vp.width < 640) {
      expect(
        Math.abs(box.image!.width - box.image!.height),
      ).toBeLessThanOrEqual(1);
      expect(box.content!.y).toBeGreaterThan(box.image!.y);
    } else {
      expect(box.content!.x).toBeGreaterThan(box.image!.x);
      expect(Math.abs(box.image!.width / box.width - 0.38)).toBeLessThan(0.02);
    }
  }
}

async function gateSubstitutePosts(page: Page): Promise<{
  release: (postNumber: 1 | 2) => void;
}> {
  const gates = [Promise.withResolvers<void>(), Promise.withResolvers<void>()];
  let postCount = 0;
  await page.route("**/api/v1/substitutes/search", async (route) => {
    if (isLandingDialogueRequest(route.request())) {
      await route.continue();
      return;
    }
    postCount += 1;
    const gate = gates.at(postCount - 1);
    if (gate !== undefined) {
      await gate.promise;
    }
    await route.continue();
  });
  return {
    release(postNumber: 1 | 2): void {
      gates[postNumber - 1].resolve();
    },
  };
}

async function runPrimaryFlow(
  page: Page,
  testInfo: TestInfo,
  vp: (typeof VIEWPORTS)[number],
): Promise<void> {
  await page.setViewportSize({ width: vp.width, height: vp.height });
  await page.goto("/");
  await expect(page).toHaveTitle("Obiad");
  const main = page.locator("main");
  await expect(main).toHaveAttribute("data-interaction-state", "empty");

  await expectNoHorizontalOverflow(page, `${vp.name} empty`);

  const posts = await gateSubstitutePosts(page);

  const search = page.getByPlaceholder("Search foods");
  await search.fill("pizza");
  await expect(page.locator('[role="listbox"]')).toBeVisible();
  await expectNoHorizontalOverflow(page, `${vp.name} open-suggestion`);

  await page.locator(`#food-suggestion-option-${PIZZA_FOOD_OBJECT_ID}`).click();
  await expect(page).toHaveURL(/\/meals\/1$/);
  await openSubstitutionsFromMeal(page, PIZZA_FOOD_OBJECT_ID);
  await expect(main).toHaveAttribute("data-interaction-state", "loadingNew");
  await expect(page.locator("[data-card-spinner]")).toHaveCount(0);
  await expectNoHorizontalOverflow(page, `${vp.name} pending new-Search`);
  posts.release(1);
  await expect(main).toHaveAttribute("data-interaction-state", "results");
  await expect
    .poll(async () => renderedCardIDs(page))
    .toEqual([...PIZZA_PAGE_0_IDS]);

  await expectCardColumns(page, vp);
  await expectNoHorizontalOverflow(page, `${vp.name} completed result`);

  const number = page.locator("[data-nutrition-editor=quantity]");
  await number.fill("abc");
  await number.press("Enter");
  await expect(number).toHaveAttribute("aria-invalid", "true");
  await expectNoHorizontalOverflow(page, `${vp.name} invalid-quantity`);

  await number.fill("200");
  await number.press("Enter");
  await expect(main).toHaveAttribute("data-interaction-state", "results");
  await expect(page.locator("[data-card-spinner]")).toHaveCount(0);
  await expectNoHorizontalOverflow(
    page,
    `${vp.name} local quantity projection`,
  );

  const sentinel = page.locator("[data-pagination-sentinel]");
  await sentinel.scrollIntoViewIfNeeded();
  await expect(main).toHaveAttribute("data-interaction-state", "loadingMore");
  await expect(sentinel.getByRole("status").locator("svg")).toBeInViewport();
  await expectNoHorizontalOverflow(page, `${vp.name} pending-pagination`);
  posts.release(2);
  await expect(main).toHaveAttribute("data-interaction-state", "results");
  await expect
    .poll(async () => renderedCardIDs(page))
    .toEqual([...PIZZA_PAGE_0_IDS, ...PIZZA_PAGE_1_IDS]);

  await expectCardColumns(page, vp);
  await expectNoHorizontalOverflow(page, `${vp.name} completed later-page`);

  const screenshotName = `responsive-accessible-presentation-${vp.name}.png`;
  const screenshotPath = testInfo.outputPath(screenshotName);
  await page.screenshot({ path: screenshotPath, fullPage: true });
  await testInfo.attach(screenshotName, {
    path: screenshotPath,
    contentType: "image/png",
  });

  const mirror = `${REVIEW_COPY_DIR}/${screenshotName}`;
  if (!existsSync(dirname(mirror))) {
    mkdirSync(dirname(mirror), { recursive: true });
  }
  cpSync(screenshotPath, mirror);
  console.log(
    `[responsive-accessible-presentation] review attachment ${screenshotName}: ${screenshotPath} (mirrored to ${mirror})`,
  );
}

test.describe("Responsive accessible presentation", () => {
  for (const vp of VIEWPORTS) {
    test(`the primary flow fits at ${vp.name} with one shared card column and no page-level horizontal overflow across every surface (P17-G2, P17-G3, P17-G4, REQ-062, REQ-063, REQ-073)`, async ({
      page,
    }, testInfo) => {
      await useBrowserLanguages(page, ["en-US"]);
      await runPrimaryFlow(page, testInfo, vp);
    });
  }
});
