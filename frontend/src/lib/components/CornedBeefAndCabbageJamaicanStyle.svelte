<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './CornedBeefAndCabbageJamaicanStylePrep.svelte';
  import Garlic from './MeatballsInTomatoSauceWithMozzarellaAlliums.svelte';
  import Oil from './FavaFrittata.svelte';
  import Pan from './CornedBeefAndCabbageJamaicanStylePan.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493c31" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1 || step === 2}<Prep {step} {progress} />
  {:else if step === 3}<Garlic step={7} {progress} />
  {:else if step === 4}<Oil step={9} {progress} />
  {:else if step >= 5 && step <= 12}<Pan {step} {progress} />{/if}
</g>
