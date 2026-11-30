<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './PotatoAndCarrotPancakesPrep.svelte';
  import Batter from './PotatoAndCarrotPancakesBatter.svelte';
  import Frying from './PotatoAndCarrotPancakesFrying.svelte';

  let {step, progress}: {step: number; progress: number} = $props();
</script>

<g stroke="#37372d" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 7}<Prep {step} {progress} />
  {:else if step === 8 || step === 9}<Batter {step} {progress} />
  {:else if step >= 10 && step <= 15}<Frying {step} {progress} />{/if}
</g>
