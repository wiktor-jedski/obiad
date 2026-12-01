<svelte:options namespace="svg" />

<script lang="ts">
  import ChickenPrep from './CurryRiceWithChickenPrep.svelte';
  import Chicken from './RisottoWithChickenSkillet.svelte';
  import Produce from './RisottoWithChickenProduce.svelte';
  import Risotto from './RisottoWithChickenRice.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#41382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}<g transform="translate(22 43) scale(.86)"><ChickenPrep step={3} {progress} /></g>
  {:else if step >= 2 && step <= 4}<Chicken {step} {progress} />
  {:else if step >= 5 && step <= 8}<Produce {step} {progress} />
  {:else if step >= 9 && step <= 18}<Risotto {step} {progress} />{/if}
</g>
