<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './MushroomChestnutRotoloPrep.svelte';
  import Pan from './MushroomChestnutRotoloPan.svelte';
  import Sheets from './MushroomChestnutRotoloSheets.svelte';
  import Dish from './MushroomChestnutRotoloDish.svelte';
  import Shallots from './PattayaPrep.svelte';
  import Garlic from './BeefMechadoPrep.svelte';
  import Boil from './TiroleanDumplingsPot.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if (step >= 1 && step <= 4) || step === 10 || step === 11}<Prep {step} {progress}/>
  {:else if step === 5}<Shallots step={2} {progress}/>
  {:else if step === 6}<Garlic step={1} {progress}/>
  {:else if step >= 7 && step <= 15}<Pan {step} {progress}/>
  {:else if step === 16}<KitchenOven heat={ease(progress,.04,.90)} setting="180°C" fanSetting="160°C"/>
  {:else if step === 17}<Boil step={11} {progress}/>
  {:else if step >= 18 && step <= 24}<Sheets {step} {progress}/>
  {:else if step >= 25 && step <= 34}<Dish {step} {progress}/>{/if}
</g>
