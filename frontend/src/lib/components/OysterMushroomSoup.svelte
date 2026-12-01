<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './OysterMushroomSoupPrep.svelte';
  import Hob from './OysterMushroomSoupHob.svelte';
  import Finish from './OysterMushroomSoupFinish.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493c33" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Prep {step} {progress}/>
  {:else if step>=4 && step<=9}<Hob {step} {progress}/>
  {:else if step>=10 && step<=12}<Finish {step} {progress}/>{/if}
</g>
