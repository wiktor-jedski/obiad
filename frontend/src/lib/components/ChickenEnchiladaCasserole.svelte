<svelte:options namespace="svg" />

<script lang="ts">
  import Chicken from './ChickenEnchiladaCasseroleChicken.svelte';
  import Layers from './ChickenEnchiladaCasseroleLayers.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { ease } from './ZucchiniKitchen.svelte';

  let {step, progress}: {step:number; progress:number} = $props();
</script>

<g stroke="#493c33" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 4}<Chicken {step} {progress}/>
  {:else if step === 5}<KitchenOven setting="190°C" heat={ease(progress,.04,.94)}/>
  {:else if step >= 6 && step <= 13}<Layers {step} {progress}/>{/if}
</g>
