<svelte:options namespace="svg" />

<script module lang="ts">
  import { cube } from "./RoastedPumpkinWithFetaFood.svelte";
  import { measuringCup } from "./CarbonaraFood.svelte";
  import { bowl } from "./ZucchiniKitchen.svelte";
  export { flesh, skin, chunk, bowlful, reserve, liquid };
  export const milk = "#fff4dc",
    stock = "#ceab68",
    broth = "#d89050",
    puree = "#e99039";
  export const edges = [-80, -54, -25, 1, 29, 53, 80];
  export const chunks = Array.from({ length: 12 }, (_, i) => {
    const col = i % 6,
      row = Math.floor(i / 6);
    return {
      i,
      col,
      row,
      left: edges[col],
      right: edges[col + 1],
      x: (edges[col] + edges[col + 1]) / 2 + (col - 2.5) * 7,
      y: row ? 17 : -15,
      tx: (col - 2.5) * 31 + (row ? 4 : -3),
      ty: (row ? 14 : -12) + (i % 3) * 2 - 2,
      sx: (col - 2.5) * 22 + (row ? 5 : -4),
      sy: (row ? 6 : -7) + (i % 3) * 1.6 - 1.6,
      a: ((i * 17) % 37) - 18,
    };
  });
</script>

<!-- A broad wedge of a ribbed pumpkin, with the hollow seed cavity on its upper face. -->
{#snippet flesh()}
  <path
    d="M-77 -12 Q-76 -24 -65 -30 Q-60 -34 -53 -31 C-29 -14 22 -13 50 -30 L64 -39 Q77 -35 78 -22 C74 7 52 24 28 30 Q12 36 -1 32 Q-21 34 -35 25 Q-54 21 -62 9 Q-74 4 -77 -12Z"
    fill="#f5a640"
    stroke="#b9642b"
  />
  <path
    d="M-77 -12 Q-73 -26 -62 -31 Q-58 -34 -52 -30 C-26 -13 23 -15 51 -31 L64 -39 Q72 -36 78 -22 C42 3 -14 13 -58 -4Z"
    fill="#ffbc51"
    stroke="#df8c33"
  />
  <path
    d="M-55 -25 Q-13 -2 39 -22 Q16 -6 -8 -7 Q-36 -9 -55 -25Z"
    fill="#df8630"
    stroke="none"
  />
  <path
    d="M-61 -24 q8 8 15 9 M-37 -14 q16 7 30 7 M10 -9 q12 -2 20 -7 M44 -21 l12 -8 M-62 -1 q9 10 19 13 M26 23 q17 -3 25 -11"
    fill="none"
    stroke="#ffd272"
    stroke-width="2.3"
  />
{/snippet}
{#snippet skin()}
  <path
    d="M-77 -12 C-35 8 26 10 78 -22 C74 7 52 24 28 30 Q12 36 -1 32 Q-21 34 -35 25 Q-54 21 -62 9 Q-74 4 -77 -12Z"
    fill="#c7582b"
    stroke="#934625"
  />
  <g fill="none"
    ><path
      d="M-63 -6q3 10 8 17 M-45 -.6q3 13 13 23 M-18 2q2 17 10 28 M12 2q2 14 -3 29 M39 -4q-1 16 -11 31 M63 -14q-1 12 -9 23"
      stroke="#e78236"
      stroke-width="4.6"
    /><path
      d="M-56 -4q5 14 12 20 M-30 1q2 13 11 26 M0 4q2 13 -1 25 M28 -2q-1 20 -10 30 M54 -10q-2 16 -10 26"
      stroke="#a94927"
      stroke-width="1.7"
    /></g
  >
{/snippet}
{#snippet chunk(i: number, roast = 0, dressed = 0)}
  <g transform="scale({1 + (i % 3) * 0.1} {0.93 + (i % 4) * 0.06})"
    >{@render cube(roast)}
    <path
      d="m-6 -3 4 -2.3 2 .3"
      stroke="#ffe49a"
      stroke-width="1.6"
      fill="none"
      opacity={dressed}
    />
    <path
      d="m-3 -1.6 .8 -.7 m6.5 2 .9 .2"
      stroke="#564432"
      stroke-width="1.1"
      opacity={dressed}
    />
  </g>
{/snippet}
{#snippet liquid(level: number, color: string)}
  {#if level > 0}<g
      transform="translate(0 {2 * (1 - level)}) scale({Math.sqrt(level)})"
    >
      <ellipse rx="76.5" ry="18.7" fill={color} stroke="none" />
      <path
        d="M-63 -3q7 -5 19 -6 m21 -5 q7 -1 14 -.6 M34 12q14 -2 21 -5"
        fill="none"
        stroke="#f8ce89"
        stroke-width="1.65"
        opacity=".8"
      />
    </g>{/if}
{/snippet}
{#snippet bowlful(level: number)}
  {@render bowl()}
  <g transform="scale(.839 .74)">{@render liquid(level, puree)}</g>
{/snippet}
{#snippet reserve(level: number)}
  {@render measuringCup(level, milk)}
{/snippet}
