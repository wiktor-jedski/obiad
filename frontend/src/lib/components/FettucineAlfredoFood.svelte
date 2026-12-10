<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { shavings } from "./PastaWithMincedMeatAndSpinachFood.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";

  export { nest, cheese, crumb, spatula };
  export const water = "#9fbfba";
  export const sauce = "#f6e8c5";
  export const grated = sites(45);
  export const portions = [-1, 1];
  // Square-ended, broad egg-pasta ribbons. The same two portions travel from pot to bowls.
  const ribbons = [
    "M-29 1 C-35 -7 -12 -15 5 -11 S31 -9 26 -2 S-3 5 -15 1",
    "M30 7 C18 10 -16 8 -24 3 S-2 -10 15 -7 S29 -2 17 2 S-7 4 -12 1",
    "M-36 9 C-28 15 -18 3 -8 0 S21 -6 21 -10 S-5 -14 -18 -9 S-20 -1 -7 0",
    "M-22 8 C-8 9 2 -3 13 -4 S36 -2 28 3 S-3 14 -14 10 S-20 1 -11 -3",
    "M34 10 C20 15 13 3 4 0 S-16 -4 -11 -9 S13 -16 21 -10 S9 -1 0 -3",
    "M-29 -2 C-22 -8 -2 -1 7 3 S26 7 28 2",
  ];
</script>

{#snippet nest(coat = 0, gloss = 0, mirror = false)}
  {@const sheen = coat * Math.max(0, (gloss - 0.67) / 0.33)}
  <g
    transform="scale({mirror ? -1 : 1} 1)"
    fill="none"
    stroke-linecap="butt"
    stroke-linejoin="round"
  >
    {#each ribbons as d, i (d)}
      <path
        {d}
        stroke="hsl({mix(35, 40, coat)} 48% {mix(48, 63, coat)}%)"
        stroke-width="6.4"
      />
      <path
        {d}
        stroke="hsl({mix(43, 45, coat)} {mix(82, 74, coat)}% {mix(
          72 + (i % 3) * 2,
          84 + (i % 3) * 2,
          coat,
        )}%)"
        stroke-width="4.6"
      />
      <path
        {d}
        stroke="#fffdf3"
        stroke-width={1.25 + 1.5 * sheen}
        stroke-dasharray="12 20 4 65"
        opacity={0.22 + 0.77 * gloss}
        transform="translate(0 -.8)"
      />
    {/each}
  </g>
{/snippet}

{#snippet crumb(i: number)}
  {#if i % 8 === 1}<path
      d="m-1.6 0 1.7 -1.6 1.4 1.5 -1 1.3Z"
      fill="#9a6945"
      stroke="none"
    />
  {:else if i % 8 === 5}<ellipse
      rx="1.35"
      ry=".95"
      fill="#44382e"
      stroke="none"
    />
  {:else}{@render shavings(i)}{/if}
{/snippet}

{#snippet cheese(stir = 0, pepper = false)}
  {#each grated as s (s.i)}
    {@const theta = stir * 0.8 * (1 - s.y * 0.4)}
    {@const x = s.x * Math.cos(theta) - s.y * Math.sin(theta)}
    {@const y = s.x * Math.sin(theta) + s.y * Math.cos(theta)}
    {#if pepper || s.i % 8 !== 5}
      <g
        transform="translate({42 * x} {9 * y -
          6 * (1 - x * x)}) rotate({s.angle + stir * 21}) scale(.85)"
        >{@render crumb(s.i)}</g
      >
    {/if}
  {/each}
{/snippet}

{#snippet spatula(x: number, y: number, angle: number)}
  <!-- Broad, flexible solid silicone head (not a slotted frying turner). -->
  <g transform="translate({x} {y}) rotate({angle})" stroke-width="1.7">
    <path
      d="M-2 -11 L-2 -73 Q-2 -78 2 -78 Q6 -78 6 -73 L4 -11Z"
      fill="#c49360"
      stroke="#845e41"
    />
    <path
      d="M-3 -25 Q-9 -24 -10 -18 L-11 0 Q-11 5 -5 5 L7 3 Q12 2 11 -3 L9 -21 Q8 -25 4 -25Z"
      fill="#a86558"
      stroke="#75473f"
    />
    <path d="M-6 -19 L-7 -2 Q-6 1 -2 0" fill="none" stroke="#d49b87" />
  </g>
{/snippet}
