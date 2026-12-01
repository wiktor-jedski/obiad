<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Onion from './LambTaginePrep.svelte';
  import Ginger from './TandooriChickenPrep.svelte';
  import Chilli from './LaksaKingPrawnNoodlesPrep.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  import Prep from './ThaiPumpkinSoupPrep.svelte';
  import Roast from './ThaiPumpkinSoupRoast.svelte';
  import Hob from './ThaiPumpkinSoupHob.svelte';
  import Blend from './ThaiPumpkinSoupBlend.svelte';
  import Finish from './ThaiPumpkinSoupFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c31" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<KitchenOven setting="200°C" fanSetting="180°C" heat={ease(progress,.04,.94)}/>
  {:else if step===2 || step===3 || step===8}<Prep {step} {progress}/>
  {:else if step===4 || step===5}<Roast {step} {progress}/>
  {:else if step===6}<Onion step={1} {progress}/>
  {:else if step===7}<Ginger step={7} {progress}/>
  {:else if step>=9 && step<=14}<Hob {step} {progress}/>
  {:else if step===15 || step===16}<Blend {step} {progress}/>
  {:else if step===18}<Chilli step={1} {progress}/>
  {:else if step===17 || step===19}<Finish {step} {progress}/>{/if}
</g>
