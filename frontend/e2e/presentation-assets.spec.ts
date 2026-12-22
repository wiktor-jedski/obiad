import { expect, test } from "@playwright/test";
import { openSubstitutionsFromMeal } from "./navigation";

const PREVIEW_ORIGIN = "http://127.0.0.1:4173";

const UI_FONT_COMPUTED = "Inter, system-ui, sans-serif";
const DATA_FONT_COMPUTED = '"Roboto Mono", ui-monospace, monospace';

test.describe("presentation assets", () => {
  test("the UI uses local fonts and cards use bundled Source Serif 4", async ({
    page,
  }) => {
    const requests: { url: string; resourceType: string }[] = [];
    page.on("request", (request) =>
      requests.push({
        url: request.url(),
        resourceType: request.resourceType(),
      }),
    );

    await page.goto("/");
    await expect(page).toHaveTitle("Obiad");

    await page
      .getByRole("combobox", { name: /^(Search|Szukaj)$/ })
      .fill("margherita");
    await page.locator("#food-suggestion-option-1").click();
    await expect(page).toHaveURL(/\/meals\/1$/);
    await openSubstitutionsFromMeal(page, 1);
    await expect(page.locator('[data-card-reveal-state="shown"]')).toHaveCount(
      4,
    );
    await page.evaluate(() => document.fonts.ready);
    await expect(page.locator("[data-card-summary]").first()).toHaveCSS(
      "font-family",
      /Source Serif 4/,
    );
    await expect(page.locator("[data-result-card] h3").first()).toHaveCSS(
      "font-family",
      /Inter/,
    );

    const observed = await page.evaluate(() => {
      const body = getComputedStyle(document.body);

      const dataProbe = document.createElement("span");
      dataProbe.style.fontFamily = "var(--font-data)";
      document.body.appendChild(dataProbe);
      const dataProbeFamily = getComputedStyle(dataProbe).fontFamily;
      dataProbe.remove();

      const faces: Record<string, string>[] = [];
      for (const sheet of document.styleSheets) {
        let rules: CSSRuleList;
        try {
          rules = sheet.cssRules;
        } catch {
          continue;
        }
        for (const rule of rules) {
          if (rule instanceof CSSFontFaceRule) {
            faces.push({
              family: rule.style.getPropertyValue("font-family"),
              weight: rule.style.getPropertyValue("font-weight"),
              style: rule.style.getPropertyValue("font-style"),
              src: rule.style.getPropertyValue("src"),
              display: rule.style.getPropertyValue("font-display"),
            });
          }
        }
      }

      return { bodyFontFamily: body.fontFamily, dataProbeFamily, faces };
    });
    expect(observed.bodyFontFamily).toBe(UI_FONT_COMPUTED);
    expect(observed.dataProbeFamily).toBe(DATA_FONT_COMPUTED);

    expect(observed.faces).toEqual(
      expect.arrayContaining([
        {
          family: "Inter",
          weight: "100 900",
          style: "normal",
          src: 'local("Inter")',
          display: "swap",
        },
        {
          family: '"Roboto Mono"',
          weight: "100 700",
          style: "normal",
          src: 'local("Roboto Mono")',
          display: "swap",
        },
      ]),
    );
    expect(observed.faces).toEqual(
      expect.arrayContaining([
        expect.objectContaining({
          family: expect.stringContaining("Source Serif 4"),
          src: expect.stringContaining("url("),
        }),
      ]),
    );
    expect(requests.some((request) => request.resourceType === "font")).toBe(
      true,
    );
    for (const request of requests) {
      expect(
        new URL(request.url).origin,
        `unexpected request origin ${request.url}`,
      ).toBe(PREVIEW_ORIGIN);
    }
  });

  test("the bundled placeholder is exposed from the Vite origin and decodes as a 512×512 PNG", async ({
    page,
  }) => {
    const requestUrls: string[] = [];
    page.on("request", (request) => requestUrls.push(request.url()));

    await page.goto("/");

    const placeholderUrl = await page
      .locator("main")
      .getAttribute("data-placeholder-url");
    if (placeholderUrl === null || placeholderUrl === "") {
      throw new Error("Application did not expose the bundled placeholder URL");
    }
    const absoluteUrl = new URL(placeholderUrl, PREVIEW_ORIGIN);
    expect(absoluteUrl.origin).toBe(PREVIEW_ORIGIN);

    const decoded = await page.evaluate(async (target: string) => {
      const response = await fetch(target);
      const contentType = response.headers.get("content-type");
      const bytes = new Uint8Array(await response.arrayBuffer());
      const bitmap = await createImageBitmap(
        new Blob([bytes], { type: "image/png" }),
      );
      return {
        status: response.status,
        contentType,
        width: bitmap.width,
        height: bitmap.height,
        signature: Array.from(bytes.subarray(0, 8)),
      };
    }, absoluteUrl.href);

    expect(decoded.status).toBe(200);
    expect(decoded.contentType).toBe("image/png");
    expect(decoded.width).toBe(512);
    expect(decoded.height).toBe(512);
    expect(decoded.signature).toEqual([
      0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a,
    ]);

    for (const url of requestUrls) {
      expect(new URL(url).origin, `unexpected request origin ${url}`).toBe(
        PREVIEW_ORIGIN,
      );
    }
  });
});
