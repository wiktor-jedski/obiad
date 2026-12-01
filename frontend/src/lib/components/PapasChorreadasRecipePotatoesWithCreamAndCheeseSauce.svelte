<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './PapasChorreadasRecipePotatoesWithCreamAndCheeseSaucePrep.svelte';
  import Potatoes from './PapasChorreadasRecipePotatoesWithCreamAndCheeseSaucePotatoes.svelte';
  import Fry from './PapasChorreadasRecipePotatoesWithCreamAndCheeseSauceSauce.svelte';
  import Cilantro from './GrilledCornWithGarlicMayoGratedCheesePrep.svelte';
  import Mozzarella from './PastaWithMincedMeatAndSpinachPrep.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493b30" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===4 || step===5}
    <Prep {step} {progress} />
  {:else if step===2 || step===3 || step===13 || step===14}
    <Potatoes {step} {progress} />
  {:else if step===6}
    <Cilantro step={5} {progress} />
  {:else if step===7}
    <Mozzarella step={14} {progress} />
  {:else if step>=8 && step<=12}
    <Fry {step} {progress} />
  {/if}
</g>
