<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "@animation-tools/ChefKnife.svelte";
  import { board } from "@animation-tools/ZucchiniKitchen.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
</script>

{#if step === 1}
  <text x="20" y="30">180°C</text>
  {@render board()}
  {#if progress < 0.25}
    <g data-layout="skew" transform="translate(134 94) skewX(35)">
      <ChefKnife />
    </g>
  {:else if progress < 0.5}
    <g data-layout="small">
      <ChefKnife transform="translate(134 94) scale(.25)" />
    </g>
  {:else if progress < 0.75}
    <clipPath id="crop"><rect width="160" height="200" /></clipPath>
    <g data-layout="hidden" clip-path="url(#crop)">
      <ChefKnife transform="translate(134 94)" />
    </g>
  {:else}
    <g
      data-layout="landing"
      data-geometry="piece"
      data-phase="rest"
      transform="translate(150 115) scale(1 .4)"
    >
      <circle r="24" fill="orange" />
    </g>
  {/if}
{:else if step === 2}
  <text x="20" y="30">Gas mark 4</text>
  <text x="20" y="60">5′</text>
  <text x="90" y="60">7–10'</text>
  <text x="20" y="90">{progress < 0.5 ? "0:00 h" : "1:29 h"}</text>
  <text x="20" y="120">{progress < 0.5 ? "78°C" : "188°C"}</text>
{:else}
  {@render board()}
  <g
    data-layout="reflected"
    transform="translate(160 66) rotate(18) scale(-1 1)"
  >
    <ChefKnife />
  </g>
  {@const turning = progress > 0.4 && progress < 0.6}
  <ellipse data-geometry="bowl" cx="158" cy="130" rx="70" ry="15" />
  <g
    data-geometry="piece"
    data-phase={turning ? "turn" : "rest"}
    transform="translate(158 132) scale(1 {turning ? 0.25 : 1})"
  >
    <circle r="18" fill="orange" />
  </g>
  <rect x="130" y="142" width="56" height="14" fill="teal" />
  <line
    x1="50"
    y1="50"
    x2="50"
    y2="35"
    stroke="black"
    transform="rotate({360 * progress} 50 50)"
  />
  <text x="75" y="50">5 min</text>
  <text x="75" y="80">180°C</text>
  <g opacity="0"><text x="20" y="110">Gas mark 9 · 8′</text></g>
{/if}
