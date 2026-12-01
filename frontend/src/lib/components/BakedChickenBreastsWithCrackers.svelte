<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './BakedChickenBreastsWithCrackersPrep.svelte';
  import Crush from './BakedChickenBreastsWithCrackersCrush.svelte';
  import Bake from './BakedChickenBreastsWithCrackersBake.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  import { definitions } from './BakedChickenBreastsWithCrackersFood.svelte';

  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{@render definitions(id)}
<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=5}<Prep {step} {progress} {id}/>
  {:else if step===6}<Crush {progress} {id}/>
  {:else if step===7}<KitchenOven setting="180°C" fanSetting="OFF" heat={ease(progress,.10,.86)}/>
  {:else if step>=8 && step<=13}<Bake {step} {progress} {id}/>{/if}
</g>
