<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './LambBiryaniPrep.svelte';
  import Cuts from './LambBiryaniCuts.svelte';
  import Hob from './LambBiryaniHob.svelte';
  import Rice from './LambBiryaniRice.svelte';
  import Finish from './LambBiryaniFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#49392f" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===2 || step===6 || step===7}<Cuts {step} {progress}/>
  {:else if step===1 || (step>=3 && step<=5) || step===17}<Prep {step} {progress}/>
  {:else if step>=8 && step<=16}<Hob {step} {progress}/>
  {:else if step===18 || step===19}<Rice {step} {progress}/>
  {:else if step>=20 && step<=24}<Finish {step} {progress}/>{/if}
</g>
