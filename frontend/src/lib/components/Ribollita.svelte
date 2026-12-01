<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './RibollitaPrep.svelte';
  import Hob from './RibollitaHob.svelte';
  import Finish from './RibollitaFinish.svelte';
  import Garlic from './ChickenParmentierPrep.svelte';
  import Parmesan from './GrilledCornWithGarlicMayoGratedCheesePrep.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g fill="none" stroke="#493c31" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===6 || step===10 || step===11}<Prep {step} {progress}/>
  {:else if step===2}<Garlic step={8} {progress}/>
  {:else if step===5}<KitchenOven setting="260°C / 500°F" heat={ease(progress,.04,.89)}/>
  {:else if step===12}<Parmesan step={4} {progress}/>
  {:else if step===13}<Finish {step} {progress}/>
  {:else if (step>=3 && step<=4) || (step>=7 && step<=9) || (step>=14 && step<=16)}<Hob {step} {progress}/>
  {:else if step>=17 && step<=23}<Finish {step} {progress}/>{/if}
</g>
