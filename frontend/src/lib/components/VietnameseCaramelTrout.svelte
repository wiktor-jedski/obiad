<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './VietnameseCaramelTroutPrep.svelte';
  import Hob from './VietnameseCaramelTroutHob.svelte';
  import Serve from './VietnameseCaramelTroutServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#41382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2}<Prep {step} {progress}/>
  {:else if step>=3 && step<=10}<Hob {step} {progress}/>
  {:else if step===11}<Serve {progress}/>{/if}
</g>
