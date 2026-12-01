<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './FrenchOnionSoupPrep.svelte';
  import Hob from './FrenchOnionSoupHob.svelte';
  import GrateCheese from './GrilledCornWithGarlicMayoGratedCheesePrep.svelte';
  import Finish from './FrenchOnionSoupFinish.svelte';
  let {step, progress}: {step: number; progress: number} = $props();
</script>

<g stroke="#493a2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}<Prep {progress}/>
  {:else if step >= 2 && step <= 8}<Hob {step} {progress}/>
  {:else if step === 9}<GrateCheese step={4} {progress}/>
  {:else if step >= 10 && step <= 14}<Finish {step} {progress}/>{/if}
</g>
