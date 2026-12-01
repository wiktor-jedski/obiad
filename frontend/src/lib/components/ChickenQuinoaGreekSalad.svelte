<svelte:options namespace="svg" />
<script lang="ts">
  import GrainAndLemon from './ChickenQuinoaGreekSaladGrainAndLemon.svelte';
  import Prep from './ChickenQuinoaGreekSaladPrep.svelte';
  import Chicken from './ChickenQuinoaGreekSaladChicken.svelte';
  import Feta from './CheeseBurekPrep.svelte';
  import Finish from './ChickenQuinoaGreekSaladFinish.svelte';
  import { definitions } from './ChickenQuinoaGreekSaladFood.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

<g stroke="#493e33" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {@render definitions(id)}
  {#if step===1 || step===2 || step===12 || step===13}<GrainAndLemon {step} {progress} {id}/>
  {:else if step===3 || step===4 || step===8 || step===9}<Prep {step} {progress} {id}/>
  {:else if step>=5 && step<=7}<Chicken {step} {progress} {id}/>
  {:else if step===10}<Feta step={4} {progress}/>
  {:else if step===11 || (step>=14 && step<=16)}<Finish {step} {progress} {id}/>{/if}
</g>
