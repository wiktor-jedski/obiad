<svelte:options namespace="svg" />
<script lang="ts">
  import Dressing from './ChilliPrawnLinguineDressing.svelte';
  import Prep from './ChilliPrawnLinguinePrep.svelte';
  import Pot from './ChilliPrawnLinguinePot.svelte';
  import Wok from './ChilliPrawnLinguineWok.svelte';
  import Serve from './ChilliPrawnLinguineServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c31" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Dressing {step} {progress}/>
  {:else if step>=4 && step<=7}<Prep {step} {progress}/>
  {:else if step===8 || step===9 || step===13}<Pot {step} {progress}/>
  {:else if (step>=10 && step<=12) || step===14 || step===15}<Wok {step} {progress}/>
  {:else if step===16 || step===17}<Serve {step} {progress}/>{/if}
</g>
