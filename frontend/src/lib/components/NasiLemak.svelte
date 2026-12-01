<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './NasiLemakPrep.svelte';
  import Pots from './NasiLemakPots.svelte';
  import Fry from './NasiLemakFry.svelte';
  import Sauce from './NasiLemakSauce.svelte';
  import Serve from './NasiLemakServe.svelte';
  import Eggs from './TunaNicoiseEggs.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c33" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===2 || step===11 || step===18}<Prep {step} {progress}/>
  {:else if step===1 || (step>=3 && step<=8)}<Pots {step} {progress}/>
  {:else if step===9 || step===10}<Eggs {step} {progress}/>
  {:else if step>=12 && step<=17}<Fry {step} {progress}/>
  {:else if step>=19 && step<=24}<Sauce {step} {progress}/>
  {:else if step===25 || step===26}<Serve {step} {progress}/>{/if}
</g>
