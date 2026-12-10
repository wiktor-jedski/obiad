<svelte:options namespace="svg" />

<script module lang="ts">
  import { fry } from "./PoutineFood.svelte";
  import { tornLeaf } from "./TarbesSaladFood.svelte";
  import { olive } from "./AjiFood.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";

  export { definitions, strip, saladBit, gouda, item };
  export type Layer = "fries" | "meat" | "cheese" | "salad";
  export const columns = [0, 1, 2];
  export const ribbons = Array.from({ length: 9 }, (_, i) => i);
  export const sites = (layer: Layer) => layers[layer];
  const layers = {
    fries: makeSites("fries", 8),
    meat: makeSites("meat", 8),
    cheese: makeSites("cheese", 1),
    salad: makeSites("salad", 16),
  };
  function makeSites(layer: Layer, count: number) {
    return Array.from({ length: 3 * count }, (_, i) => {
      const g = Math.floor(i / count),
        j = i % count;
      const xc = (g - 1) * 60;
      const dx =
        layer === "cheese"
          ? 0
          : layer === "salad"
            ? ((j % 4) - 1.5) * 13.2 + ((i * 3) % 5) - 2
            : ((j % 2) - 0.5) * 27 + ((i * 5) % 7) - 3;
      const dy =
        layer === "cheese"
          ? 0
          : layer === "salad"
            ? -19 + Math.floor(j / 4) * 9.1 + ((i * 3) % 4)
            : -18 + Math.floor(j / 2) * 10.4 + ((i * 7) % 5);
      const y =
        dy -
        (layer === "fries"
          ? 0
          : layer === "meat"
            ? 3
            : layer === "cheese"
              ? 5
              : 10);
      const a = layer === "cheese" ? 0 : ((i * 23) % 39) - 19;
      return { i, g, j, dx, dy, x: xc + dx, y, a };
    });
  }
  export function kind(i: number) {
    if (i % 16 === 7 || i % 16 === 12) return 3;
    return [0, 0, 1, 2, 0, 1, 0, 2, 1, 0, 2, 0, 1, 2, 0, 0][i % 16];
  }
  // The cut edges expose flecks of fat and thin strata from the roasted stack.
  const contour =
    "M-53 -4 Q-55 -13 -44 -18 Q-36 -23 -25 -20 Q-12 -27 -1 -23 Q13 -27 22 -21 Q37 -23 45 -16 Q55 -11 53 1 Q54 15 43 18 Q32 25 21 20 Q12 25 2 22 Q-9 26 -20 20 Q-35 22 -43 15 Q-54 13 -53 -4Z";
</script>

{#snippet definitions(id: string)}
  <defs>
    <g id="{id}-shave" stroke-linejoin="round">
      <path
        d={contour}
        fill="var(--roast, #a96743)"
        stroke="#693e2d"
        stroke-width="2"
      />
      <path
        d="M-48 -8 Q-40 -16 -30 -13 T-10 -16 Q1 -19 13 -15 T36 -14 Q46 -14 48 -8 M-49 6 Q-37 12 -23 10 T3 14 Q17 17 26 12 Q38 14 46 8"
        fill="none"
        stroke="var(--grain, #d19b72)"
        stroke-width="3.5"
      />
      <path
        d="M-39 -2 q13 -7 25 -4 t22 -1 m8 0 q10 2 21 -3 M-29 3 q11 -3 19 1 t18 0 m12 0 11 -1"
        stroke="#e1b68a"
        fill="none"
        stroke-width="1.7"
      />
      <path
        d="M-42 -14 q5 -3 11 -3 m39 -3 9 2 m16 33 10 -4 M-27 17 l9 1"
        stroke="#77432d"
        stroke-width="2.5"
        fill="none"
      />
      {#each [-38, -21, -5, 13, 28, 40] as x, i (x)}<path
          d="M{x} {i % 2 ? 7 : -9} l2 -1.1 1.5 1.3 -2 .9Z"
          fill="#603d2c"
          stroke="none"
        />{/each}
    </g>
    {#each ribbons as i (i)}
      <clipPath id="{id}-band{i}"
        ><rect x={-54 + i * 12} y="-32" width="12" height="65" /></clipPath
      >
      <g id="{id}-strip{i}" transform="rotate(-90) translate({48 - i * 12} 0)"
        ><g clip-path="url(#{id}-band{i})"><use href="#{id}-shave" /></g></g
      >
    {/each}
  </defs>
{/snippet}

{#snippet strip(id: string, i: number)}<use
    href="#{id}-strip{(i % 7) + 1}"
  />{/snippet}

{#snippet saladBit(i: number)}
  {#if kind(i) === 0}<g transform="scale(.60 .57)">{@render tornLeaf(i)}</g>
  {:else if kind(i) === 1}
    <path
      d="M-7 0 l3 -5 7 .3 4 4.1 -3 5.2 -8 -.5Z"
      fill="#ce5339"
      stroke="#92412f"
      stroke-width="1.1"
    />
    <path
      d="M-5 -.7 l2.4 -3.2 5.3 .4 2.4 2.6 -3.6 1.7Z"
      fill="#f18a5c"
      stroke="none"
    /><path
      d="m-1.6 -1.9 1.3 .5 m1.7 -.7 1.2 .7"
      stroke="#ffdc8a"
      stroke-width="1.3"
    />
  {:else if kind(i) === 2}
    <path
      d="M-6.7 -2 l4.4 -3 7 1.2 2.1 5 -4.1 4.1 -7.5 -1.9Z"
      fill="#699757"
      stroke="#426e44"
      stroke-width="1.15"
    />
    <path
      d="M-6 -1.8 l4 -2.6 6.1 1.1 1.6 3.5 -5 1.7Z"
      fill="#d5e59d"
      stroke="none"
    /><path d="m-2 -2 1.1 .7 m2 -1 1 .8" stroke="#a4b96c" stroke-width="1.3" />
  {:else}<g transform="rotate(65) scale(.72 .78)">{@render olive()}</g>{/if}
{/snippet}

{#snippet gouda(i: number, melt: number)}
  {@const w = mix(27, 33, melt)}
  {@const drip = (i % 2 ? 10 : 7) * melt}
  <g stroke-linejoin="round">
    <path
      d="M{-w + 2 + 4 * melt} {-21 + 3 * melt} Q{-w * 0.5} {-21 - 6 * melt} {w -
        3 -
        3 * melt} {-21 + 2 * melt} Q{w + 2 * melt} -20 {w} {-18 +
        6 * melt} Q{w - 4 * melt} 0 {w + 2} {13 + drip * 0.4} Q{w + 4} {19 +
        drip} {w - 3} {18 + drip * 0.6} Q{w - 8} {18 - drip * 0.7} {w -
        13} {18 + drip * 0.6} T{w - 23} {18 + drip * 0.3} Q{w - 29} {18 -
        drip * 0.6} {-w + 15} 18 Q{-w + 10} {18 + drip * 1.7} {-w + 5} {18 +
        drip} Q{-w + 3} {18 + drip * 0.6} {-w + 1} {18 - drip * 0.2} Q{-w -
        4} 20 {-w - 3} 15 Q{-w + 2 * melt} 0 {-w + 2 + 4 * melt} {-21 +
        3 * melt}Z"
      fill="hsl(42 86% {67 + 5 * melt}%)"
      stroke="#c58c42"
      stroke-width="1.15"
      stroke-opacity={1 - 0.86 * melt}
    />
    <path
      d="M{-w + 6 + 4 * melt} {-16 + melt} q6 {-1 - 3 * melt} {12 +
        5 * melt} -1 m7 26 q6 {2 - 4 * melt} 11 .1"
      fill="none"
      stroke="#ffe59e"
      stroke-width={1.6 + melt}
    />
    <g opacity={1 - melt}
      ><ellipse
        cx="10"
        cy="-7"
        rx="2.8"
        ry="1.6"
        fill="#dbad52"
        stroke="none"
      /><ellipse
        cx="-11"
        cy="8"
        rx="1.6"
        ry="1.1"
        fill="#d5a74d"
        stroke="none"
      /></g
    >
  </g>
{/snippet}

{#snippet item(id: string, layer: Layer, i: number, melt = 0)}
  {#if layer === "fries"}<g transform="scale(.85 1.02)">{@render fry(i, 1)}</g>
  {:else if layer === "meat"}<g
      transform="scale(.86 .88)"
      style="--roast:#955736;--grain:#bd845b">{@render strip(id, i)}</g
    >
  {:else if layer === "cheese"}{@render gouda(i, melt)}
  {:else}{@render saladBit(i)}{/if}
{/snippet}
