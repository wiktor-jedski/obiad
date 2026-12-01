<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './ThaiCoconutVegBrothPrep.svelte';
  import Tomatoes from './ChickenLiverWithChickpeasPrep.svelte';
  import Coriander from './LaksaKingPrawnNoodlesPrep.svelte';
  import Hob from './ThaiCoconutVegBrothHob.svelte';
  import Serve from './ThaiCoconutVegBrothServe.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1 || step === 2 || step === 4}
    <Prep {step} {progress}/>
  {:else if step === 3}
    <Tomatoes step={6} {progress}/>
  {:else if step === 5}
    <Coriander step={2} {progress}/>
  {:else if step >= 6 && step <= 10}
    <Hob {step} {progress}/>
  {:else if step === 11 || step === 12}
    <Serve {step} {progress}/>
  {/if}
</g>
