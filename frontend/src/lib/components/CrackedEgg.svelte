<svelte:options namespace="svg" />

<script module lang="ts">
  import { ease } from "./ZucchiniKitchen.svelte";
  /** Show the white and yolk separately from the opening, retreating eggshell. */
  export { eggContents, shells };
</script>

{#snippet eggContents()}
  <path
    d="M-20 3 Q-22 -4 -13 -8 Q-5 -14 4 -9 Q9 -6 16 -6 Q27 -6 24 1 Q22 8 10 8 Q2 13 -8 8 Q-17 10 -20 3Z"
    fill="#ede5ab"
    stroke="#b3ad79"
    stroke-width="1.5"
  />
  <ellipse
    cy="-2"
    rx="9"
    ry="7.5"
    fill="#efac38"
    stroke="#b38538"
    stroke-width="1.3"
  />
  <path d="M-5 -4 q1 -2 4 -2" fill="none" stroke="#ffe496" stroke-width="2.1" />
{/snippet}

{#snippet shells(progress: number)}
  {@const open = ease(progress, 0.17, 0.43)}
  {@const exit = ease(progress, 0.63, 0.93)}
  <g transform="translate(179 {58 - 54 * exit})" opacity={1 - exit}>
    <g transform="translate({-16 * open - 21 * exit} 0) rotate({22 * open})">
      <path
        d="M0 -18 C-8 -20 -20 -9 -19 4 Q-19 17 0 18 L3 12 L-2 7 L2 0 L-2 -6 L1 -11Z"
        fill="#ce966c"
      />
      <path
        d="M-12 -3 q0 -6 6 -9"
        fill="none"
        stroke="#f0cda1"
        stroke-width="2.5"
      />
    </g>
    <g transform="translate({16 * open + 21 * exit} 0) rotate({-22 * open})">
      <path
        d="M0 -18 C9 -17 21 -5 19 7 Q17 17 0 18 L3 12 L-2 7 L2 0 L-2 -6 L1 -11Z"
        fill="#e3ac82"
      />
    </g>
  </g>
{/snippet}
