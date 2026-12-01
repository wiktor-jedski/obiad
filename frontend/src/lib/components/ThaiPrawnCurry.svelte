<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './ThaiPrawnCurryPrep.svelte';
  import WarmOil from './LasagneHob.svelte';
  import Hob from './ThaiPrawnCurryHob.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493c32" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}<Prep {progress} />
  {:else if step === 2}<WarmOil step={3} {progress} />
  {:else if step >= 3 && step <= 9}<Hob {step} {progress} />{/if}
</g>
