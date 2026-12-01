<svelte:options namespace="svg" />
<script lang="ts">
  import Garlic from './GambasAlAjillo.svelte';
  import Parsley from './ShopskaSalad.svelte';
  import Oil from './ChickenLiverWithChickpeasPan.svelte';
  import Pan from './GarlickyPrawnsWithSherryPan.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493c32" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}<Garlic step={4} {progress} />
  {:else if step === 2}<g transform="translate(0 17)"><Parsley step={7} {progress} /></g>
  {:else if step === 3}<Oil step={7} {progress} />
  {:else if step >= 4 && step <= 7}<Pan {step} {progress} />{/if}
</g>
