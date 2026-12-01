<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './SpanishRicePrawnOnePotPrep.svelte';
  import Pan from './SpanishRicePrawnOnePotPan.svelte';
  import PaellaPrep from './PaellaPrep.svelte';
  import BeefStewPrep from './BeefStewPrep.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#49392f" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 3}<Prep {step} {progress} />
  {:else if step === 4}<PaellaPrep step={6} {progress} />
  {:else if step === 5}
    <g class="kettle"><BeefStewPrep step={7} {progress} /></g>
  {:else if step >= 6 && step <= 11}<Pan {step} {progress} />{/if}
</g>

<style>
  /* The kettle scene's original recipe measures a different volume. */
  .kettle :global(text) { display: none; }
</style>
