<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './TortelliniWithBroccoliPrep.svelte';
  import SeparateFlorets from './BroccoliCreamSoupPrep.svelte';
  import Cook from './TortelliniWithBroccoliCook.svelte';
  import Roux from './CannelloniWithPumpkinAndBechamelSauce.svelte';
  import Sauce from './TortelliniWithBroccoliSauce.svelte';
  import Serve from './TortelliniWithBroccoliServe.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#41382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1 || step === 3}
    <Prep {step} {progress} />
  {:else if step === 2}
    <SeparateFlorets step={2} {progress} />
  {:else if step >= 4 && step <= 7}
    <Cook {step} {progress} />
  {:else if step === 8 || step === 9}
    <Roux step={step + 5} {progress} />
  {:else if step >= 10 && step <= 14}
    <Sauce {step} {progress} />
  {:else if step === 15 || step === 16}
    <Serve {step} {progress} />
  {/if}
</g>
