<svelte:options namespace="svg" />
<script lang="ts">
  import Onion from './RibollitaPrep.svelte';
  import Prep from './RosemaryBraisedRedCabbageWithKabanosPrep.svelte';
  import Hob from './RosemaryBraisedRedCabbageWithKabanosHob.svelte';
  import Serve from './RosemaryBraisedRedCabbageWithKabanosServe.svelte';
  let {step, progress}: {step:number; progress:number} = $props();
</script>

<g stroke="#49392f" stroke-width="1.85" stroke-linejoin="round" stroke-linecap="round">
  {#if step===1 || (step>=3 && step<=5)}<Prep {step} {progress}/>
  {:else if step===2}<Onion step={11} {progress}/>
  {:else if step>=6 && step<=10}<Hob {step} {progress}/>
  {:else if step===11}<Serve {progress}/>{/if}
</g>
