<svelte:options namespace="svg" />

<script module lang="ts">
  // The cut line in the 320 × 200 board view, from the far to the near face.
  export type CutSite = { x: number; back: number; front: number };
  export const release = 0.56;
</script>

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { ease, mix } from "./ZucchiniKitchen.svelte";

  let { site, next, phase }: { site: CutSite; next?: CutSite; phase: number } =
    $props();

  // Draw toward the handle along the flat of the edge (x=0..24, y≈-1).
  // Leave room for the tip at -48 and handle at +85, even on the return.
  function entry(cut: CutSite) {
    return Math.max(55, cut.back - 24);
  }
  const exit = $derived(Math.min(108, site.front));
  const draw = $derived(ease(phase, 0.12, release));
  const lift = $derived(1 - ease(phase, 0, 0.12) + ease(phase, release, 0.72));
  const travel = $derived(next ? ease(phase, 0.69, 1) : 0);
  const x = $derived(mix(site.x, next?.x ?? site.x, travel) - 1 + 8 * lift);
  const y = $derived(
    mix(mix(entry(site), exit, draw), next ? entry(next) : exit, travel),
  );
</script>

<g
  data-phase={phase < 0.12
    ? "approach"
    : phase < release
      ? "contact"
      : phase < 0.72
        ? "release"
        : "return"}
  opacity={next ? 1 : 1 - ease(phase, 0.72, 1)}
>
  <ChefKnife transform="translate({x} {y}) rotate({90 - 6 * lift})" />
</g>
