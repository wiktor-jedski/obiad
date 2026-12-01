<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import PatDry from './BakedChickenBreastsWithCrackers.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  import Prep from './FrenchOnionChickenWithRoastedCarrotsMashedPotatoesPrep.svelte';
  import Roast from './FrenchOnionChickenWithRoastedCarrotsMashedPotatoesRoast.svelte';
  import Pot from './FrenchOnionChickenWithRoastedCarrotsMashedPotatoesPot.svelte';
  import Onions from './FrenchOnionChickenWithRoastedCarrotsMashedPotatoesOnions.svelte';
  import Chicken from './FrenchOnionChickenWithRoastedCarrotsMashedPotatoesChicken.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493b2e" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<KitchenOven setting="220°C / 425°F" heat={ease(progress,.04,.90)}/>
  {:else if step>=2 && step<=5}<Prep {step} {progress}/>
  {:else if step===6 || step===7}<Roast {step} {progress}/>
  {:else if step===8 || step===9 || step===19}<Pot {step} {progress}/>
  {:else if step>=10 && step<=13}<Onions {step} {progress}/>
  {:else if step===14}<PatDry step={2} {progress}/>
  {:else if (step>=15 && step<=18) || step===20}<Chicken {step} {progress}/>{/if}
</g>
