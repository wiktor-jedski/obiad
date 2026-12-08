import { parseArgs } from "node:util";
import { chromium, type Page } from "@playwright/test";
import { captureStep } from "./capture";
import { checkStep, type Finding } from "./rules";

const usage =
  "Usage: bun run review:animations [--origin http://127.0.0.1:5173] MEAL[/STEP] ...";

function parseSelection(selector: string) {
  const match = /^([1-9]\d*)(?:\/([1-9]\d*))?$/.exec(selector);
  if (!match)
    throw new Error(`Invalid recipe selection: ${selector}. ${usage}`);
  return { meal: match[1], step: match[2] ? Number(match[2]) : undefined };
}

function showFindings(ref: string, findings: readonly Finding[]) {
  for (const { rule, observed } of findings) {
    console.log(`${rule} ${ref}: ${observed}`);
  }
  return findings.length;
}

async function reviewStep(page: Page, meal: string, step: number) {
  const ref = `${meal}/${step}`;
  const button = page.locator("ol li button").nth(step - 1);
  await button.click();
  const caption = await page.locator("figure figcaption").innerText();
  try {
    const frames = await captureStep(page);
    return showFindings(ref, checkStep(caption, frames));
  } catch (error) {
    showFindings(ref, checkStep(caption, []));
    throw new Error(`${ref}: animation not checked: ${error}`);
  }
}

async function main() {
  const { values, positionals } = parseArgs({
    args: process.argv.slice(2),
    allowPositionals: true,
    options: {
      origin: { type: "string", default: "http://127.0.0.1:5173" },
      help: { type: "boolean", short: "h" },
    },
  });
  if (values.help) {
    console.log(usage);
    return 0;
  }
  if (!positionals.length) throw new Error(usage);
  const selections = positionals.map(parseSelection);
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ reducedMotion: "no-preference" });
    page.setDefaultTimeout(10_000);
    let previousMeal = "";
    let findings = 0;
    let reviewed = 0;
    for (const { meal, step } of selections) {
      if (previousMeal !== meal) {
        await page.goto(new URL(`/meals/${meal}`, values.origin).href);
        previousMeal = meal;
      }
      const buttons = page.locator("ol li button");
      await buttons.first().waitFor();
      const count = await buttons.count();
      if (step !== undefined && step > count) {
        throw new Error(`${meal}/${step}: recipe has only ${count} steps`);
      }
      for (let n = step ?? 1; n <= (step ?? count); n++) {
        findings += await reviewStep(page, meal, n);
        reviewed++;
      }
    }
    console.log(`Checked ${reviewed} step(s); ${findings} finding(s).`);
    return findings ? 1 : 0;
  } finally {
    await browser.close();
  }
}

try {
  process.exitCode = await main();
} catch (error) {
  console.error(error instanceof Error ? error.message : String(error));
  process.exitCode = 2;
}
