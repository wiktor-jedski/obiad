<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Onion from './RibollitaPrep.svelte';
  import Cuts from './PiriPiriChickenAndSlawCuts.svelte';
  import Blend from './PiriPiriChickenAndSlawBlend.svelte';
  import Roast from './PiriPiriChickenAndSlawRoast.svelte';
  import Roots from './PiriPiriChickenAndSlawRoots.svelte';
  import Table from './PiriPiriChickenAndSlawTable.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  let { step, progress }: { step:number; progress:number } = $props();
</script>

<g fill="none" stroke="#493c31" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===10}<Cuts {step} {progress}/>
  {:else if step===2}<Blend {progress}/>
  {:else if step===3 || step===5 || step===6}<Roast {step} {progress}/>
  {:else if step===4}<KitchenOven setting="190°C" fanSetting="170°C" heat={ease(progress,.04,.94)}/>
  {:else if step===7}<Onion step={11} {progress}/>
  {:else if step===8 || step===9}<Roots {step} {progress}/>
  {:else if step===11 || step===12}<Table {step} {progress}/>{/if}
</g>
