<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Bechamel from './CannelloniWithPumpkinAndBechamelSauce.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  import Prep from './VeganLasagnaPrep.svelte';
  import Pasta from './VeganLasagnaPasta.svelte';
  import Sauce from './VeganLasagnaSauce.svelte';
  import Bake from './VeganLasagnaBake.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<KitchenOven heat={ease(progress,.13,.86)} setting="180°C / 350°F"/>
  {:else if step>=2 && step<=4}<Prep {step} {progress}/>
  {:else if step>=5 && step<=7}<Pasta {step} {progress}/>
  {:else if step===8 || step===9}<Bechamel step={step+5} {progress}/>
  {:else if step===10 || step===11}<Sauce {step} {progress}/>
  {:else if step>=12 && step<=15}<Bake {step} {progress}/>{/if}
</g>
