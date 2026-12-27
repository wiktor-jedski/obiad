import { expect, test, type Locator } from "@playwright/test";
import { chooseLanguage } from "./header";
import { expectNoHorizontalOverflow, VIEWPORTS } from "./responsive";

const names = {
  en: "Beef Banh Mi Bowls with Sriracha Mayo, Carrot and Pickled Cucumber, served with rice and fresh vegetables",
  pl: "Wietnamskie miski banh mi z wołowiną, majonezem sriracha, marchewką i marynowanym ogórkiem",
};

// Recipe selection deliberately scrolls the viewer into view. Compare document positions.
async function positions(elements: Locator) {
  return elements.evaluateAll((nodes) =>
    nodes.map((node) => {
      const rect = node.getBoundingClientRect();
      return [rect.top + window.scrollY, rect.height];
    }),
  );
}

async function enter(input: Locator, text: string) {
  await input.fill(text);
  await input.press("Enter");
}

test.use({ hasTouch: true, contextOptions: { reducedMotion: "reduce" } });

for (const language of ["en", "pl"] as const) {
  for (const { width, height } of VIEWPORTS) {
    test.describe(`${language} at ${width}px`, () => {
      test.use({ viewport: { width, height } });

      test("steps scroll independently and keep every row in place", async ({
        page,
      }) => {
        await page.goto("/meals/2");
        await chooseLanguage(page, language);
        const rows = page.locator("ol button");
        const caption = page.locator("figcaption > span");
        await expect(rows.first()).toHaveAttribute("aria-current", "step");
        await page.evaluate(() => document.fonts.ready);
        const before = await positions(rows);
        const line = await caption.evaluate((el) =>
          parseFloat(getComputedStyle(el).lineHeight),
        );
        await expect(caption).toHaveCSS("height", `${line * 3}px`);
        const arrows = page.locator("figure button");
        await arrows.last().click();
        await expect(rows.nth(1)).toHaveAttribute("aria-current", "step");
        expect(await positions(rows)).toEqual(before);
        await rows.last().tap();
        await expect(rows.last()).toHaveAttribute("aria-current", "step");
        expect(await positions(rows)).toEqual(before);
        await caption.hover();
        await page.mouse.wheel(0, 100);
        await expect
          .poll(() => caption.evaluate((el) => el.scrollTop))
          .toBeGreaterThan(0);
        await arrows.first().click();
        await arrows.last().click();
        expect(await caption.evaluate((el) => el.scrollTop)).toBe(0);
        expect(await positions(rows)).toEqual(before);
        await expectNoHorizontalOverflow(page, "recipe");
      });

      test("estimates, errors and scaling keep meal controls in place", async ({
        page,
      }) => {
        await page.goto("/meals/1");
        await chooseLanguage(page, language);
        const marker = page
          .locator("button[aria-label]")
          .filter({ hasText: "!" });
        const quantity = page.locator("[data-nutrition-editor=quantity]");
        await expect(
          page.locator('[data-card-reveal-state="shown"]'),
        ).toBeVisible();
        await page.evaluate(() => document.fonts.ready);
        const controls = page.locator(
          "[data-find-substitutes], ul li, figure, ol",
        );
        const before = await positions(controls);
        await marker.tap();
        const note = page.getByRole("tooltip");
        await expect(note).toBeInViewport({ ratio: 1 });
        await expect(note).toHaveCSS("background-color", "rgb(22, 29, 22)");
        expect(await positions(controls)).toEqual(before);
        await page.locator("#meal-ingredients-heading").tap();
        await expect(note).toBeHidden();
        await enter(quantity, "100001");
        await expect(page.locator("#nutrition-edit-error")).toBeVisible();
        expect(await positions(controls)).toEqual(before);
        await enter(quantity, "100000");
        await expect(page.locator("#nutrition-edit-error")).toBeHidden();
        await expect(page.locator("ul li").first()).toContainText("75000");
        expect(await positions(controls)).toEqual(before);
        await expectNoHorizontalOverflow(page, "scaled meal");
      });

      test("long search names wrap and the whole row opens the meal", async ({
        page,
      }) => {
        await page.route("**/api/v1/food-suggestions*", async (route) => {
          if (
            new URL(route.request().url()).searchParams.get("query") !== "banh"
          )
            return route.continue();
          await route.fulfill({
            json: {
              items: [
                { foodObjectId: 1, names: { en: "Pizza", pl: "Pizza" } },
                { foodObjectId: 2, names },
              ],
            },
          });
        });
        await page.goto("/");
        await chooseLanguage(page, language);
        const search = page.getByRole("combobox");
        await search.fill("banh");
        const options = page.getByRole("option");
        const row = options.last();
        await expect(row).toHaveAccessibleName(names[language]);
        const box = (await row.boundingBox())!;
        expect(box.height).toBeGreaterThan(36);
        expect(
          await row.evaluate(
            (el) =>
              el.scrollWidth <= el.clientWidth &&
              el.scrollHeight <= el.clientHeight,
          ),
        ).toBe(true);
        await search.press("ArrowDown");
        await expect(row).toHaveAttribute("aria-selected", "true");
        await expect(page.getByRole("tooltip")).toBeHidden();
        await row.tap({ position: { x: box.width - 24, y: 18 } });
        await expect(page).toHaveURL(/\/meals\/2$/);
      });

      test("field and group errors leave the submit button in place", async ({
        page,
      }) => {
        await page.goto("/macro-search");
        await chooseLanguage(page, language);
        const inputs = page.locator("[data-macro-field]");
        const submit = page.locator("[data-macro-submit]");
        await page.evaluate(() => document.fonts.ready);
        const before = (await submit.boundingBox())!;
        async function expectMessageBelowButton(kind: "field" | "group") {
          const error = page.locator(`[data-macro-${kind}-error]`);
          await expect(error).toBeVisible();
          expect((await error.boundingBox())!.y).toBeGreaterThan(
            before.y + before.height,
          );
          expect(await submit.boundingBox()).toEqual(before);
        }
        await inputs.first().fill("abc");
        await inputs.first().press("Tab");
        await expectMessageBelowButton("field");
        for (const input of await inputs.all()) await input.fill("0");
        await expectMessageBelowButton("group");
        await inputs.first().fill("10");
        await expect(submit).toBeEnabled();
        expect(await submit.boundingBox()).toEqual(before);
        await expectNoHorizontalOverflow(page, "macro form");
      });

      test("editable macros match substitute spacing and errors keep results still", async ({
        page,
      }) => {
        await page.goto("/meals/1/substitutions");
        await chooseLanguage(page, language);
        const cards = page.locator("[data-card-reveal-state=shown] article");
        await expect(cards.nth(1)).toBeVisible();
        await page.evaluate(() => document.fonts.ready);
        const gaps = await cards.evaluateAll((nodes) =>
          nodes.slice(0, 2).map((node) => {
            const label = node.querySelector("dt")!.getBoundingClientRect();
            const value = node.querySelector("dd")!.getBoundingClientRect();
            return value.top + value.height / 2 - label.bottom;
          }),
        );
        expect(gaps[0]).toBeCloseTo(gaps[1]!, 1);
        const input = page.locator("[data-nutrition-editor=protein]");
        await expect(input).toHaveCSS("height", "44px");
        const results = page.locator("[data-substitutions-heading]");
        const before = await positions(results);
        await enter(input, "invalid");
        await expect(page.locator("#nutrition-edit-error")).toBeVisible();
        expect(await positions(results)).toEqual(before);
        await enter(input, "40");
        await expect(page.locator("#nutrition-edit-error")).toBeHidden();
        expect(await positions(results)).toEqual(before);
      });
    });
  }
}
