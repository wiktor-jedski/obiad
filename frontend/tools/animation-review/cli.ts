import { mkdir, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { parseArgs } from "node:util";
import { chromium, type Page } from "@playwright/test";
import { captureStep, captureStrip } from "./capture";
import type { GeometryGroup } from "./geometry";
import { checkStep, type Finding } from "./rules";

const usage =
  "Usage: bun run review:animations [--origin URL] [--geometry] [--width PX] [--strips DIR] MEAL[/STEP] ...";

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

interface Review {
  geometry: boolean;
  strips?: string;
  checked: number;
  findings: number;
  failed: number;
  unmeasured: number;
  flagged: number;
  groups: Map<string, string[]>;
}

function recordGeometry(review: Review, ref: string, groups: GeometryGroup[]) {
  if (!groups.length) {
    review.unmeasured++;
    console.log(`UNMEASURED ${ref}: no marked subjects in sampled frames`);
    return;
  }
  if (groups.some((group) => group.warnings.length)) review.flagged++;
  for (const { name, sample, warnings } of groups) {
    const key = name.endsWith("/unmarked layout") ? `${name} ${ref}` : name;
    const lines = review.groups.get(key) ?? [];
    lines.push(`  ${ref} @ ${sample.time} ms: ${sample.detail}`);
    for (const { time, detail } of warnings) {
      lines.push(`  WARN ${ref} @ ${time} ms: ${detail}`);
    }
    review.groups.set(key, lines);
  }
}

async function reviewStep(
  page: Page,
  meal: string,
  step: number,
  review: Review,
) {
  const ref = `${meal}/${step}`;
  const button = page.locator("ol li button").nth(step - 1);
  await button.press("Enter");
  await button.and(page.locator('[aria-current="step"]')).waitFor();
  const caption = await page.locator("figure figcaption").innerText();
  const capture = await captureStep(page, review.geometry).catch((error) => {
    review.findings += showFindings(ref, checkStep(caption, []));
    throw error;
  });
  review.findings += showFindings(ref, checkStep(caption, capture.frames));
  if (review.strips) {
    const strip = await captureStrip(page, capture.groups);
    await writeFile(join(review.strips, `${meal}-${step}.svg`), strip);
  }
  if (review.geometry) recordGeometry(review, ref, capture.groups);
  review.checked++;
}

function summary(review: Review) {
  console.log(
    `Checked ${review.checked} step(s); ${review.findings} finding(s).`,
  );
  if (review.geometry) {
    for (const [name, lines] of review.groups)
      console.log([name, ...lines].join("\n"));
    console.log(
      `Geometry: ${review.checked - review.unmeasured} measured, ${review.unmeasured} unmeasured, ${review.failed} failed, ${review.flagged} flagged (warnings only).`,
    );
  }
  return review.failed ? 2 : review.findings ? 1 : 0;
}

async function inspectSelections(
  page: Page,
  selections: { meal: string; step?: number }[],
  origin: string,
  review: Review,
) {
  let previousMeal = "";
  let count = 0;
  for (const { meal, step } of selections) {
    const buttons = page.locator("ol li button");
    try {
      if (previousMeal !== meal) {
        await page.goto(new URL(`/meals/${meal}`, origin).href);
        await buttons.first().waitFor();
        count = await buttons.count();
        previousMeal = meal;
      }
    } catch (error) {
      previousMeal = "";
      console.error(`${meal}: recipe not loaded: ${error}`);
      review.failed++;
      continue;
    }
    if (step !== undefined && step > count) {
      console.error(`${meal}/${step}: recipe has only ${count} steps`);
      review.failed++;
      continue;
    }
    for (let n = step ?? 1; n <= (step ?? count); n++) {
      try {
        await reviewStep(page, meal, n, review);
      } catch (error) {
        console.error(`${meal}/${n}: animation not checked: ${error}`);
        review.failed++;
      }
    }
  }
}

async function main() {
  const { values, positionals } = parseArgs({
    args: process.argv.slice(2),
    allowPositionals: true,
    options: {
      origin: { type: "string", default: "http://127.0.0.1:5173" },
      geometry: { type: "boolean" },
      strips: { type: "string" },
      width: { type: "string" },
      help: { type: "boolean", short: "h" },
    },
  });
  if (values.help) {
    console.log(usage);
    return 0;
  }
  if (!positionals.length) throw new Error(usage);
  const selections = positionals.map(parseSelection);
  const geometry = Boolean(values.geometry || values.strips);
  const width = Number(values.width ?? (geometry ? 320 : 1280));
  if (!Number.isSafeInteger(width) || width <= 0) throw new Error(usage);
  if (values.strips) await mkdir(values.strips, { recursive: true });
  const review: Review = {
    geometry,
    strips: values.strips,
    checked: 0,
    findings: 0,
    failed: 0,
    unmeasured: 0,
    flagged: 0,
    groups: new Map(),
  };
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({
      reducedMotion: "no-preference",
      viewport: { width, height: 800 },
    });
    page.setDefaultTimeout(10_000);
    await inspectSelections(page, selections, values.origin, review);
    return summary(review);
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
