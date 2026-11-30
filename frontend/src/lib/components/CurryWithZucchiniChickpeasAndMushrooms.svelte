<svelte:options namespace="svg" />

<script lang="ts">
  import OnionFry from './MushroomCroquettePrep.svelte';
  import Prep from './CurryWithZucchiniChickpeasAndMushroomsPrep.svelte';
  import Pan from './CurryWithZucchiniChickpeasAndMushroomsPan.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#42382e" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round">
  {#if step === 1 || step === 2 || step === 3 || step === 6 || step === 9}
    <Prep {step} {progress} />
  {:else if step === 4}
    <OnionFry step={3} {progress} />
  {:else if step === 5 || step === 7 || step === 8 || (step >= 10 && step <= 15)}
    <Pan {step} {progress} />
  {/if}
</g>
