<svelte:options namespace="svg" />

<script module lang="ts">
  import { pot } from "./OssobucoFood.svelte";
  import { whole } from "./RatatouilleFood.svelte";
  import { strip, sites } from "./MejadraKitchen.svelte";
  import { tomatoRound } from "./OmeletWithHamAndVegetablesFood.svelte";
  import { chopped } from "./ChickenCouscousFood.svelte";
  import { cube } from "./BeefStewFood.svelte";
  import { longGrain, grains } from "./CurryRiceWithChickenFood.svelte";
  import { bite } from "./TofuStirFryFood.svelte";
  import { mix, ease } from "./ZucchiniKitchen.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  export {
    pan,
    food,
    riceMound,
    cashew,
    chili,
    paste,
    stir,
    pieceOfLamb,
    saffron,
    seed,
  };
  export const meatSites = [
    [106, 87],
    [139, 80],
    [171, 81],
    [205, 85],
    [91, 98],
    [125, 96],
    [156, 94],
    [188, 98],
    [218, 96],
    [130, 106],
    [167, 108],
    [198, 105],
  ];
  export const nuts = sites(6),
    threads = sites(16),
    onions = sites(18),
    herbs = sites(24);
  export const garnish = [
    ...sites(18).map((s) => ({ ...s, kind: "fried" as const })),
    ...nuts.map((s) => ({ ...s, x: -s.x, y: -s.y, kind: "cashew" as const })),
    ...sites(15).map((s) => ({
      ...s,
      x: s.y,
      y: -s.x,
      kind: "herbs" as const,
    })),
  ];
  export type Kind =
    | "onion"
    | "paste"
    | "ginger"
    | "garlic"
    | "chili"
    | "tomato"
    | "herbs"
    | "fried"
    | "cashew";
  const perKind: { kind: Kind; count: number; stage: number }[] = [
    { kind: "onion", count: 18, stage: 8 },
    { kind: "paste", count: 3, stage: 9 },
    { kind: "ginger", count: 2, stage: 9 },
    { kind: "chili", count: 5, stage: 9 },
    { kind: "garlic", count: 4, stage: 9 },
    { kind: "tomato", count: 6, stage: 10 },
    { kind: "herbs", count: 24, stage: 11 },
  ];
  export const aromatics = perKind.flatMap(({ count, kind, stage }, k) =>
    sites(count).map((s) => ({
      ...s,
      kind,
      stage,
      key: kind + s.i,
      x: s.x * Math.cos(k) - s.y * Math.sin(k),
      y: s.x * Math.sin(k) + s.y * Math.cos(k),
      order: s.i / Math.max(1, count - 1),
    })),
  );
</script>

{#snippet pan(fill: string)}
  <!-- Two metal loops and a shallower body than the separate rice stockpot. -->
  <g transform="translate(0 26) scale(1 .72)">{@render pot(fill)}</g>
{/snippet}
{#snippet cashew(gold: number)}
  {@render bite("cashew")}
  {#if gold < 1}<g opacity={1 - gold}
      ><path
        d="M-9 -4 Q-9 -10 -3 -10 Q-1 -10 1 -7 Q3 -5 0 -3 Q-3 -3 -2 0 Q1 6 6 2 Q9 0 10 3 Q12 7 6 10 Q-1 13 -6 7 Q-11 3 -9 -4Z"
        fill="#f2dbab"
        stroke="#b3966b"
        stroke-width="1.3"
      /><path
        d="M-6 -5q-2 8 4 11"
        stroke="#fff0c8"
        stroke-width="1.5"
        fill="none"
      /></g
    >{/if}
{/snippet}
{#snippet chili(open: number)}
  <path
    d="M-31 -4 Q-36 -6 -37 -11 L-40 -10 Q-38 -3 -31 0Z"
    fill="#718d3d"
    stroke="#4e6535"
    stroke-width="1.3"
  />
  <path
    d="M-31 -6 Q-25 -9 -13 -4 Q9 6 32 -4 Q24 7 8 8 Q-9 10 -24 4 Q-34 2 -31 -6Z"
    fill="#4d8c46"
    stroke="#345b35"
    stroke-width="1.45"
  />
  <path d="M-27 -4q9 -1 18 4" fill="none" stroke="#9db76b" stroke-width="1.5" />
  <svg x="-28" y="-6" width={57 * open} height="16" overflow="hidden"
    ><g transform="translate(28 6)">
      <path
        d="M-28 -3Q-17 -3 -6 1Q9 5 28 -1Q12 10 -5 5Q-16 0 -28 -3Z"
        fill="#ccda8d"
        stroke="#52773b"
        stroke-width=".8"
      />
      <path
        d="m-15 -.7 2 .3m7 3.2 2 .6m7 1.5 2 .2m6 -.7 2 -.3"
        stroke="#f9ebbe"
        stroke-width="1.9"
      />
    </g></svg
  >
{/snippet}
{#snippet paste(ginger: boolean)}
  <path
    d="M-14 3Q-17 -.5 -11 -4Q-9 -8 -2 -6Q4 -11 9 -5Q15 -4 15 1Q13 7 3 6Q-8 9 -14 3Z"
    fill={ginger ? "#d8aa5d" : "#e5d2a4"}
    stroke={ginger ? "#a77a3f" : "#b49a72"}
    stroke-width="1.3"
  />
  <path
    d="M-8 0q6 -5 11 -3m-5 6q5 1 11 -3"
    stroke={ginger ? "#efd48c" : "#fff0c9"}
    fill="none"
    stroke-width="1.3"
  />
{/snippet}
{#snippet food(kind: Kind, i: number, cook: number)}
  {#if kind === "onion" || kind === "fried"}<g transform="scale(.86 .8)"
      >{@render strip(i, kind === "fried" ? 0.89 : 0.35 * cook)}</g
    >
  {:else if kind === "cashew"}<g transform="scale(.81 .74)"
      >{@render cashew(1)}</g
    >
  {:else if kind === "chili"}<g transform="scale(.54 .64)">{@render chili(1)}</g
    >
  {:else if kind === "ginger" || kind === "paste"}<g
      transform="scale({0.82 + 0.16 * cook} {0.86 - 0.34 * cook})"
      >{@render paste(kind === "ginger")}</g
    >
  {:else if kind === "garlic"}<g transform="scale(.32 .31)"
      >{@render whole("garlic")}</g
    >
  {:else if kind === "tomato"}<g
      transform="scale({0.89 - 0.05 * cook} {0.53 - 0.08 * cook})"
      >{@render tomatoRound()}<ellipse
        rx="17"
        ry="15.4"
        fill="#a83622"
        opacity={0.35 * cook}
        stroke="none"
      /></g
    >
  {:else}<g transform="scale({1 - 0.23 * cook})">{@render chopped()}</g>{/if}
{/snippet}
{#snippet pieceOfLamb(i: number, brown: number, depth = 0)}
  <g
    transform="rotate({((i % 3) - 1) * 11}) scale({i === 10
      ? 1.12
      : 0.84} {i === 10 ? 0.85 : 0.67})"
  >
    <svg x="-17" y="-14" width="34" height={33 - 18 * depth} overflow="hidden"
      ><g transform="translate(17 14)"
        >{@render cube(brown)}
        <path
          d="M-8 -3q4 -3 8 -3m3 13 5 -2"
          fill="none"
          stroke={brown > 0.5 ? "#ce9669" : "#efb1a3"}
          stroke-width="1.5"
        />
      </g></svg
    >
  </g>
{/snippet}
{#snippet riceMound(rx: number, ry: number, cook: number, gold = 0, wave = 0)}
  <path
    transform="scale({rx / 52} {ry / 13})"
    d="M-53 1Q-53 -4 -43 -5Q-37 -11 -29 -9Q-19 -15 -10 -12Q-2 -17 8 -13Q19 -14 26 -9Q38 -10 42 -6Q55 -4 53 2Q49 8 35 8Q25 13 13 11Q-2 15 -14 11Q-26 13 -34 9Q-49 10 -53 1Z"
    fill={gold > 0.55 ? "#edce89" : "#f1e7c7"}
    stroke="#c6b28a"
    stroke-width="1.05"
  />
  {#each grains as s (s.i)}
    <g
      transform="translate({rx * 0.92 * s.x + 1.9 * wave * Math.cos(s.i)} {ry *
        0.83 *
        s.y -
        ry * 0.19 * (1 - s.x * s.x) +
        wave * Math.sin(s.i)}) rotate({s.angle + 13 * wave}) scale({rx < 40
        ? 0.68
        : 0.89})"
      >{@render longGrain(
        s.i,
        cook,
        s.i % 4 === 0 ? 0.12 * gold : gold * (0.39 + 0.2 * (s.i % 4)),
      )}</g
    >
  {/each}
{/snippet}
{#snippet seed(i: number, poppy = false)}
  {#if poppy}<circle
      r="1.25"
      fill="#fff4d8"
      stroke="#c5ac83"
      stroke-width=".5"
    />
  {:else}<path
      transform="rotate({i * 31})"
      d="M-3.7 1Q-2 -2.6 3.8 -1Q2 1.8 -3.7 1Z"
      fill="#926834"
      stroke="#694a30"
      stroke-width=".65"
    />{/if}
{/snippet}
{#snippet saffron(i: number)}<path
    transform="rotate({i * 29})"
    d="M-4 -1q2 -2 4 .3t4 -1"
    fill="none"
    stroke={i % 3 ? "#ae3820" : "#d26327"}
    stroke-width="1.5"
  />{/snippet}
{#snippet stir(t: number, turns = 2, spread = 59)}
  {@const contact = ease(t, 0, 0.12) - ease(t, 0.86, 1)}
  {@const angle = ease(t, 0.09, 0.9) * Math.PI * 2 * turns}
  {#if contact > 0}<g opacity={contact}
      ><WoodenSpoon
        x={160 + spread * Math.sin(angle)}
        y={94 + 10 * Math.cos(angle) - 29 * (1 - contact)}
        angle={22 - 19 * Math.sin(angle)}
      /></g
    >{/if}
{/snippet}
