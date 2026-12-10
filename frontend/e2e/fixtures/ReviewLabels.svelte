<svelte:options namespace="svg" />

<script lang="ts">
  let { step, progress }: { step: number; progress: number } = $props();
</script>

{#if step === 1}
  <text x="20" y="30">180°C</text>
{:else if step === 2}
  <text x="20" y="30">Gas mark 4</text>
  <text x="20" y="60">5′</text>
  <text x="90" y="60">7–10'</text>
  <text x="20" y="90">{progress < 0.5 ? "0:00 h" : "1:29 h"}</text>
  <text x="20" y="120">{progress < 0.5 ? "78°C" : "188°C"}</text>
{:else}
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
