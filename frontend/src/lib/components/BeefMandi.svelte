<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './BeefMandiPrep.svelte';
  import Hob from './BeefMandiHob.svelte';
  import RicePrep from './BeefMandiRicePrep.svelte';
  import Transfer from './BeefMandiTransfer.svelte';
  import RicePot from './BeefMandiRicePot.svelte';
  import Finish from './BeefMandiFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>
<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Prep {step} {progress}/>
  {:else if step>=5 && step<=9}<Hob {step} {progress}/>
  {:else if step===10 || step===11 || step===15}<RicePrep {step} {progress}/>
  {:else if step===12 || step===18}<Transfer {step} {progress}/>
  {:else if step===13 || step===14 || step===16 || step===17}<RicePot {step} {progress}/>
  {:else if step>=19 && step<=22}<Finish {step} {progress}/>{/if}
</g>
