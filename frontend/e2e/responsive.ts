import { expect, type Page } from "@playwright/test";

/** Browser sizes for the mobile, tablet, and desktop flows. */
export const VIEWPORTS = [
  { name: "320x568", width: 320, height: 568 },
  { name: "768x1024", width: 768, height: 1024 },
  { name: "1280x720", width: 1280, height: 720 },
] as const;

/** Checks that neither the document nor its body can scroll horizontally. */
export async function expectNoHorizontalOverflow(page: Page, surface: string) {
  const overflow = await page.evaluate(() => ({
    documentScrollWidth: document.documentElement.scrollWidth,
    documentClientWidth: document.documentElement.clientWidth,
    bodyScrollWidth: document.body.scrollWidth,
    bodyClientWidth: document.body.clientWidth,
    innerWidth: window.innerWidth,
  }));
  expect(
    overflow.documentScrollWidth,
    `${surface}: document scrollWidth`,
  ).toBeLessThanOrEqual(overflow.documentClientWidth);
  expect(
    overflow.documentScrollWidth,
    `${surface}: document scrollWidth`,
  ).toBeLessThanOrEqual(overflow.innerWidth);
  expect(
    overflow.bodyScrollWidth,
    `${surface}: body scrollWidth`,
  ).toBeLessThanOrEqual(overflow.bodyClientWidth);
  expect(
    overflow.bodyScrollWidth,
    `${surface}: body scrollWidth`,
  ).toBeLessThanOrEqual(overflow.innerWidth);
}
