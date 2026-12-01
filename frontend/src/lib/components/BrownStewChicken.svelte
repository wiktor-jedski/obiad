<svelte:options namespace="svg" />
<script lang="ts">
  import { defs } from './BrownStewChickenFood.svelte';
  import Prep from './BrownStewChickenPrep.svelte';
  import Marinade from './BrownStewChickenMarinade.svelte';
  import Hob from './BrownStewChickenHob.svelte';
  import Finish from './BrownStewChickenFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

<g stroke="#503d30" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {@render defs(id)}
  {#if step===1 || step===2}<Prep {step} {progress} {id}/>
  {:else if step===3 || step===4 || step===5 || step===7 || step===12}<Marinade {step} {progress} {id}/>
  {:else if step===6 || step===8 || step===9 || step===10}<Hob {step} {progress} {id}/>
  {:else if step===11 || step===13 || step===14}<Finish {step} {progress} {id}/>{/if}
</g>
