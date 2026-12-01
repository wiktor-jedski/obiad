<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './BeefMechadoPrep.svelte';
  import Hob from './BeefMechadoHob.svelte';
  import Finish from './BeefMechadoFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if (step>=1 && step<=3) || step===10 || step===13 || step===14}
    <Prep {step} {progress}/>
  {:else if (step>=4 && step<=9) || step===11 || step===12 || step===15}
    <Hob {step} {progress}/>
  {:else if step>=16 && step<=18}
    <Finish {step} {progress}/>
  {/if}
</g>
