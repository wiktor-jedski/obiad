<svelte:options namespace="svg" />

<script lang="ts">
  import Rice from './CurryRiceWithChickenRice.svelte';
  import Prep from './CurryRiceWithChickenPrep.svelte';
  import Hob from './CurryRiceWithChickenHob.svelte';
  import Finish from './CurryRiceWithChickenFinish.svelte';
  let {step, progress}: {step:number;progress:number} = $props();
</script>

<g stroke="#41382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2}<Rice {step} {progress} />
  {:else if step===3 || step===4 || (step>=9 && step<=13)}<Prep {step} {progress} />
  {:else if (step>=5 && step<=7) || (step>=14 && step<=16)}<Hob {step} {progress} />
  {:else if step===8 || step===17 || step===18}<Finish {step} {progress} />
  {/if}
</g>
