<svelte:options namespace="svg" />
<script lang="ts">
  import Chilli from './ChiliConCarnePrep.svelte';
  import NoodlePrep from './VietnameseGrilledPorkBunThitNuongNoodles.svelte';
  import Dressing from './VietnameseChickenSaladDressing.svelte';
  import Chicken from './VietnameseChickenSaladChicken.svelte';
  import Vegetables from './VietnameseChickenSaladVegetables.svelte';
  import Peanuts from './VietnameseChickenSaladPeanuts.svelte';
  import Serving from './VietnameseChickenSaladServing.svelte';
  import { ease, part } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c31" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    {@const next=ease(progress,.375,.425)}
    <g display={next<1 ? undefined : 'none'}><Chilli step={4} progress={.654*part(progress,0,.375)}/></g>
    <g opacity={next} display={next>0 ? undefined : 'none'}><Chilli step={5} progress={part(progress,.425,.985)}/></g>
  {:else if step>=2 && step<=4}<Dressing {step} {progress}/>
  {:else if step===5 || step===6}<NoodlePrep step={step+3} {progress}/>
  {:else if step===7 || step===13 || step===16}<Serving {step} {progress}/>
  {:else if step===8 || step===9}<Chicken {step} {progress}/>
  {:else if step>=10 && step<=12}<Vegetables {step} {progress}/>
  {:else if step===14 || step===15}<Peanuts {step} {progress}/>{/if}
</g>
