<svelte:options namespace="svg" />
<script lang="ts">
  import EggplantCuts from './SichuanEggplantCuts.svelte';
  import Prep from './EggplantAdoboPrep.svelte';
  import Hob from './EggplantAdoboHob.svelte';
  import Finish from './EggplantAdoboFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#42382e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<EggplantCuts {progress}/>
  {:else if step===2 || step===3 || step===4 || step===10}<Prep {step} {progress}/>
  {:else if (step>=5 && step<=9) || step===11}<Hob {step} {progress}/>
  {:else if step>=12 && step<=17}<Finish {step} {progress}/>{/if}
</g>
