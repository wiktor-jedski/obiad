<svelte:options namespace="svg" />

<script module lang="ts">
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { chilli } from "./SpaghettiAllaPuttanescaFood.svelte";
  import PadThaiBite from "./PadThaiBite.svelte";
  export { prawn, chestnut, bite };
  export const soy = "#593b30",
    slurry = "#bd926e",
    sauce = "#913e26";
  export const shrimp = [
    [-46, -9, -10],
    [0, -10, 8],
    [44, -7, -13],
    [-43, 7, 10],
    [2, 7, -9],
    [45, 7, 12],
  ];
  export const chestnuts = [
    [-56, -4, 9],
    [-21, -8, -14],
    [17, -7, 15],
    [53, -4, -17],
    [-31, 8, 7],
    [12, 7, -8],
    [43, 8, 6],
  ];
  export type Kind = "chestnut" | "chilli" | "peanut" | "ginger" | "garlic";
  const veg = (kind: Kind, points: number[][]) =>
    points.map(([x, y, a], i) => ({ kind, x, y, a, i }));
  export const crunchy = [
    ...veg("chestnut", chestnuts),
    ...veg(
      "peanut",
      sites(17).map((s) => [67 * s.y, -16 * s.x, s.angle]),
    ),
    ...veg("chilli", [
      [-55, 6, -13],
      [-9, -7, 15],
      [35, 2, -16],
    ]),
  ].sort((a, b) => a.y - b.y);
  export const aromatics = sites(22).map((s) => ({
    // SAFETY: The index selects either garlic or ginger; Kind includes both aromatics.
    kind: (s.i % 2 ? "garlic" : "ginger") as Kind,
    x: 66 * s.x,
    y: 14 * s.y,
    a: s.angle,
    i: s.i,
  }));

  // All tipping vessels pivot about the pouring lip. Food slides along the dish before becoming airborne.
  export type Lip = { x: number; y: number; r: number; s: number };
  const angle = (t: number, c: Lip) =>
    Math.sign(c.r) * 39 * ease(t, 0.02, 0.34);
  export function tipped(t: number, c: Lip) {
    return `translate(${c.x} ${c.y}) rotate(${angle(t, c)}) scale(${c.s}) translate(${-c.r} 0)`;
  }
  export function transfer(
    t: number,
    c: Lip,
    x: number,
    y: number,
    dx: number,
    dy: number,
    i: number,
  ) {
    const begin = 0.13 + 0.33 * part((c.r - x) / (2 * c.r)) + 0.022 * (i % 3);
    const slide = ease(t, begin, begin + 0.16),
      fall = part(t, begin + 0.16, begin + 0.39);
    const rad = (angle(t, c) * Math.PI) / 180,
      u = (x - c.r) * (1 - slide) * c.s,
      v = y * (1 - slide) * c.s;
    return {
      x: mix(c.x + u * Math.cos(rad) - v * Math.sin(rad), dx, fall),
      y: mix(c.y + u * Math.sin(rad) + v * Math.cos(rad), dy, fall * fall),
      fall,
      turn: angle(t, c) * (1 - fall),
    };
  }
  export const seamX = (u: number) => -25 + 44 * u;
  export const seamY = (u: number) => 1 - 14 * u + 18 * u * u;
</script>

<!-- The lobes share a hinge along the belly. Opening them changes the cut surfaces, not the tail. -->
{#snippet prawn(open: number, cook = 0, coat = 0, glaze = 0)}
  {@const skin = `rgb(${145 + 96 * cook - 27 * glaze} ${167 - 22 * cook - 37 * glaze} ${172 - 53 * cook - 43 * glaze})`}
  {@const flesh = `rgb(${187 + 68 * cook - 8 * glaze} ${202 + 31 * cook - 42 * glaze} ${205 + 6 * cook - 57 * glaze})`}
  {@const rib = `rgb(${99 + 98 * cook - 17 * glaze} ${125 - 7 * cook - 30 * glaze} ${132 - 38 * cook - 31 * glaze})`}
  <g
    stroke="#685e54"
    stroke-width="1.25"
    stroke-linejoin="round"
    stroke-linecap="round"
  >
    <path
      d="M17 7 Q24 10 20 15 Q17 22 5 23 L9 18 L1 17 Q5 13 12 14 Q7 12 6 8 Q12 7 16 11Z"
      fill={skin}
    />
    <path
      d="M17 14 Q13 17 10 18 M16 13 L11 10"
      fill="none"
      stroke={rib}
      stroke-width="1.2"
    />
    <path
      d="M-25 5 Q-31 -1 -25 -8 Q-20 {-14 - 3 * open} -10 {-14 -
        3 * open} Q1 {-17 -
        4 *
          open} 10 -10 Q18 -7 22 2 Q26 10 19 15 L14 12 Q19 8 15 3 Q7 -3 -2 0 Q-16 7 -25 5Z"
      fill={skin}
    />
    {#each [-18, -8, 3, 12] as x, i (x)}
      <path
        d="M{x} {[-11, -14, -13, -8][i] - 2 * open} q{6 - i} 4 {4 - i} {i < 2
          ? 12
          : 9}"
        fill="none"
        stroke={rib}
        stroke-width="1.65"
      />
    {/each}
    {#if open > 0}
      <path
        d="M-25 1 Q-3 -6 19 5 Q18 {5 + 4 * open} 13 {5 + 5 * open} Q2 {1 +
          6 * open} -8 {3 + 10 * open} Q-20 {8 + 15 * open} -26 {5 +
          10 * open} Q-30 {2 + 5 * open} -25 1Z"
        fill={flesh}
      />
      <path
        d="M-23 {3 + 3 * open} Q-15 {1 + 2 * open} -9 {1 + 2 * open} M-7 {4 +
          5 * open} q5 -2 8 -2"
        stroke="#f8f2de"
        opacity={0.75 * open}
        fill="none"
        stroke-width="1.6"
      />
    {/if}
    <path
      d="M-24 -6 q4 -4 9 -5 M-3 {-10 - 2 * open} l4 1"
      stroke={cook > 0.6 ? "#fff1d2" : "#dfebe3"}
      fill="none"
      stroke-width="1.9"
    />
    <g opacity={coat * (1 - cook)} fill="#d5b48b" stroke="none"
      ><path
        d="M-24 -6 q8 -8 19 -5 q-12 0 -16 7Z M-18 7 q7 -5 15 -4 q-4 3 -14 7Z M8 -4 q7 0 11 6 q-4 -2 -9 -3Z"
      /></g
    >
    <g opacity={ease(cook, 0.39, 0.83)} fill="#b5763d" stroke="none"
      ><path
        d="M-22 -8 q2 -3 6 -2 l-1 2 -4 2Z M-6 7 q3 -4 6 -3 l-2 3 -3 1Z M9 -4 l3 .3 2 2 -4 -.2Z"
      /></g
    >
    {#if glaze > 0}<g opacity={glaze} fill="none"
        ><path
          d="M-21 -10 q5 -4 9 -3 M-18 11 q8 -5 12 -5 M10 -4 l5 2"
          stroke="#ac542e"
          stroke-width="2.6"
        /><path
          d="M-18 -11 l4 -1 M-17 10 l3 -1"
          stroke="#ffd297"
          stroke-width="1.45"
        /></g
      >{/if}
  </g>
{/snippet}

{#snippet chestnut(glaze = 0)}
  <path
    d="M-10 -.4 Q-9 -6 -2 -6 Q5 -7 10 -2 L10 3 Q7 7 -1 7 Q-9 7 -10 3Z"
    fill={glaze > 0.5 ? "#ce9e6d" : "#e0cba6"}
    stroke="#927951"
    stroke-width="1.15"
  />
  <path
    d="M-10 -1 Q-10 -5 -4 -6 Q3 -8 9 -4 Q13 -.6 7 2 Q-.5 6 -8 2Z"
    fill={glaze > 0.5 ? "#f0cb97" : "#fff0ce"}
    stroke="#b59d76"
    stroke-width="1.05"
  />
  <path
    d="m-5 -2 2 -.8 m4 2 2.5 -1 m-5 -1 .8 -.5"
    stroke="#c6ae85"
    fill="none"
    stroke-width="1.1"
  />
{/snippet}

{#snippet bite(kind: Kind, toast: number, glaze: number)}
  {#if kind === "chestnut"}{@render chestnut(glaze)}
  {:else if kind === "peanut"}<g transform="scale(1.43 1.32)"
      ><PadThaiBite kind="peanut" /><path
        d="M-3.5 .8 Q-1 -1 .5 -.6 Q2.5 -1.5 3.2 -.6 Q1 3 -2 2.6Z"
        fill="#ac6639"
        stroke="none"
        opacity={toast}
      /></g
    >
  {:else if kind === "chilli"}<g transform="scale(.60 .89)"
      >{@render chilli()}</g
    >
  {:else if kind === "ginger"}<path
      d="M-4 1 q2 -3 4 -.7 t4 -1.8"
      fill="none"
      stroke="#d5ae66"
      stroke-width="2.1"
    />
  {:else}<path
      d="M-2.7 -.4 l2 -2 3.4 .9 -.4 2.6 -3.4 .2Z"
      fill="#f2dcac"
      stroke="#b3976c"
      stroke-width=".75"
    />{/if}
{/snippet}
