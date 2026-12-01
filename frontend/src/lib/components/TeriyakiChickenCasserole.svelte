<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  import Garlic from './ChickenParmentierPrep.svelte';
  import Sauce from './TeriyakiChickenCasseroleSauce.svelte';
  import Dish from './TeriyakiChickenCasseroleDish.svelte';
  import SteamVegetables from './TeriyakiChickenCasseroleVegetables.svelte';
  import Finish from './TeriyakiChickenCasseroleFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#503f33" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<KitchenOven setting="175°C / 350°F" heat={ease(progress,.04,.89)}/>
  {:else if step===3}<Garlic step={8} {progress}/>
  {:else if step>=4 && step<=8}<Sauce {step} {progress}/>
  {:else if step===11}<SteamVegetables {progress}/>
  {:else if step===2 || step===9 || step===10 || step===12}<Dish {step} {progress}/>
  {:else if step>=13 && step<=17}<Finish {step} {progress}/>{/if}
</g>
