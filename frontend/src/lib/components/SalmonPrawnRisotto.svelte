<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import Rice from './SalmonPrawnRisottoRice.svelte';
  import Lemon from './SalmonPrawnRisottoLemon.svelte';
  import Seafood from './SalmonPrawnRisottoSeafood.svelte';
  import Serve from './SalmonPrawnRisottoServe.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#41382d" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round">
  {#if step === 1}<OnionPrep action="dice" {progress} />
  {:else if (step >= 2 && step <= 6) || step === 9}<Rice {step} {progress} />
  {:else if step === 7 || step === 8}<Lemon {step} {progress} />
  {:else if step >= 10 && step <= 12}<Seafood {step} {progress} />
  {:else if step === 13 || step === 14}<Serve {step} {progress} />{/if}
</g>
