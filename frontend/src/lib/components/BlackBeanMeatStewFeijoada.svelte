<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './BlackBeanMeatStewFeijoadaPrep.svelte';
  import Hob from './BlackBeanMeatStewFeijoadaHob.svelte';
  import Finish from './BlackBeanMeatStewFeijoadaFinish.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493b33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=5}<Prep {step} {progress} />
  {:else if step>=6 && step<=13}<Hob {step} {progress} />
  {:else if step>=14 && step<=17}<Finish {step} {progress} />{/if}
</g>
