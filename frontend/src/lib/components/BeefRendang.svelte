<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './BeefRendangPrep.svelte';
  import Hob from './BeefRendangHob.svelte';
  import Finish from './BeefRendangFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=8}<Prep {step} {progress}/>
  {:else if step>=9 && step<=17}<Hob {step} {progress}/>
  {:else if step===18 || step===19}<Finish {step} {progress}/>{/if}
</g>
