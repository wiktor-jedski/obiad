<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import FoilTray from './ChickpeaFajitasRoast.svelte';
  import Garlic from './BelgianMeatballsInLiegeSyrupSaucePrep.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  import Citrus from './ThaiDrumsticksCitrus.svelte';
  import Prepare from './ThaiDrumsticksPrepare.svelte';
  import Finish from './ThaiDrumsticksFinish.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#57483b" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}<KitchenOven setting="200°C" fanSetting="180°C" heat={ease(progress,.04,.94)} />
  {:else if step === 2}<FoilTray step={2} {progress} />
  {:else if step === 5}<Garlic step={3} {progress} />
  {:else if step === 3 || step === 4 || step === 6}<Citrus {step} {progress} />
  {:else if step >= 7 && step <= 9}<Prepare {step} {progress} />
  {:else if step >= 10 && step <= 13}<Finish {step} {progress} />{/if}
</g>
