<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './CabbageSoupShchiPrep.svelte';
  import ShredCabbage from './PorkChopsInMustardCreamSauceCabbage.svelte';
  import GrateCarrot from './CurryRiceWithChickenPrep.svelte';
  import MeltButter from './BeefPumpkinStewStart.svelte';
  import Hob from './CabbageSoupShchiHob.svelte';
  import Serve from './CabbageSoupShchiServe.svelte';
  let {step, progress}: {step:number; progress:number} = $props();
</script>

<g stroke="#493c31" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round">
  {#if step===1 || step===3 || step===5}<Prep {step} {progress}/>
  {:else if step===2}<ShredCabbage step={16} {progress}/>
  {:else if step===4}<GrateCarrot step={13} {progress}/>
  {:else if step===6}<MeltButter step={5} {progress}/>
  {:else if step>=7 && step<=16}<Hob {step} {progress}/>
  {:else if step===17}<Serve {progress}/>{/if}
</g>
