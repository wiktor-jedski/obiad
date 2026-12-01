<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './FishSoupUkhaPrep.svelte';
  import Hob from './FishSoupUkhaHob.svelte';
  import Serve from './FishSoupUkhaServe.svelte';
  import ChopParsley from './ShopskaSalad.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c31" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round">
  {#if (step>=1 && step<=3) || step===12}<Prep {step} {progress}/>
  {:else if (step>=4 && step<=11) || (step>=13 && step<=15)}<Hob {step} {progress}/>
  {:else if step===16}<ChopParsley step={7} {progress}/>
  {:else if step===17}<Serve {progress}/>{/if}
</g>
