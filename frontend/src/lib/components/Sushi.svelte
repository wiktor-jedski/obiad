<svelte:options namespace="svg" />
<script lang="ts">
  import { defs } from './SushiFood.svelte';
  import Prep from './SushiPrep.svelte';
  import Roll from './SushiRoll.svelte';
  import Press from './SushiPress.svelte';
  import Cuts from './SushiCuts.svelte';
  import Balls from './SushiBalls.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

<g stroke="#475247" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">
  {@render defs(id)}
  {#if step>=1 && step<=8}<Prep {step} {progress} {id}/>
  {:else if step>=9 && step<=15}<Roll {step} {progress} {id}/>
  {:else if step===16 || step===17 || step===23 || step===24}<Cuts {step} {progress} {id}/>
  {:else if step>=18 && step<=22}<Press {step} {progress} {id}/>
  {:else if step>=25 && step<=28}<Balls {step} {progress} {id}/>{/if}
</g>
