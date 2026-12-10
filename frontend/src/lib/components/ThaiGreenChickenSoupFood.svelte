<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { limeLeaf } from "./BeefRendangFood.svelte";
  import {
    morsel,
    chicken,
    beans,
    curryPaste,
  } from "./ThaiGreenCurryFood.svelte";
  import { shoot } from "./SamlarKariKhmerRedCurryFood.svelte";
  import { jug as measuringJug } from "./AjiFood.svelte";
  import { mix, onionDie } from "./ZucchiniKitchen.svelte";
  export { ingredient, surface, jug, curryPaste };
  export type Kind =
    "onion" | "garlic" | "meat" | "leaf" | "top" | "bean" | "shoot" | "white";
  type Spot = { i: number; x: number; y: number; angle: number };
  const scatter = (n: number, turn: number): Spot[] =>
    sites(n).map((s) => ({
      ...s,
      x: 68 * (s.x * Math.cos(turn) - s.y * Math.sin(turn)),
      y: 15 * (s.y * Math.cos(turn) + s.x * Math.sin(turn)),
    }));
  const arranged = (coords: number[][]): Spot[] =>
    coords.map(([x, y, angle], i) => ({ x, y, angle, i }));
  /** Drawing positions for each soup ingredient. */
  export const amounts = {
    onion: scatter(27, 0.2),
    garlic: scatter(9, 1.2),
    meat: arranged([
      [-57, -3, 19],
      [-31, -8, -16],
      [2, -9, 10],
      [34, -8, -20],
      [56, -5, 10],
      [-46, 7, 5],
      [-19, 1, 16],
      [13, -1, 22],
      [51, 6, 9],
      [-30, 10, -10],
      [2, 11, 4],
      [25, 9, -12],
    ]),
    leaf: arranged([
      [-45, -7, 9],
      [-14, -8, -22],
      [49, 0, -12],
      [-12, 8, 18],
      [25, -5, -22],
    ]),
    top: scatter(18, 1.72),
    bean: arranged([
      [-59, 1, -17],
      [-34, -4, 12],
      [-2, -10, 8],
      [35, -4, -12],
      [42, 8, 16],
      [-13, 3, -18],
      [-35, 10, 9],
    ]),
    shoot: arranged([
      [-48, -2, -18],
      [-16, -6, 12],
      [44, -8, 2],
      [-29, 3, 14],
      [1, 6, -12],
      [57, 4, -21],
    ]),
    white: arranged([
      [-61, 3, 18],
      [-45, -9, -18],
      [-22, -4, 16],
      [7, -9, -14],
      [39, -8, -19],
      [-27, 8, -24],
      [8, 6, 10],
      [52, 4, 8],
    ]),
  } satisfies Record<Kind, Spot[]>;
  /** Soup ingredients in drawing order. */
  export const kinds =
    // SAFETY: The amounts literal has just been checked for exactly the keys in Kind.
    Object.keys(amounts) as Kind[];
  export const portions = kinds
    .flatMap((kind) =>
      amounts[kind].map((s) => ({ ...s, kind, key: kind + s.i })),
    )
    .sort((a, b) => a.y - b.y);
  export const stockColor = "#dfa95d",
    coconutColor = "#faf0d4",
    basilColor = "#508449",
    juiceColor = "#c7d680";
  export const richColor = "#a7bf7f",
    lightColor = "#d9d59e";
  const fat = sites(39);
</script>

{#snippet ingredient(kind: Kind, i: number, cook = 1, soft = 1)}
  {#if kind === "meat"}
    <g
      transform="scale({i === 11 ? 0.99 : 0.67 + (i % 3) * 0.045} {i === 11
        ? 0.9
        : 0.59 + (i % 3) * 0.05})"
      >{@render morsel(chicken[i % chicken.length], cook)}</g
    >
  {:else if kind === "onion"}<g
      transform="scale(.86 {0.86 - 0.15 * soft})"
      opacity={1 - 0.3 * soft}>{@render onionDie()}</g
    >
  {:else if kind === "garlic"}
    <ellipse
      rx="4.7"
      ry="2.6"
      fill="#f1e4b7"
      stroke="#b69b6b"
      stroke-width=".95"
    /><path
      d="M-2.7 .3q2.2 -1.5 4 -.6"
      fill="none"
      stroke="#d5bf92"
      stroke-width=".8"
    />
  {:else if kind === "leaf"}<g transform="scale(.299 .35)"
      >{@render limeLeaf()}</g
    >
  {:else if kind === "shoot"}<g transform="scale(.74 .74)">{@render shoot(i)}</g
    >
  {:else if kind === "bean"}<g transform="scale(.65 .75)"
      >{@render morsel(beans[i % beans.length], soft)}</g
    >
  {:else if kind === "top"}
    <path
      d="M-3.5 -2.3l5.5 -.3q2 1.7 1.2 4.1l-5.8 .8q-2.3 -1.6 -.9 -4.6Z"
      fill="#5a9256"
      stroke="#466e44"
      stroke-width=".9"
    />
    <ellipse
      cx="-2.9"
      rx="1.15"
      ry="2.4"
      fill="#a5bf77"
      stroke="#628951"
      stroke-width=".65"
    />
  {:else}
    <ellipse
      rx="6"
      ry="2.8"
      transform="rotate(-10)"
      fill="#f2efd0"
      stroke="#a4b67f"
      stroke-width="1"
    />
    <ellipse
      rx="3.75"
      ry="1.2"
      transform="rotate(-10)"
      fill="#cedaa6"
      stroke="#afbf8c"
      stroke-width=".58"
    />
  {/if}
{/snippet}

{#snippet surface(milk: number, stock: number, basil: number)}
  {#if milk > 0}
    {@const r = Math.sqrt(milk)}
    {@const color = `rgb(${mix(mix(242, 217, stock), 167, basil)} ${mix(mix(232, 213, stock), 191, basil)} ${mix(mix(197, 158, stock), 127, basil)})`}
    <g
      transform="translate({mix(165, 160, milk)} {112 - 2 * stock}) scale({r *
        (0.73 + 0.27 * stock)} {r * (0.8 + 0.2 * stock)})"
    >
      <ellipse rx="77" ry="19.4" fill={color} stroke="none" />
      {#each fat as s (s.i)}<ellipse
          cx={72 * s.x}
          cy={16.6 * s.y}
          rx={1 + (s.i % 3) * 0.56}
          ry={0.42 + 0.2 * (s.i % 3)}
          fill={s.i % 4 ? "#91a45e" : "#f3d996"}
          stroke="none"
          opacity={0.35 + 0.3 * basil}
        />{/each}
      <path
        d="M-68 -.2q4 -3.2 12 -4.2 m36 17q9 1.5 17 -.1 m43 -17q7 1 11 2.8"
        fill="none"
        stroke="#f9efc2"
        stroke-width="1.35"
      />
    </g>
  {/if}
{/snippet}

<!-- Same narrow graduated jug from juicing to blending to pouring; height and
     slope are expressed in the jug's local coordinates, relative to its lip. -->
{#snippet jug(id: string, height: number, slope: number, color: string)}
  <defs
    ><clipPath id="{id}-inside"
      ><path d="M-37 -43 L27 -42 L20 31 Q5 37 -17 33 L-28 -32Z" /></clipPath
    ></defs
  >
  {@render measuringJug(0, 0, 0)}
  {#if height - 37 * Math.max(0, slope) < 33}<g clip-path="url(#{id}-inside)">
      <path
        d="M-50 {height - 50 * slope}L42 {height + 42 * slope}V400H-50Z"
        fill={color}
        stroke="none"
      />
      <path
        d="M-50 {height - 50 * slope}L42 {height + 42 * slope}"
        stroke="#c6d99a"
        stroke-width="2.1"
      />
    </g>{/if}
  <path
    d="M-25 -28l4 26m36 -19h7m-8 9h6m-7 9h6m-7 9h6"
    fill="none"
    stroke="#eff4da"
    stroke-width="1.25"
    opacity=".8"
  />
{/snippet}
