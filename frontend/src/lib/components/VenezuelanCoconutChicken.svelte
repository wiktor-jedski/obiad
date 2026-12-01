<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './VenezuelanCoconutChickenPrep.svelte';
  import Cook from './VenezuelanCoconutChickenCook.svelte';
  import Blend from './VenezuelanCoconutChickenBlend.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#49392f" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Prep {step} {progress}/>
  {:else if step===7 || step===8}<Blend {step} {progress}/>
  {:else if step===5 || step===6 || (step>=9 && step<=13)}<Cook {step} {progress}/>{/if}
</g>
