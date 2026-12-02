<svelte:options namespace="svg" />
<script lang="ts">
  import Vegetables from './TangyCarrotCabbageOnionSaladVegetables.svelte';
  import Assembly from './TangyCarrotCabbageOnionSaladAssembly.svelte';
  import Dressing from './TangyCarrotCabbageOnionSaladDressing.svelte';
  import Chilli from './ChiliConCarnePrep.svelte';
  import Peanuts from './VietnameseChickenSaladPeanuts.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g fill="none" stroke="#493c31" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1 || step === 2}<Vegetables {step} {progress}/>
  {:else if step === 4}
    <!-- End after both seed ribs reach the discard dish, before the rinse. -->
    <Chilli step={4} progress={.657 * progress}/>
  {:else if step === 5}<Chilli step={5} {progress}/>
  {:else if step === 6 || step === 7}<Dressing {step} {progress}/>
  {:else if step === 10}<g transform="translate(0 12)"><Peanuts step={15} {progress}/></g>
  {:else if step === 3 || step === 8 || step === 9 || step === 11}<Assembly {step} {progress}/>{/if}
</g>
