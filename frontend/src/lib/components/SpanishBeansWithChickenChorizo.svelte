<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import Prep from './SpanishBeansWithChickenChorizoPrep.svelte';
  import Hob from './SpanishBeansWithChickenChorizoHob.svelte';
  import Carve from './SpanishBeansWithChickenChorizoCarve.svelte';
  import { definitions } from './SpanishBeansWithChickenChorizoFood.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

<g stroke="#493c33" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {@render definitions(id)}
  {#if step===3}<OnionPrep action="dice" {progress}/>
  {:else if step===1 || step===2 || step===4 || step===9}<Prep {step} {progress}/>
  {:else if step===13 || step===14}<Carve {step} {progress} {id}/>
  {:else if (step>=5 && step<=12) || step===15 || step===16}<Hob {step} {progress} {id}/>{/if}
</g>
