<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  import PoultryHeartGoulash from './PoultryHeartGoulash.svelte';
  import Ham from './PastaCasseroleWithHamDice.svelte';
  import Sauce from './PastaCasseroleWithHamSauce.svelte';
  import Assembly from './PastaCasseroleWithHamAssembly.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493c33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    <KitchenOven setting="200°C" heat={ease(progress,.04,.94)} />
  {:else if step === 3}
    <Ham {progress} />
  {:else if step === 7}
    <PoultryHeartGoulash step={12} {progress} />
  {:else if step >= 5 && step <= 10}
    <Sauce {step} {progress} />
  {:else if step === 2 || step === 4 || (step >= 11 && step <= 13)}
    <Assembly {step} {progress} />
  {/if}
</g>
