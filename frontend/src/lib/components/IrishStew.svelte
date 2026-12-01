<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import AjiPrep from './AjiPrep.svelte';
  import Wheat from './IrishStewWheat.svelte';
  import Roots from './IrishStewRoots.svelte';
  import Lamb from './IrishStewLamb.svelte';
  import Fry from './IrishStewFry.svelte';
  import Braise from './IrishStewBraise.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  let { step, progress }: { step:number; progress:number } = $props();
</script>

<g stroke="#49392f" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===2}<KitchenOven heat={ease(progress,.09,.88)} setting="180°C / 350°F" />
  {:else if step>=1 && step<=5}<Wheat {step} {progress} />
  {:else if step>=6 && step<=9}<Roots {step} {progress} />
  {:else if step===10}<AjiPrep step={15} {progress} />
  {:else if step>=11 && step<=13}<Lamb {step} {progress} />
  {:else if step>=14 && step<=17}<Fry {step} {progress} />
  {:else if step>=18 && step<=23}<Braise {step} {progress} />{/if}
</g>
