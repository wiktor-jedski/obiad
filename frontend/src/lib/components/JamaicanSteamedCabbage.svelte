<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './JamaicanSteamedCabbagePrep.svelte';
  import Carrots from './JamaicanSteamedCabbageCarrots.svelte';
  import Chopping from './JamaicanSteamedCabbageChopping.svelte';
  import Pan from './JamaicanSteamedCabbagePan.svelte';
  let {step, progress}: {step:number; progress:number} = $props();
</script>

<g stroke="#493e31" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round">
  {#if step === 1 || step === 2 || step === 3 || step === 5}<Prep {step} {progress} />
  {:else if step === 4}<Carrots {progress} />
  {:else if step === 6}<Chopping {progress} />
  {:else if step >= 7 && step <= 11}<Pan {step} {progress} />{/if}
</g>
