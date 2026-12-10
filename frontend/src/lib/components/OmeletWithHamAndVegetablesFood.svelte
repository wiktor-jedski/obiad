<svelte:options namespace="svg" />

<script module lang="ts">
  import { eggs } from "./FavaFood.svelte";
  import { hamSlice } from "./BeefWellingtonFood.svelte";
  import { disc } from "./FalafelPitaFood.svelte";

  export { tomatoRound, eggSheet, seasoning, layer };
  export const flecks = Array.from({ length: 33 }, (_, i) => {
    const a = i * 2.39996,
      r = Math.sqrt((i + 0.5) / 33);
    return { i, x: r * Math.cos(a), y: r * Math.sin(a) };
  });
  // All of the toppings fit on the near half; keep their positions through the fold.
  export const layers = [
    [-31, 12, -3],
    [30, 12, 4],
    [-59, 9, -6],
    [-22, 16, 5],
    [18, 15, -3],
    [55, 9, 8],
    [-62, 12, 8],
    [-37, 17, -8],
    [-3, 21, 0],
    [32, 18, 8],
    [62, 10, -5],
    [-1, 13, 1],
  ];
</script>

{#snippet tomatoRound()}
  <ellipse
    cy="1.7"
    rx="17"
    ry="15.4"
    fill="#d16a51"
    stroke="#af5745"
    stroke-width="1.4"
  />
  <ellipse
    rx="17"
    ry="15.4"
    fill="#f59777"
    stroke="#c55f46"
    stroke-width="1.3"
  />
  {#each [0, 120, 240] as angle (angle)}
    <g transform="rotate({angle})">
      <path
        d="M1 -4 Q2 -11 8 -10 Q13 -9 13 -4 Q14 1 11 3 Q7 2 4 0Z"
        fill="#cc624c"
        stroke="none"
      />
      <path
        d="M5 -6 l1 -.8 M9 -4 l1 .3 M8 -1 l.5 .6"
        fill="none"
        stroke="#f9cc7c"
        stroke-width="1.8"
      />
    </g>
  {/each}
  <path d="M-3 -2 Q0 -5 3 -2 L2 2 -1 3Z" fill="#ffd2a2" stroke="none" />
{/snippet}

{#snippet seasoning(i: number)}
  {#if i % 3 === 2}
    <path
      d="M-2 .5 Q-.8 -2.2 2.7 -1.5 Q1.6 .8 -1.5 1.6Z"
      fill="#69804b"
      stroke="none"
    />
  {:else if i % 3 === 1}
    <path
      d="M-1.3 -.5 L.4 -1.4 1.6 -.2 .8 1.1 -1 1Z"
      fill="#524333"
      stroke="none"
    />
  {:else}
    <path
      d="M-1.7 .1 l1.6 -1.2 1.2 .9 -1 1.1Z"
      fill={i % 2 ? "#f5edd3" : "#82905a"}
      stroke="none"
    />
  {/if}
{/snippet}

{#snippet eggSheet(set: number, toast: number)}
  {@render eggs(1, set, toast)}
  {#each flecks as f (f.i)}
    <g
      transform="translate({83 * f.x} {24 * f.y}) rotate({f.i * 41}) scale(.79)"
      >{@render seasoning(f.i)}</g
    >
  {/each}
  <g fill="#a96b2c" stroke="none" opacity={toast * 0.82}>
    <path
      d="M-71 6 q7 -5 14 -2 l8 1 q2 3 -8 3 l-5 -1 -6 2Z M11 -17 q4 -4 9 -2 l12 1 q2 2 -5 3 h-9Z M43 8 q6 -5 13 -3 l5 1 -4 3 -7 1Z M-21 17 q6 -3 13 -2 l5 1 -4 2 -9 1Z"
    />
  </g>
{/snippet}

{#snippet layer(i: number)}
  {#if i < 2}
    <g transform="scale(1.38 .44)">{@render hamSlice()}</g>
  {:else if i < 6}
    <g transform="scale(1.03 .51)">{@render tomatoRound()}</g>
  {:else if i < 11}
    <g transform="scale(.78 .34)">{@render disc(true)}</g>
  {:else}
    <path
      d="M-43 -6 L33 -10 46 3 35 6 33 11 -36 9Z"
      fill="#efbc59"
      stroke="#bd924b"
      stroke-width="1.35"
    />
    <path
      d="M-43 -8 L33 -12 44 2 33 5 31 8 -36 7Z"
      fill="#ffe69a"
      stroke="#cfa455"
      stroke-width="1.2"
    />
    <path
      d="M33 5 30 1 43 2 M-33 -5 l21 -.8"
      stroke="#eac66d"
      fill="none"
      stroke-width="1.4"
    />
  {/if}
{/snippet}
