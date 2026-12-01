<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Parsley from './ShopskaSalad.svelte';
  import MeltButter from './SweetPastaWithTwarog.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  import { definitions } from './ChickenWithHerbsFood.svelte';
  import Prep from './ChickenWithHerbsPrep.svelte';
  import Potatoes from './ChickenWithHerbsPotatoes.svelte';
  import Roast from './ChickenWithHerbsRoast.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

<g stroke="#57483b" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {@render definitions(id)}
  {#if step===1}<KitchenOven setting="180°C" heat={ease(progress,.04,.94)}/>
  {:else if step===2}<Parsley step={7} {progress}/>
  {:else if step===6}<MeltButter step={3} {progress}/>
  {:else if (step>=3 && step<=5) || (step>=7 && step<=9)}<Prep {step} {progress} {id}/>
  {:else if step>=11 && step<=15}<Potatoes {step} {progress} {id}/>
  {:else if step===10 || (step>=16 && step<=20)}<Roast {step} {progress} {id}/>
  {/if}
</g>
