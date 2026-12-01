<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import SeafoodPrep from './ArrozConGambasYCalamarPrep.svelte';
  import Pan from './ArrozConGambasYCalamarPan.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493e33" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1 || step === 3}
    <SeafoodPrep {step} {progress} />
  {:else if step === 2}
    <OnionPrep action="dice" {progress} />
  {:else if step >= 4 && step <= 13}
    <Pan {step} {progress} />
  {/if}
</g>
