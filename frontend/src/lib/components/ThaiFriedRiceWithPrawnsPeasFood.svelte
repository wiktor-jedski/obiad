<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { piece, riceBase } from "./ChickenFriedRiceFood.svelte";
  import { peeledPrawn } from "./FishStewWithRouilleFood.svelte";
  import { chopped } from "./ChickenCouscousFood.svelte";
  import { pea } from "./ChickenGratinFood.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";

  export { slice, leaf, egg, morsel, portion };
  export type Slice = "onion" | "garlic" | "chilli";
  export type Kind = Slice | "prawn" | "rice" | "pea" | "herb";
  export type Bite = {
    kind: Kind;
    i: number;
    x: number;
    y: number;
    a: number;
    s: number;
  };
  function scatter(kind: Kind, n: number, angle: number, size: number): Bite[] {
    const c = Math.cos(angle),
      s = Math.sin(angle);
    return sites(n).map((v) => ({
      kind,
      i: v.i,
      x: 76 * (v.x * c - v.y * s),
      y: 15 * (v.x * s + v.y * c),
      a: v.angle * (kind === "rice" ? 1.9 : 0.7),
      s: size,
    }));
  }
  export const aromatics = [
    ...scatter("onion", 13, 0.9, 0.81),
    ...scatter("garlic", 9, -1.7, 0.73),
    ...scatter("chilli", 8, 2.4, 0.74),
  ].sort((a, b) => a.y - b.y);
  export const rice = scatter("rice", 106, 0.14, 0.92),
    peas = scatter("pea", 24, 2.9, 1.08),
    herbs = scatter("herb", 16, 1.45, 0.84);
  export const prawns: Bite[] = [
    [-49, -5, 9],
    [-6, -9, -18],
    [43, -6, 15],
    [-58, 7, -24],
    [-17, 8, 7],
    [28, 9, -10],
    [62, 3, 35],
  ].map(([x, y, a], i) => ({ kind: "prawn", i, x, y, a, s: 0.47 }));
  const platedGrains = sites(47),
    platedPeas = sites(10),
    platedAromatics = sites(12);
  export const eggSites = [
    [111, 108, -8],
    [171, 105, 4],
    [114, 133, 5],
    [178, 131, -7],
  ];
  export const pepperSpots = [
    [-11, 1],
    [12, 3],
    [-6, 5],
    [7, -6],
    [-14, -3],
  ];
</script>

{#snippet slice(kind: Slice, cooked: number)}
  {#if kind === "onion"}
    <path
      d="M-14 -3 Q-1 6 14 -5 Q6 7 -6 5 Q-11 4 -14 -3Z"
      fill={`rgb(${244 - 23 * cooked} ${216 - 50 * cooked} ${227 - 126 * cooked})`}
      stroke={`rgb(${154 + 6 * cooked} ${79 + 33 * cooked} ${112 - 52 * cooked})`}
      stroke-width="1.4"
    />
    <path
      d="M-9 .7Q2 6 11 -2"
      fill="none"
      stroke={cooked > 0.55 ? "#f0ca7d" : "#d18fae"}
      stroke-width="1"
    />
  {:else if kind === "garlic"}
    <path
      d="M-7 1 Q-7 -4 -1 -5 Q5 -6 7 -4 Q8 1 4 3 Q-3 7 -7 1Z"
      fill={`rgb(${245 - 17 * cooked} ${230 - 49 * cooked} ${194 - 83 * cooked})`}
      stroke="#ab905f"
      stroke-width="1.1"
    /><path d="M-3 1q2 -2 5 -2" fill="none" stroke="#d5bb87" stroke-width="1" />
  {:else}
    <ellipse
      rx="7.2"
      ry="4.7"
      fill="none"
      stroke="#8f3c30"
      stroke-width="3.5"
    /><ellipse
      rx="7"
      ry="4.7"
      fill="none"
      stroke="#d75839"
      stroke-width="2.3"
    /><ellipse
      cx="2.5"
      cy="-2.5"
      rx="1.65"
      ry="1.1"
      fill="#fbe3a2"
      stroke="none"
    />
  {/if}
{/snippet}

{#snippet leaf()}
  <path
    d="M-9 4q2 -3 5 -4q-5 -3 -3 -5q2 -2 5 1q-2 -6 1 -7q3 0 4 4q1 -5 4 -4q3 2 0 7q4 -3 6 -1q1 3 -4 5q3 1 1 3q-3 3 -9 -1l-9 5Z"
    fill="#669c55"
    stroke="#3f7043"
    stroke-width="1.2"
  /><path
    d="M-7 4L5 -4M-.5 0l-2 -4"
    stroke="#a4c481"
    fill="none"
    stroke-width="1"
  />
{/snippet}

{#snippet egg(set: number, season: number)}
  <path
    d="M-23 0Q-25 -5 -18 -8Q-15 -13 -6 -11Q2 -16 10 -10Q20 -11 23 -6Q30 -.5 23 5Q20 11 11 9Q4 14 -2 10Q-9 13 -15 9Q-25 9 -23 0Z"
    fill="#fff7df"
    fill-opacity={0.31 + 0.69 * set}
    stroke={`rgb(${202 - 17 * set} ${199 - 53 * set} ${155 - 55 * set})`}
    stroke-opacity={0.46 + 0.54 * set}
    stroke-width="1.6"
  />
  <path
    d="M-17 5q4 5 9 2M14 6q6 0 8 -4"
    fill="none"
    stroke="#dfbb83"
    stroke-width="1.5"
    opacity={set}
  />
  <ellipse
    cx="-1"
    cy="-2"
    rx="9.6"
    ry={7.8 - 0.9 * set}
    fill={`rgb(${248 - 2 * set} ${165 + 25 * set} ${34 + 48 * set})`}
    stroke="#cb8e3f"
    stroke-width="1.4"
  /><path
    d="M-6 -4q2 -3 5 -2.6"
    fill="none"
    stroke="#ffebaa"
    stroke-width="1.6"
    opacity={1 - 0.58 * set}
  />
  {#each pepperSpots as pt, i (pt)}<circle
      cx={pt[0]}
      cy={pt[1]}
      r={i % 2 ? 0.87 : 1.04}
      fill={i % 2 ? "#fff" : "#665643"}
      stroke="none"
      opacity={season}
    />{/each}
{/snippet}
{#snippet morsel(kind: Kind, i: number, cook: number, tone: number, frost = 0)}
  {#if kind === "rice"}{@render piece("rice", i, 1, tone)}
  {:else if kind === "prawn"}{@render peeledPrawn(cook)}
  {:else if kind === "pea"}{@render pea()}{#if frost > 0}<path
        d="m-2 -2 2 .8 1.8 -1.6m-2 .9 .2 2"
        opacity={frost}
        stroke="#eef5d9"
        fill="none"
        stroke-width="1.35"
      />{/if}
  {:else if kind === "herb"}{@render chopped()}
  {:else}{@render slice(kind, cook)}{/if}
{/snippet}

<!-- One scoop and one bowl use the same mound. Coordinates are local to the rice surface. -->
{#snippet portion(i: number)}
  <g transform="scale(.50 .61)">{@render riceBase(1.3)}</g>
  {#each platedGrains as v (v.i)}<g
      transform="translate({v.x * 38} {v.y * 10.4 - 3}) rotate({v.angle *
        1.7}) scale(.72)">{@render morsel("rice", v.i, 1, 1.3)}</g
    >{/each}
  {#each platedAromatics as v (v.i)}<g
      transform="translate({v.x * 34} {v.y * 9.5 - 2}) rotate({v.angle +
        i * 6}) scale(.48)"
      >{@render morsel(
        v.i % 4 === 0
          ? "herb"
          : v.i % 4 === 1
            ? "garlic"
            : v.i % 4 === 2
              ? "chilli"
              : "onion",
        v.i,
        1,
        1.3,
      )}</g
    >{/each}
  {#each platedPeas as v (v.i)}<g
      transform="translate({mix(-1, 2, i / 3) - v.x * 33} {-3 +
        v.y * 10}) scale(.78)">{@render pea()}</g
    >{/each}
  <g transform="translate(-19 -4) rotate({-14 + i * 6}) scale(.37)"
    >{@render peeledPrawn(1)}</g
  ><g transform="translate(17 3) rotate({18 - i * 7}) scale(.36)"
    >{@render peeledPrawn(1)}</g
  >
{/snippet}
