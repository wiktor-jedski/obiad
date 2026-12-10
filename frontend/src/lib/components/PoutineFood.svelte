<svelte:options namespace="svg" />

<script module lang="ts">
  import { plate } from "./PierogiFood.svelte";
  import { towel } from "./RatatouilleFood.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  export { fry, curd, drainPlate, platter };
  export const gravy = "#78412a";
  // Each pair of spoonfuls keeps its identity from the oil through the final platter.
  export const batch = [0, 1];
  export const sticks = [0, 1, 2, 3, 4, 5, 6, 7, 8];
  export const panSites = [
    [-18, -10, -15],
    [8, -13, 6],
    [24, -7, -24],
    [-30, -2, 14],
    [1, 0, -12],
    [25, 3, 12],
    [-22, 8, -20],
    [0, 11, 7],
    [20, 12, -9],
  ];
  export function drainSite(b: number, i: number) {
    return {
      x: 228 + (b - 0.5) * 39 + panSites[i][0] * 0.79,
      y: 145 + panSites[i][1] * 0.83 - 5 * b,
      a: panSites[i][2] + (b ? 12 : -9),
    };
  }
  export const pile = [
    [117, 136, -20],
    [143, 132, 17],
    [180, 132, -24],
    [204, 135, 11],
    [125, 144, 6],
    [159, 141, -15],
    [190, 142, 24],
    [144, 149, 14],
    [177, 151, -7],
    [113, 137, 20],
    [136, 132, -27],
    [161, 128, 21],
    [187, 130, -15],
    [210, 140, -21],
    [149, 141, 8],
    [182, 141, -19],
    [156, 132, -8],
    [166, 130, 25],
  ];
  export const curds = [
    [115, 135, -13, 0.88],
    [136, 126, -24, 1],
    [158, 130, 14, 0.77],
    [185, 127, -18, 1.05],
    [203, 140, 21, 0.85],
    [127, 145, 30, 1.02],
    [153, 144, -11, 0.92],
    [178, 144, 32, 0.98],
    [188, 137, 11, 0.72],
    [166, 123, -26, 0.86],
    [147, 133, 13, 0.83],
  ];
  function tone(a: number[], b: number[], p: number) {
    return `rgb(${Math.round(mix(a[0], b[0], p))} ${Math.round(mix(a[1], b[1], p))} ${Math.round(mix(a[2], b[2], p))})`;
  }
</script>

{#snippet fry(i: number, cooked: number)}
  {@const l = 19 + ((i * 3) % 8)}
  <g stroke-width="1.05" stroke="#976535" stroke-linejoin="round">
    <path
      d="M{-l} -1.6 l3.6 -2.5 Q0 -3.2 {l - 1} -4 l2.2 2.7 L{l -
        2} .9 Q0 .1 {-l} 1Z"
      fill={tone([255, 236, 183], [246, 197, 105], cooked)}
    />
    <path
      d="M{-l} -1.6 Q0 -1.3 {l + 1.2} -1.3 L{l - 1} 3 Q0 3.8 {-l + 0.7} 2.6Z"
      fill={tone([237, 213, 154], [213, 150, 71], cooked)}
    />
    <path
      d="M{-l} -1.6 l3.6 -2.5 1.5 .2 -1.2 5.2 -3.2 1.3Z"
      fill={tone([203, 167, 106], [175, 112, 54], cooked)}
      stroke-width=".6"
    />
    <path
      d="M{-l + 8} -2.6 l{l * 0.59} -.1"
      stroke={tone([255, 246, 209], [255, 224, 153], cooked)}
      stroke-width="1.3"
    />
  </g>
{/snippet}

{#snippet curd(i: number)}
  <g stroke="#a29171" stroke-width="1.2" stroke-linejoin="round">
    <path
      d={i % 3 === 0
        ? "M-8 -2 Q-9 -6 -5 -7 Q-2 -8 0 -5 Q6 -8 8 -4 Q12 1 7 4 Q3 8 0 5 Q-7 7 -8 2Z"
        : i % 3 === 1
          ? "M-9 0 Q-10 -4 -6 -5 Q-5 -9 0 -7 Q2 -4 5 -5 Q11 -4 9 2 Q7 7 3 6 Q1 9 -3 5 Q-8 6 -9 0Z"
          : "M-8 -3 Q-7 -7 -3 -6 Q1 -9 5 -5 L8 -3 Q11 2 6 4 Q3 7 -1 4 Q-8 6 -8 -3Z"}
      fill="#fff7da"
    />
    <path
      d="M-6 2 q3 2 5 .4 q3 4 7 -.6"
      fill="none"
      stroke="#decea7"
      stroke-width="2.1"
    />
    <path
      d="M-5 -3 q1.5 -2.2 3.4 -1.4"
      fill="none"
      stroke="#fffdf1"
      stroke-width="1.8"
    />
  </g>
{/snippet}

{#snippet drainPlate(wet: number)}
  <g transform="translate(228 145)">
    <g transform="scale(1.13 1.37)">{@render plate()}</g>
    <g transform="scale(1.02 1.12)">{@render towel(wet)}</g>
    <path
      d="M-42 -14 l2 -2 3 2 2 -2 3 2 m59 15 2 -2 3 2 2 -2 3 2"
      fill="none"
      stroke="#d5ccad"
      stroke-width="1.05"
    />
  </g>
{/snippet}

{#snippet platter()}
  <g transform="translate(162 144) scale(1.8 1.64)">{@render plate()}</g>
{/snippet}
