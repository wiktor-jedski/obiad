<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { cube } from "./ChickenCouscousFood.svelte";
  import { bite } from "./TofuStirFryFood.svelte";
  export { openChilli, slice, leaf, root, paste, sauce, chickenBite };
  export const gingerOutline =
    "M-26 5 Q-32 0 -29 -9 Q-27 -16 -19 -13 L-11 -9 Q-7 -10 -6 -16 Q-4 -21 2 -19 Q8 -18 6 -12 L4 -7 Q14 -6 21 -10 Q29 -12 30 -5 Q32 1 24 6 Q17 11 7 9 L-1 7 Q-5 9 -9 13 Q-15 18 -20 11Z";
  export const chicken = [
    [102, 105],
    [129, 101],
    [156, 102],
    [182, 106],
    [206, 110],
    [79, 118],
    [112, 118],
    [144, 114],
    [175, 119],
    [209, 126],
    [92, 130],
    [123, 134],
    [146, 128],
    [171, 134],
    [193, 139],
  ].map(([x, y], i) => ({
    x,
    y,
    i,
    angle: ((i * 31) % 65) - 32,
    k: i === 13 ? 1.32 : 0.9 + 0.07 * (i % 3),
  }));
  export const greens = sites(22),
    topping = sites(10),
    red = sites(10);
  const flecks = sites(38);
  export const finishedColor = "#c38b54";
</script>

{#snippet openChilli()}
  <!-- The seedless cut face exposed by ChiliConCarnePrep. -->
  <path
    d="M-48 1 Q-54 -6 -47 -10 Q-40 -13 -24 -8 Q-8 -3 6 -1 Q27 3 46 -5 Q39 4 25 7 Q2 13 -19 8 Q-37 3 -48 1Z"
    fill="#d65136"
    stroke="#943e31"
    stroke-width="1.6"
  />
  <path
    d="M-47 -4 Q-47 -10 -37 -8 Q-19 -3 1 1 Q25 6 40 -2 Q28 7 11 8 Q-10 9 -30 2 Q-43 0 -47 -4Z"
    fill="#ef996d"
    stroke="#d76c4c"
    stroke-width="1"
  />
{/snippet}
{#snippet slice()}{@render bite("chilli")}{/snippet}
{#snippet leaf(wilt = 0)}
  <g
    transform="scale({1 - 0.18 * wilt} {1 - 0.38 * wilt})"
    stroke-width="1.05"
    stroke="#41683a"
    fill={wilt ? "#647e42" : "#60964f"}
  >
    <path
      d="M-1 5 Q-5 6 -6 2 Q-11 0 -8 -3 Q-12 -7 -8 -8 Q-5 -9 -3 -5 Q-5 -12 -1 -12 Q2 -13 3 -8 Q7 -11 9 -8 Q11 -5 7 -2 Q13 -3 11 1 Q8 6 3 5 L-2 9Z"
    />
    <path
      d="M-2 8 Q2 2 3 -6 M0 4 L-5 -3 M2 2 L7 -1"
      stroke={wilt ? "#99a567" : "#acd383"}
      fill="none"
    />
  </g>
{/snippet}
{#snippet root()}
  <path
    d={gingerOutline}
    fill="#c79b61"
    stroke="#835d3c"
    stroke-width="1.5"
  /><path
    d="M-28 -8 Q-22 -13 -18 -5 Q-15 1 -21 5 Q-29 6 -29 0Z"
    fill="#f1d891"
    stroke="#ae8349"
    stroke-width="1.1"
  />
  <path
    d="M-14 -7 q4 2 4 6 M-10 7 l-2 3 M1 -10 l3 2 M15 -4 q2 2 2 4 M20 4 l4 -2"
    fill="none"
    stroke="#a77b46"
    stroke-width="1.4"
  />
{/snippet}
{#snippet paste()}
  <path
    d="M-25 3 Q-26 -1 -20 -3 Q-18 -9 -11 -7 Q-8 -13 -1 -10 Q5 -14 10 -8 Q17 -8 19 -3 Q26 -2 25 3 Q23 8 2 9 Q-19 10 -25 3Z"
    fill="#9c623b"
    stroke="#75492c"
    stroke-width="1.25"
  />
  {#each flecks as s (s.i)}<path
      d="M-1.6 .8 L-.3 -1.7 2 -.7 1.8 .8Z"
      transform="translate({22 * s.x} {7 * s.y - 1}) rotate({s.angle})"
      fill={["#cb5434", "#637f43", "#dbc28b", "#803b29"][s.i % 4]}
      stroke="none"
    />{/each}
{/snippet}
{#snippet sauce(amount: number, cream: number, thick: number)}
  {#if amount > 0}
    <g
      transform="scale({Math.sqrt(amount) * (1 - 0.035 * thick)} {Math.sqrt(
        amount,
      ) *
        (1 - 0.09 * thick)})"
    >
      <ellipse
        rx="94"
        ry="29"
        fill={`rgb(${177 + 33 * cream - 15 * thick} ${110 + 50 * cream - 21 * thick} ${48 + 62 * cream - 26 * thick})`}
        stroke="#ab7949"
        stroke-width="1.2"
      />
      {#each flecks as s (s.i)}<path
          d="m-1.5 .4 1.2 -1.1 2 .6 -1 .9Z"
          transform="translate({87 * s.x} {24 * s.y}) rotate({s.angle})"
          fill={s.i % 3 ? "#93623c" : "#76804b"}
          stroke="none"
          opacity=".77"
        />{/each}
      <path
        d="M-82 -3 q4 -4 13 -6 M33 20 q13 -1 19 -4 M-30 20 q7 2 14 2"
        fill="none"
        stroke="#f2cb8a"
        stroke-width={1 + 1.6 * thick}
      />
    </g>
  {/if}
{/snippet}
{#snippet chickenBite(cook: number, coat: number)}{@render cube(
    cook,
    0.42 * coat,
  )}{/snippet}
