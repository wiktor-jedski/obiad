import type { Page } from "@playwright/test";
import {
  createGeometryProbe,
  type GeometryGroup,
  type GeometryProbe,
} from "./geometry";
import type { FrameLabel } from "./rules";

// Playwright runs this function in the recipe document, not in the CLI.
async function sampleDrawing(drawing: Element, probe: GeometryProbe | null) {
  const svg = drawing.querySelector(":scope > div > div > svg");
  if (!(svg instanceof SVGSVGElement) || !svg.parentElement) {
    throw new Error("The selected recipe step has no playback SVG.");
  }
  // RecipeAnimation uses 4200 ms of action, a 1000 ms hold and two 450 ms fades.
  const actionMs = 4200;
  const clocks = svg.parentElement.getAnimations().filter((animation) => {
    const timing = animation.effect?.getTiming();
    return timing?.duration === 6100 && timing.iterations === Infinity;
  });
  if (clocks.length !== 1) {
    throw new Error("Expected one recipe playback clock. Use normal motion.");
  }

  const keys = new Map<SVGTextElement, string>();
  const range = document.createRange();
  const visibility = { opacityProperty: true, visibilityProperty: true };

  function hasPaint(color: string, opacity: string): boolean {
    return (
      Number.parseFloat(opacity) > 0 &&
      color !== "none" &&
      !/^rgba\([^)]*,\s*0\)$|\/\s*0%?\)$/.test(color)
    );
  }

  function visiblePart(node: Node, viewport: DOMRect): string {
    const span = node.parentElement;
    if (!(
      span instanceof SVGTextContentElement || span instanceof SVGAElement
    )) {
      return "";
    }
    if (!span.checkVisibility(visibility)) return "";
    const style = getComputedStyle(span);
    if (
      !hasPaint(style.fill, style.fillOpacity) &&
      !(
        hasPaint(style.stroke, style.strokeOpacity) &&
        Number.parseFloat(style.strokeWidth) > 0
      )
    ) {
      return "";
    }
    range.selectNodeContents(node);
    const { left, right, top, bottom } = range.getBoundingClientRect();
    const inScene =
      Math.min(right, viewport.right) > Math.max(left, viewport.left) &&
      Math.min(bottom, viewport.bottom) > Math.max(top, viewport.top);
    return inScene ? (node.textContent ?? "") : "";
  }

  function readFrame(scene: SVGSVGElement): FrameLabel[] {
    const viewport = scene.getBoundingClientRect();
    if (
      !scene.isConnected ||
      !scene.checkVisibility(visibility) ||
      !viewport.width ||
      !viewport.height
    ) {
      throw new Error("The recipe playback surface is not visible.");
    }
    const labels: FrameLabel[] = [];
    for (const label of scene.querySelectorAll("text")) {
      if (!(label instanceof SVGTextElement)) continue;
      if (
        label.closest(
          "defs, symbol, clipPath, mask, pattern, marker, filter, foreignObject",
        )
      ) {
        continue;
      }
      const walker = document.createTreeWalker(label, NodeFilter.SHOW_TEXT);
      let text = "";
      for (let node = walker.nextNode(); node; node = walker.nextNode()) {
        text += visiblePart(node, viewport);
      }
      text = text.trim();
      if (!text) continue;
      let key = keys.get(label);
      if (key === undefined) {
        key = String(keys.size);
        keys.set(label, key);
      }
      labels.push({ key, text });
    }
    return labels;
  }

  const [clock] = clocks;
  const start = clock.currentTime;
  const running = clock.playState === "running";
  clock.pause();
  try {
    await clock.ready;
    const frames: FrameLabel[][] = [];
    // Sample rapid cuts and turns every 42 ms. Keep the text-only cadence unchanged.
    const intervals = probe ? 100 : 10;
    for (let i = 0; i <= intervals + 1; i++) {
      const time = i > intervals ? actionMs + 500 : (i * actionMs) / intervals;
      clock.currentTime = time;
      // The viewer already queued its draw callback for this frame.
      const { promise, resolve } = Promise.withResolvers<number>();
      requestAnimationFrame(resolve);
      await promise;
      frames.push(readFrame(svg));
      probe?.sample(svg, time);
    }
    return { frames, groups: probe?.result() ?? [] };
  } finally {
    clock.currentTime = start;
    if (running) clock.play();
  }
}

const drawingSelector =
  '[role="group"] > figure:has(> figcaption) > div > div > :first-child';

/** Sample visible labels and, when requested, geometry on the same paused clock. */
export async function captureStep(page: Page, geometry: boolean) {
  const drawing = page
    .locator(drawingSelector)
    .describe("selected recipe step drawing");
  if (!geometry)
    return drawing.evaluate(sampleDrawing, null, { timeout: 5000 });
  await drawing.scrollIntoViewIfNeeded();
  const probe = await page.evaluateHandle(createGeometryProbe);
  try {
    return await drawing.evaluate(sampleDrawing, probe, { timeout: 10_000 });
  } finally {
    await probe.dispose();
  }
}

/** Capture the actual composite, including clipping and occlusion, for local review. */
export async function captureStrip(page: Page, groups: GeometryGroup[]) {
  const svg = page.locator(drawingSelector).locator(":scope > div > div > svg");
  const clock = await svg.evaluateHandle(
    (node) => node.parentElement!.getAnimations()[0],
  );
  const start = await clock.evaluate(async (animation) => {
    const time = Number(animation.currentTime);
    const running = animation.playState === "running";
    animation.pause();
    await animation.ready;
    return { time, running };
  });
  try {
    const warnings = groups.flatMap((group) => group.warnings);
    const focus = warnings.sort((a, b) => b.severity - a.severity)[0]?.time;
    const times =
      focus === undefined
        ? [0, 1050, 2100, 3150, 4700]
        : new Set([
            0,
            Math.max(0, focus - 84),
            focus,
            Math.min(4700, focus + 84),
            4700,
          ]);
    const frames: string[] = [];
    for (const time of times) {
      await clock.evaluate(async (animation, time) => {
        animation.currentTime = time;
        const { promise, resolve } = Promise.withResolvers<number>();
        requestAnimationFrame(resolve);
        await promise;
      }, time);
      const image = await svg.screenshot();
      const x = frames.length * 320;
      frames.push(
        `<image x="${x}" width="320" height="200" href="data:image/png;base64,${image.toString("base64")}"/><text x="${x + 8}" y="218">${time} ms</text>`,
      );
    }
    return `<svg xmlns="http://www.w3.org/2000/svg" width="${frames.length * 320}" height="226" fill="white"><rect width="100%" height="100%" fill="#303236"/>${frames.join("")}</svg>`;
  } finally {
    await clock.evaluate((animation, { time, running }) => {
      animation.currentTime = time;
      if (running) animation.play();
    }, start);
    await clock.dispose();
  }
}
