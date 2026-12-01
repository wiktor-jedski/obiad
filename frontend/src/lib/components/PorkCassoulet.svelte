<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Prep from './PorkCassouletPrep.svelte';
  import Shoulder from './BlackBeanMeatStewFeijoadaPrep.svelte';
  import Hob from './PorkCassouletHob.svelte';
  import Oven from './PorkCassouletOven.svelte';
  import Finish from './PorkCassouletFinish.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<KitchenOven setting="140°C" fanSetting="120°C" heat={ease(progress,.04,.89)}/>
  {:else if step>=2 && step<=4}<Prep {step} {progress}/>
  {:else if step===5}<Shoulder step={5} {progress}/>
  {:else if step>=6 && step<=11}<Hob {step} {progress}/>
  {:else if step===12 || step===13 || step===15 || step===16 || step===19}<Oven {step} {progress}/>
  {:else if step===14 || step===17 || step===18 || step===20}<Finish {step} {progress}/>{/if}
</g>
