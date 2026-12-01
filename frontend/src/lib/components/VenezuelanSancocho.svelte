<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './VenezuelanSancochoPrep.svelte';
  import Chop from './VenezuelanSancochoChop.svelte';
  import Stock from './VenezuelanSancochoStock.svelte';
  import Hob from './VenezuelanSancochoHob.svelte';
  import Serve from './VenezuelanSancochoServe.svelte';
  import { definitions } from './VenezuelanSancochoFood.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

<g stroke="#493c31" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {@render definitions(id)}
  {#if step===1 || step===2 || step===5 || step===6}<Prep {step} {progress}/>
  {:else if step===3 || step===4 || step===7 || step===8 || step===13}<Stock {step} {progress} {id}/>
  {:else if step>=9 && step<=12}<Chop {step} {progress} {id}/>
  {:else if step>=14 && step<=19}<Hob {step} {progress} {id}/>
  {:else if step===20 || step===21}<Serve {step} {progress} {id}/>{/if}
</g>
