<svelte:options namespace="svg" />

<script lang="ts">
  import { pepperDefs } from './StuffedPepperFood.svelte';
  import Prep from './StuffedPepperWithSpinachPrep.svelte';
  import SkilletSteps from './StuffedPepperWithSpinachSkillet.svelte';
  import Peppers from './StuffedPepperWithSpinachBake.svelte';
  import Sauce from './StuffedPepperWithSpinachSauce.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
</script>

{@render pepperDefs(id)}
<g stroke="#493e33" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if (step >= 1 && step <= 6) || step === 13 || step === 14}
    <Prep {step} {progress} {id} />
  {:else if step >= 7 && step <= 9}
    <SkilletSteps {step} {progress} />
  {:else if (step >= 10 && step <= 12) || step === 20}
    <Peppers {step} {progress} {id} />
  {:else if step >= 15 && step <= 19}
    <Sauce {step} {progress} />
  {/if}
</g>
