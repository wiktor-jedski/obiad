<svelte:options namespace="svg" />
<script lang="ts">
  import HalveTomatoes from './ChickenLiverWithChickpeasPrep.svelte';
  import DrainChickpeas from './CurryWithZucchiniChickpeasAndMushroomsPrep.svelte';
  import { definitions } from './GrilledEggplantWithCoconutMilkFood.svelte';
  import Hob from './StovetopEggplantWithHarissaChickpeasAndCuminYogurtHob.svelte';
  import Bowls from './StovetopEggplantWithHarissaChickpeasAndCuminYogurtBowls.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
</script>

<g stroke="#493c31" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    <HalveTomatoes step={6} {progress} />
  {:else if step === 2}
    <DrainChickpeas step={3} {progress} />
  {:else if step >= 3 && step <= 13}
    {@render definitions(id)}
    {#if step === 8 || step >= 11}
      <Bowls {step} {progress} {id} />
    {:else}
      <Hob {step} {progress} {id} />
    {/if}
  {/if}
</g>
