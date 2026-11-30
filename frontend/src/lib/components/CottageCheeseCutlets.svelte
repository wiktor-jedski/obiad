<svelte:options namespace="svg" />

<script lang="ts">
  import PotatoSaladPrep from './PotatoSaladPrep.svelte';
  import ZucchiniFrying from './ZucchiniFrying.svelte';
  import CottageCheeseCutletsBowl from './CottageCheeseCutletsBowl.svelte';
  import CottageCheeseCutletsPan from './CottageCheeseCutletsPan.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#37372d" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    <PotatoSaladPrep step={4} {progress} />
  {:else if step >= 2 && step <= 4}
    <CottageCheeseCutletsBowl {step} {progress} />
  {:else if step === 5}
    <ZucchiniFrying step={18} {progress} />
  {:else if step >= 6 && step <= 8}
    <CottageCheeseCutletsPan {step} {progress} />
  {/if}
</g>
