<svelte:options namespace="svg" />

<script lang="ts">
  import BeefPrep from './BeefStewPrep.svelte';
  import ShallotPrep from './ChickenInChineseStyleWithPeanutsAlliums.svelte';
  import Prep from './BeefBourguignonPrep.svelte';
  import Start from './BeefBourguignonStart.svelte';
  import Braise from './BeefBourguignonBraise.svelte';
  import Pan from './BeefBourguignonPan.svelte';
  import Serve from './BeefBourguignonServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<BeefPrep step={2} {progress}/>
  {:else if step===6}<ShallotPrep step={5} progress={.269*progress}/>
  {:else if step===7 || step===19 || step===20}<Prep {step} {progress}/>
  {:else if (step>=2 && step<=5) || (step>=8 && step<=10)}<Start {step} {progress}/>
  {:else if step>=11 && step<=18}<Braise {step} {progress}/>
  {:else if step>=21 && step<=28}<Pan {step} {progress}/>
  {:else if step===29}<Serve {progress}/>{/if}
</g>
