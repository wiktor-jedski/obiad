<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  import { defs } from './ChickenBasquaiseFood.svelte';
  import Prep from './ChickenBasquaisePrep.svelte';
  import Brown from './ChickenBasquaiseBrown.svelte';
  import Saute from './ChickenBasquaiseSaute.svelte';
  import Braise from './ChickenBasquaiseBraise.svelte';
  import Bake from './ChickenBasquaiseBake.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

<g stroke="#504035" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {@render defs(id)}
  {#if step===1}<KitchenOven setting="180°C / Gas 4" heat={ease(progress,.04,.94)}/>
  {:else if step>=2 && step<=4}<Prep {step} {progress}/>
  {:else if step>=5 && step<=7}<Brown {step} {progress} {id}/>
  {:else if step>=8 && step<=12}<Saute {step} {progress}/>
  {:else if step>=13 && step<=16}<Braise {step} {progress} {id}/>
  {:else if step>=17 && step<=20}<Bake {step} {progress} {id}/>{/if}
</g>
