/** Visible text from one SVG label. Its key identifies the DOM node across frames. */
export interface FrameLabel {
  key: string;
  text: string;
}

/** A review rule and the displayed evidence for its failure. */
export interface Finding {
  rule: "GAS-1" | "TIMER-2" | "TIMER-4";
  observed: string;
}

const gasSetting = String.raw`(?:\d+(?:[.,/]\d+)?[¼½¾]?|[¼½¾])`;
const gasMark = new RegExp(
  String.raw`\bgas(?:[\s‐‑–-]*marks?(?!\p{L})(?:\s*[:#]?\s*${gasSetting})?|[\s-]+${gasSetting})(?![\p{L}\d])`,
  "giu",
);
const number = String.raw`\d+(?:[.,]\d+)?`;
const amount = String.raw`[−-]?(?:\d+:[0-5]\d|${number})`;
const range = String.raw`\s*(?:[-‐‑‒–—]|to)\s*`;
const unit = String.raw`(?:hours?|hrs?|h|minutes?|mins?|seconds?|secs?|s)\b|(?:[°º]\s*[CF]\b|℃|℉|degrees?\s+(?:Celsius|Fahrenheit)\b)`;
const quantity = new RegExp(
  String.raw`(?<![\p{L}\d])(?<!\d[.:])(${amount})(?:${range}(${amount}))?\s*[-‐‑]?\s*(${unit})`,
  "giu",
);
// An apostrophe is a unit only on a duration badge, not inside quoted text or a possessive.
const primeBadge = new RegExp(
  String.raw`^(?:(?:timer|time|cook|bake|rest|simmer|boil|fry|steam|wait)\s*:?\s*)?(?:for\s+)?(?:about\s+|[~≈]\s*)?((${number})(?:\s*['′]?${range}(${number}))?\s*['′])$`,
  "iu",
);

interface Reading {
  kind: "duration" | "temperature";
  value: string;
  text: string;
  reported: boolean;
}

function magnitude(text: string, factor: number): number {
  const [whole, minutes] = text.replace("−", "-").replace(",", ".").split(":");
  return Number(whole) * factor + (Number(minutes ?? 0) * factor) / 60;
}

function reading(
  text: string,
  first: string,
  last: string | undefined,
  unitText: string,
): Reading {
  const unitName = unitText.toLowerCase();
  const temperature = /^[°º℃℉d]/u.test(unitName);
  const factor = unitName.startsWith("h")
    ? 3600
    : unitName.startsWith("m")
      ? 60
      : 1;
  const bounds = last === undefined ? [first] : [first, last];
  const scale = temperature ? (/[f℉]/u.test(unitName) ? "F" : "C") : "s";
  return {
    kind: temperature ? "temperature" : "duration",
    value: `${bounds.map((n) => magnitude(n, factor)).join("…")}${scale}`,
    text,
    reported: false,
  };
}

function readings(text: string): Reading[] {
  const prime = primeBadge.exec(text.trim());
  if (prime) return [reading(prime[1], prime[2], prime[3], "min")];
  return Array.from(text.matchAll(quantity), ([shown, first, last, unitText]) =>
    reading(shown, first, last, unitText),
  );
}

function changes(
  before: Reading[],
  after: Reading[],
  targets: Set<string>,
): string[] {
  const evidence: string[] = [];
  if (before.length !== after.length) return evidence;
  for (const [index, next] of after.entries()) {
    const prior = before[index];
    if (prior.kind !== next.kind) continue;
    next.reported = prior.reported;
    if (next.reported || prior.value === next.value) continue;
    if (targets.has(prior.value) && targets.has(next.value)) continue;
    evidence.push(`“${prior.text}” → “${next.text}”`);
    next.reported = true;
  }
  return evidence;
}

/** Yield the gas-mark settings found in a recipe instruction or display label. */
export function* gasMarkReferences(text: string) {
  for (const [reference] of text.matchAll(gasMark)) yield reference;
}

/** Check the selected caption and ordered samples. A missing label ends its comparison. */
export function checkStep(
  caption: string,
  frames: readonly (readonly FrameLabel[])[],
): Finding[] {
  const findings = new Map<string, Finding>();
  function report(rule: Finding["rule"], observed: string): void {
    findings.set(`${rule}:${observed}`, { rule, observed });
  }
  function checkGas(text: string, source: string): void {
    for (const reference of gasMarkReferences(text))
      report("GAS-1", `${source}: ${reference}`);
  }

  checkGas(caption, "Caption");
  const targets = new Set(readings(caption).map((entry) => entry.value));
  type Sample = { text: string; readings: Reading[] };
  let previous = new Map<string, Sample>();
  for (const frame of frames) {
    const current = new Map<string, Sample>();
    for (const { key, text } of frame) {
      const prior = previous.get(key);
      if (prior?.text === text) {
        current.set(key, prior);
        continue;
      }
      checkGas(text, "SVG");
      const next = readings(text);
      for (const entry of next) {
        if (/['′]$/u.test(entry.text)) report("TIMER-2", entry.text);
      }
      if (prior) {
        for (const observed of changes(prior.readings, next, targets))
          report("TIMER-4", observed);
      }
      current.set(key, { text, readings: next });
    }
    previous = current;
  }
  return [...findings.values()];
}
