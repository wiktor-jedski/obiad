<svelte:options namespace="svg" />

<script lang="ts">
  import RedOnions from './TandooriChickenPrep.svelte';
  import MeasuredOil from './RiceWithMincedMeatAndBroccoli.svelte';
  import KalePrep from './SukumaWikiPrep.svelte';
  import Hob from './SukumaWikiHob.svelte';
  import Serve from './SukumaWikiServe.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#41382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    <g class="onion-dice"><RedOnions step={2} {progress} /></g>
  {:else if step === 2 || step === 3}
    <KalePrep {step} {progress} />
  {:else if step === 4}
    <MeasuredOil step={11} {progress} />
  {:else if step >= 5 && step <= 9}
    <Hob {step} {progress} />
  {:else if step === 10}
    <Serve {progress} />
  {/if}
</g>

<style>
  /* Adjacent clips show the same bulb until the blade arrives. Overlap their
     antialiased edges so that the intact onion does not show a premature grid. */
  .onion-dice :global(clipPath rect) {
    transform-box: fill-box;
    transform-origin: center;
    transform: scale(1.16);
  }
</style>
