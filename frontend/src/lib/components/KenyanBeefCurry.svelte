<svelte:options namespace="svg" />
<script lang="ts">
  import Produce from './KenyanBeefCurryProduce.svelte';
  import Garlic from './ChickenMandiPrep.svelte';
  import Beef from './BeefStewPrep.svelte';
  import Chilli from './MatarPaneerPrep.svelte';
  import Pot from './KenyanBeefCurryPot.svelte';
  import Finish from './KenyanBeefCurryFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<Produce {progress}/>
  {:else if step===2}<Garlic step={5} {progress} {id}/>
  {:else if step===3}<Beef step={2} {progress}/>
  {:else if step===7 || step===18 || step===19}<Finish {step} {progress}/>
  {:else if step>=4 && step<=16}<Pot {step} {progress}/>
  {:else if step===17}<g transform="translate(0 8)"><Chilli step={3} {progress}/></g>{/if}
</g>
