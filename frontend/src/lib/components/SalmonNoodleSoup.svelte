<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './SalmonNoodleSoupPrep.svelte';
  import JuiceLimes from './ThaiGreenChickenSoupJug.svelte';
  import Hob from './SalmonNoodleSoupHob.svelte';
  import Serve from './SalmonNoodleSoupServe.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1 || step === 2 || step === 4}
    <Prep {step} {progress}/>
  {:else if step === 3}
    <JuiceLimes step={12} {progress}/>
  {:else if step >= 5 && step <= 10}
    <Hob {step} {progress}/>
  {:else if step === 11 || step === 12}
    <Serve {step} {progress}/>
  {/if}
</g>
