<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './CabbageAndMincedMeatCasserolePrep.svelte';
  import Filling from './CabbageAndMincedMeatCasseroleFilling.svelte';
  import Bake from './CabbageAndMincedMeatCasseroleBake.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import RadishPie from './RadishPie.svelte';
  import CheesePrep from './PastaWithMincedMeatAndSpinachPrep.svelte';
  import { ease } from './ZucchiniKitchen.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#483c31" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 3}
    <Prep {step} {progress} />
  {:else if step === 4}
    <KitchenOven setting="200°C" heat={ease(progress,.04,.94)} />
  {:else if step >= 5 && step <= 7}
    <Filling {step} {progress} />
  {:else if step === 8}
    <RadishPie step={8} progress={.05 + .95 * progress} />
  {:else if step === 10}
    <CheesePrep step={14} {progress} />
  {:else if step === 9 || (step >= 11 && step <= 15)}
    <Bake {step} {progress} />
  {/if}
</g>
