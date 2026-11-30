<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './ZucchiniLecsoPrep.svelte';
  import Dice from './ZucchiniLecsoDice.svelte';
  import Tomatoes from './ZucchiniLecsoTomatoes.svelte';
  import Pan from './ZucchiniLecsoPan.svelte';
  import Pot from './ZucchiniLecsoPot.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if (step >= 1 && step <= 4) || step === 15}<Prep {step} {progress} />
  {:else if step === 5}<Dice {progress} />
  {:else if step >= 6 && step <= 8}<Tomatoes {step} {progress} />
  {:else if step >= 9 && step <= 11}<Pan {step} {progress} />
  {:else if step >= 12 && step <= 18}<Pot {step} {progress} />{/if}
</g>
