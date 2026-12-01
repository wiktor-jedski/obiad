<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './VenezuelanShreddedBeefPrep.svelte';
  import Pressure from './VenezuelanShreddedBeefPressure.svelte';
  import Rest from './VenezuelanShreddedBeefRest.svelte';
  import Sauce from './VenezuelanShreddedBeefSauce.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c31" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if (step>=1 && step<=4) || step===7}<Prep {step} {progress}/>
  {:else if step>=5 && step<=10}<Pressure {step} {progress}/>
  {:else if step>=11 && step<=13}<Rest {step} {progress}/>
  {:else if step>=14 && step<=19}<Sauce {step} {progress}/>{/if}
</g>
