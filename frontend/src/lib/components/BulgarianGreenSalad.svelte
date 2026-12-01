<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './BulgarianGreenSaladPrep.svelte';
  import Bowl from './BulgarianGreenSaladBowl.svelte';
  import PotatoSaladPrep from './PotatoSaladPrep.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 3}
    <Prep {step} {progress} />
  {:else if step === 4}
    <PotatoSaladPrep step={4} {progress} />
  {:else if step >= 5 && step <= 9}
    <Bowl {step} {progress} />
  {/if}
</g>
