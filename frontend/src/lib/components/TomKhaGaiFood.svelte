<svelte:options namespace="svg" />

<script module lang="ts">
  import { stalk, limeLeaf } from "./BeefRendangFood.svelte";
  import { chilli } from "./SpaghettiAllaPuttanescaFood.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  export { grass, pepper, halfLeaf, oyster, paste, bite };
  export const coconut = "#f6e8c9",
    seasoned = "#efe0c0",
    juice = "#c8d685",
    fish = "#995d34";
  export type Kind = "grass" | "leaf" | "root" | "thigh" | "oyster" | "pepper";
  const row = (kind: Kind, coords: number[][]) =>
    coords.map(([x, y, a], i) => ({ kind, x, y, a, i }));
  export const herbs = [
    ...row("grass", [
      [-54, -3, -9],
      [2, -10, 8],
      [54, 2, -13],
      [-24, 9, 13],
    ]),
    ...row("leaf", [
      [-40, -9, -18],
      [-18, -6, 26],
      [14, -3, -11],
      [40, -8, 12],
      [-52, 5, -12],
      [21, 11, -19],
    ]),
    ...row("root", [
      [-7, 6, 9],
      [45, 7, -9],
    ]),
  ];
  export const chicken = row("thigh", [
    [-57, 1, 7],
    [-27, -10, -15],
    [-12, 8, 7],
    [20, -8, -10],
    [34, 6, 12],
    [56, -4, -8],
  ]);
  export const mushrooms = row("oyster", [
    [-43, -4, -11],
    [-28, 5, 13],
    [4, -4, -8],
    [50, 4, 14],
    [14, 7, -6],
  ]);
  export const peppers = row("pepper", [
    [-46, 7, 12],
    [-3, -10, -9],
    [30, -1, 8],
    [62, 0, -12],
  ]);
  export const edible = [...chicken, ...mushrooms, ...peppers];
  export type Piece = (typeof edible)[number];
  export const tint = (a: number, b: number, c: number, p: number) =>
    `rgb(${mix(a, 246, p)} ${mix(b, 232, p)} ${mix(c, 201, p)})`;
</script>

{#snippet grass(bruised: number, trimmed = true)}
  {#if trimmed}<svg
      x="-73"
      y="-12"
      width="150"
      height="24"
      viewBox="-73 -12 150 24"
      overflow="hidden">{@render stalk(bruised)}</svg
    >
  {:else}{@render stalk(bruised)}{/if}
{/snippet}
{#snippet pepper(bruised: number)}
  <g transform="scale({1 + 0.045 * bruised} {1 + 0.18 * bruised})"
    >{@render chilli()}
    <path
      d="m-11 -3 2 2 6 -1 4 2m4 -2 5 1"
      stroke="#e8a174"
      fill="none"
      opacity={bruised}
      stroke-width="1.25"
    />
  </g>
{/snippet}
{#snippet halfLeaf(side: number)}
  <svg
    x={side < 0 ? -33 : 0}
    y="-13"
    width="33"
    height="26"
    viewBox="{side < 0 ? -33 : 0} -13 33 26"
    overflow="hidden">{@render limeLeaf()}</svg
  >
{/snippet}
{#snippet oyster()}
  <!-- Broad overlapping fan scallops, with gills running into the offset stalk. -->
  <path
    d="M4 23 Q7 15 3 8 Q-1 4 -14 2 Q-32 -2 -39 -16 Q-42 -24 -34 -27 Q-26 -34 -20 -30 Q-12 -37 -4 -32 Q4 -37 12 -30 Q21 -30 24 -24 Q35 -24 36 -16 Q36 -7 27 -3 Q13 4 13 13 L17 21 Q15 27 4 23Z"
    fill="#e6d9bb"
    stroke="#887258"
    stroke-width="1.8"
  />
  <path
    d="M-39 -16 Q-42 -24 -34 -27 Q-26 -34 -20 -30 Q-12 -37 -4 -32 Q4 -37 12 -30 Q21 -30 24 -24 Q35 -24 36 -16 Q25 -18 15 -14 Q4 -20 -8 -15 Q-22 -20 -39 -16Z"
    fill="#b79b87"
    stroke="#877060"
    stroke-width="1.2"
  />
  <path
    d="M-34 -14 Q-20 -7 -8 -4 T8 12 M-25 -15 Q-17 -10 -3 -5 T9 13 M-16 -14 Q2 -7 8 7 M-6 -13 Q6 -7 9 2 M5 -15 Q10 -9 10 -3 M15 -13 Q12 -10 12 -5 M28 -14 Q21 -9 16 -7 M9 13 l2 8"
    stroke="#b59d7e"
    stroke-width="1.3"
    fill="none"
  />
  <path
    d="M-31 -24 q4 -4 9 -3 m8 -1 q5 -2 8 -1 m6 2 5 1"
    fill="none"
    stroke="#d7c1aa"
    stroke-width="2.2"
  />
{/snippet}
{#snippet paste()}
  <path
    d="M-12 1q-2 -4 3 -6 3 -4 7 -2 4 -3 7 1 4 -1 6 4 2 5 -9 6 -13 2 -14 -3Z"
    fill="#debb89"
    stroke="#ad895c"
    stroke-width="1.1"
  /><path
    d="m-8 -1 4 -2 2 1m3 -3 3 1m-6 4 3 -1"
    fill="none"
    stroke="#f6e1ab"
    stroke-width="1.45"
  />
{/snippet}
{#snippet bite(kind: Kind, i: number, cook = 1)}
  {#if kind === "grass"}<g transform="scale(.60 .57)"
      ><svg
        x="-22"
        y="-12"
        width="44"
        height="24"
        viewBox="-24 -12 44 24"
        overflow="hidden">{@render stalk(1)}</svg
      ><ellipse
        cx="-22"
        cy="-.5"
        rx="1.9"
        ry="5"
        fill="#e9dfb1"
        stroke="#99a16b"
        stroke-width="1"
      /></g
    >
  {:else if kind === "leaf"}<g
      transform="scale(.44 .5) translate({i % 2 ? -14 : 15} 0)"
      >{@render halfLeaf(i % 2 ? 1 : -1)}</g
    >
  {:else if kind === "root"}<g transform="scale(.34 .43)">{@render paste()}</g>
  {:else if kind === "pepper"}<g transform="scale(.41 .65)"
      >{@render pepper(1)}</g
    >
  {:else if kind === "thigh"}
    <g transform="scale({i === 4 ? 1.19 : 1} {i === 4 ? 1.19 : 1})"
      ><path
        d="M-12 1q2 -5 7 -5l5 1 7 -3q5 0 6 3 -1 3 -7 5l-8 2q-8 1 -10 -3Z"
        fill={`rgb(${mix(219, 252, cook)} ${mix(153, 240, cook)} ${mix(148, 222, cook)})`}
        stroke={cook > 0.65 ? "#ac8c74" : "#a66f67"}
        stroke-width="1.25"
      /><path
        d="m-8 0 4 -1 4 1 7 -3"
        fill="none"
        stroke={cook > 0.6 ? "#d9bfa9" : "#f4c8bb"}
        stroke-width="1.35"
      /></g
    >
  {:else}
    <g transform="scale(1 {1 - 0.23 * cook})"
      ><path
        d="M-9 -4q1 -4 5 -3 3 -3 6 -.5 5 -1 8 4 -1 4 -5 5l-1 4 -4 1q-1 -5 -5 -6 -5 -1 -4 -4Z"
        fill={cook > 0.5 ? "#cebb9d" : "#e6d9bb"}
        stroke="#907b64"
        stroke-width="1.15"
      /><path
        d="M-9 -4q1 -4 5 -3 3 -3 6 -.5 5 -1 8 4l-7 -.5 -5 -.5 -7 1Z"
        fill="#b69b87"
        stroke="none"
      /><path
        d="m-6 -2 5 3 3 3m-4 -6 4 3m2 -3 -1 3"
        fill="none"
        stroke="#ab9276"
        stroke-width="1"
      /></g
    >
  {/if}
{/snippet}
