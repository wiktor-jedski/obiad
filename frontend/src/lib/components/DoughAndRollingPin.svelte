<svelte:options namespace="svg" />

<script module lang="ts">
  import { doughColor } from "./PierogiFood.svelte";
  /** Unyeasted dough at the local origin, with optional pressing and folding. */
  export { dough };
  /** Horizontal rolling pin centered on the local origin. */
  export { roller };
</script>

{#snippet dough(rough: number, press = 0, fold = 0)}
  <g transform="scale({1 + 0.13 * press} {1 - 0.23 * press})">
    <path
      d="M-48 5 C-53 {-10 - 5 * fold} {-39 + 8 * fold} {-27 -
        12 * fold} -22 {-29 - 3 * fold} Q-10 {-33 +
        4 *
          rough} 0 -31 Q19 -33 32 -22 C43 -16 51 -3 47 7 C43 16 19 19 -4 18 C-23 18 -44 16 -48 5Z"
      fill={doughColor}
    />
    <path
      d="M-29 -14 Q-18 -26 -4 -24 M22 11 q12 -2 17 -8"
      fill="none"
      stroke="#fff0c9"
      stroke-width="2.3"
    />
    <g fill="none" stroke="#bda076" stroke-width="1.8" opacity={rough}>
      <path d="M-35 -8 q8 1 11 -7 l9 2 M-9 5 l10 -8 12 1 M17 -17 l3 5 7 -1" />
    </g>
    {#if fold > 0}<path
        d="M-46 2 Q{-38 + 13 * fold} {-25 - 16 * fold} {-21 + 33 * fold} {-25 +
          18 * fold} Q{-13 + 29 * fold} {-21 + 20 * fold} {-22 +
          21 * fold} {-13 + 18 * fold} Q-29 1 -46 2Z"
        fill="#f7e5c4"
        stroke="#ba9b71"
        opacity={fold}
      />{/if}
  </g>
{/snippet}

{#snippet roller()}
  <path
    d="M-70 -4 H-93 Q-99 -4 -99 1 Q-99 6 -93 6 H-70 M70 -4 H93 Q100 -4 100 1 Q100 6 93 6 H70"
    fill="#ab754c"
  />
  <rect x="-73" y="-12" width="146" height="25" rx="8" fill="#cc9862" />
  <path
    d="M-61 -6 q31 -2 53 -1 m19 0 h47"
    fill="none"
    stroke="#e9bc85"
    stroke-width="3"
  />
  <path
    d="M-67 -6 q-3 8 0 15 M67 -6 q3 8 0 15"
    fill="none"
    stroke="#af7f51"
    stroke-width="1.6"
  />
{/snippet}
