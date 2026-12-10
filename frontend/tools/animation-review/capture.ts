import type { Page } from "@playwright/test";
import type { FrameLabel } from "./rules";

// Playwright runs this function in the recipe document, not in the CLI.
async function sampleDrawing(drawing: Element): Promise<FrameLabel[][]> {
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
    const intervals = 10;
    for (let i = 0; i <= intervals + 1; i++) {
      clock.currentTime =
        i > intervals ? actionMs + 500 : (i * actionMs) / intervals;
      // The viewer already queued its draw callback for this frame.
      const { promise, resolve } = Promise.withResolvers<number>();
      requestAnimationFrame(resolve);
      await promise;
      frames.push(readFrame(svg));
    }
    return frames;
  } finally {
    clock.currentTime = start;
    if (running) clock.play();
  }
}

/** Sample visible SVG labels on the selected step in an isolated recipe page. */
export async function captureStep(page: Page): Promise<FrameLabel[][]> {
  return page
    .locator(
      '[role="group"] > figure:has(> figcaption) > div > div > :first-child',
    )
    .describe("selected recipe step drawing")
    .evaluate(sampleDrawing, undefined, { timeout: 5000 });
}
