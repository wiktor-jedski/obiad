<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './PilchardPuttanescaPrep.svelte';
  import Pan from './PilchardPuttanescaPan.svelte';
  import Finish from './PilchardPuttanescaFinish.svelte';
  import Garlic from './FalafelPitaPrep.svelte';
  import Pasta from './SpaghettiAllaPuttanescaPasta.svelte';
  import HeatOil from './FavaFrittata.svelte';
  import { boilingPot } from './PilchardPuttanescaFood.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1 || step === 2 || step === 4}<Prep {step} {progress} />
  {:else if step === 3}<Garlic step={4} {progress} />
  {:else if step === 5 || step === 13}<Pasta step={step === 5 ? 10 : 12} {progress} />
  {:else if step === 6}
    <g transform="translate(73 67) scale(.66) translate(-160 -112)">{@render boilingPot(progress)}</g>
    <HeatOil step={9} {progress} />
  {:else if step >= 7 && step <= 11}<Pan {step} {progress} />
  {:else if step === 12 || step === 14 || step === 15}<Finish {step} {progress} />{/if}
</g>
