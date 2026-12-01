<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import OnionPan from './StuffedPeppersWithMincedMeatAndZucchiniPan.svelte';
  import Pepper from './ChiliConCarnePepper.svelte';
  import Prep from './ChiliConCarnePrep.svelte';
  import Pan from './ChiliConCarnePan.svelte';
  import Finish from './ChiliConCarneFinish.svelte';
  import { part } from './ZucchiniKitchen.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493a30" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    <OnionPrep action={progress < .38 ? 'peel' : 'dice'} progress={progress < .38 ? part(progress,0,.38) : part(progress,.38,1)} />
  {:else if step === 2}
    <OnionPan step={progress < .28 ? 9 : 10} progress={progress < .28 ? part(progress,0,.28) : part(progress,.28,1)} />
  {:else if step === 4 || step === 5 || step === 6 || step === 11}
    <Prep {step} {progress} />
  {:else if step === 10}
    <Pepper {progress} />
  {:else if step === 3 || (step >= 7 && step <= 9) || step === 12 || step === 13}
    <Pan {step} {progress} />
  {:else if step === 14 || step === 15}
    <Finish {step} {progress} />
  {/if}
</g>
