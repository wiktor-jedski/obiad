<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './PrawnFennelBisquePrep.svelte';
  import Hob from './PrawnFennelBisqueHob.svelte';
  import Finish from './PrawnFennelBisqueFinish.svelte';
  import Serve from './PrawnFennelBisqueServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#423b31" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===8 || step===16}<Prep {step} {progress}/>
  {:else if (step>=3 && step<=7) || step===9 || step===11 || step===12 || step===15}<Hob {step} {progress}/>
  {:else if step===10 || step===13 || step===14}<Finish {step} {progress}/>
  {:else if step>=17 && step<=19}<Serve {step} {progress}/>{/if}
</g>
