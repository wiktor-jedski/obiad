<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './SteakDianePrep.svelte';
  import Oil from './CarbonaraPan.svelte';
  import Steaks from './SteakDianeSteaks.svelte';
  import Base from './SteakDianeBase.svelte';
  import Sauce from './SteakDianeSauce.svelte';
  import Finish from './SteakDianeFinish.svelte';
  import { definitions } from './SteakDianeFood.svelte';
  let {step, progress}: {step:number; progress:number} = $props();
  const id=$props.id();
</script>

<g stroke="#42382e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {@render definitions(id)}
  {#if step>=1 && step<=3}<Prep {step} {progress} {id}/>
  {:else if step===4}<Oil step={4} {progress}/>
  {:else if (step>=5 && step<=7) || step===16 || step===17}<Steaks {step} {progress} {id}/>
  {:else if step>=8 && step<=12}<Base {step} {progress} {id}/>
  {:else if step>=13 && step<=15}<Sauce {step} {progress} {id}/>
  {:else if step>=18 && step<=21}<Finish {step} {progress} {id}/>{/if}
</g>
