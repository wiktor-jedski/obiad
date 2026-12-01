<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './SimpleHeartOfPalmTomatoSaladPrep.svelte';
  import Bowl from './SimpleHeartOfPalmTomatoSaladBowl.svelte';
  import HalveCherryTomatoes from './ChickenLiverWithChickpeasPrep.svelte';
  import ChopParsley from './ShopskaSalad.svelte';
  let {step, progress}: {step:number; progress:number} = $props();
</script>

<g stroke="#433c32" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round">
  {#if step===1 || step===2}<Prep {step} {progress}/>
  {:else if step===3}<HalveCherryTomatoes step={6} {progress}/>
  {:else if step===4}<g transform="translate(0 14)"><ChopParsley step={7} {progress}/></g>
  {:else if step>=5 && step<=9}<Bowl {step} {progress}/>{/if}
</g>
