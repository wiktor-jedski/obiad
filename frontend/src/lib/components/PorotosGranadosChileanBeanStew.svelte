<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './PorotosGranadosChileanBeanStewPrep.svelte';
  import Hob from './PorotosGranadosChileanBeanStewHob.svelte';
  import SoupPot from './SoupPot.svelte';
  let {step, progress}: {step: number; progress: number} = $props();
</script>

<g stroke="#49392c" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if (step >= 1 && step <= 4) || step === 10}<Prep {step} {progress} />
  {:else if step === 5}<SoupPot step={4} {progress} />
  {:else if (step >= 6 && step <= 9) || (step >= 11 && step <= 13)}<Hob {step} {progress} />{/if}
</g>
