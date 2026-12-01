<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './KidneyBeanCurryPrep.svelte';
  import Pan from './KidneyBeanCurryPan.svelte';
  import Serve from './KidneyBeanCurryServe.svelte';
  import MeasuredOil from './RiceWithMincedMeatAndBroccoli.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#41382d" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 3}<Prep {step} {progress} />
  {:else if step === 4}<MeasuredOil step={7} {progress} />
  {:else if step >= 5 && step <= 11}<Pan {step} {progress} />
  {:else if step === 12}<Serve {progress} />{/if}
</g>
