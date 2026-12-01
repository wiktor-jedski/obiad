<svelte:options namespace="svg" />

<script lang="ts">
  import Chicken from './ChickenSaladWithMushroomsAndBaconChicken.svelte';
  import Dressing from './ChickenSaladWithMushroomsAndBaconDressing.svelte';
  import Pan from './ChickenSaladWithMushroomsAndBaconPan.svelte';
  import Serve from './ChickenSaladWithMushroomsAndBaconServe.svelte';
  import ChickenGratin from './ChickenGratin.svelte';
  import MushroomSlices from './SoupPrep.svelte';
  import Parsley from './ShopskaSalad.svelte';
  let {step, progress}: {step: number; progress: number} = $props();
</script>

<g stroke="#493c33" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 4}<Chicken {step} {progress}/>
  {:else if step >= 5 && step <= 8}<Dressing {step} {progress}/>
  {:else if step === 9}
    <!-- Stop before the tongs remove the rashers. Their rendered fat stays in the skillet. -->
    <ChickenGratin step={10} progress={.57 * progress}/>
  {:else if step === 10 || step === 11 || step === 13}<Pan {step} {progress}/>
  {:else if step === 12}<MushroomSlices step={2} {progress}/>
  {:else if step === 14}<Parsley step={7} {progress}/>
  {:else if step === 15 || step === 16}<Serve {step} {progress}/>{/if}
</g>
