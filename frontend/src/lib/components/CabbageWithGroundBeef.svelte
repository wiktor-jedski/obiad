<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './CabbageWithGroundBeefPrep.svelte';
  import Pan from './CabbageWithGroundBeefPan.svelte';
  import GarlicPress from './PaprikaCreamPorkStewPrep.svelte';
  import OilSkillet from './FavaFrittata.svelte';
  import Parsley from './ShopskaSalad.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493c31" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">
  {#if step === 1 || step === 3}
    <Prep {step} {progress} />
  {:else if step === 2}
    <GarlicPress step={8} {progress} />
  {:else if step === 4}
    <OilSkillet step={9} {progress} />
  {:else if step === 12}
    <Parsley step={7} {progress} />
  {:else if (step >= 5 && step <= 11) || step === 13}
    <Pan {step} {progress} />
  {/if}
</g>
