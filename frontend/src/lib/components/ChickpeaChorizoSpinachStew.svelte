<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './ChickpeaChorizoSpinachStewPrep.svelte';
  import Pan from './ChickpeaChorizoSpinachStewPan.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493c33" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 4}<Prep {step} {progress} />
  {:else if step >= 5 && step <= 11}<Pan {step} {progress} />{/if}
</g>
