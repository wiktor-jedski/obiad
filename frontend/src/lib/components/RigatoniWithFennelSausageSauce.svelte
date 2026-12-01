<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './RigatoniWithFennelSausageSaucePrep.svelte';
  import Pan from './RigatoniWithFennelSausageSaucePan.svelte';
  import Pasta from './RigatoniWithFennelSausageSaucePasta.svelte';
  import Pesto from './RigatoniWithFennelSausageSaucePesto.svelte';
  import Serve from './RigatoniWithFennelSausageSauceServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c31" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step<=6 || step===23}<Prep {step} {progress}/>
  {:else if step<=15 || step===17}<Pan {step} {progress}/>
  {:else if step<=20}<Pasta {step} {progress}/>
  {:else if step<=26}<Pesto {step} {progress}/>
  {:else if step<=29}<Serve {step} {progress}/>{/if}
</g>
