<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './FishInGreekStylePrep.svelte';
  import Sauce from './FishInGreekStyleSauce.svelte';
  import Fish from './FishInGreekStyleFish.svelte';
  import Serving from './FishInGreekStyleServing.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#423c32" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1 || (step >= 19 && step <= 21)}<Serving {step} {progress} />
  {:else if step >= 2 && step <= 6}<Prep {step} {progress} />
  {:else if step >= 7 && step <= 13}<Sauce {step} {progress} />
  {:else if step >= 14 && step <= 18}<Fish {step} {progress} />{/if}
</g>
