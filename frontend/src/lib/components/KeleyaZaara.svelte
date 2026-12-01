<svelte:options namespace="svg" />
<script lang="ts">
  import OnionAndParsley from './KeleyaZaaraPrep.svelte';
  import Lemon from './SmokedHaddockKedgereePrep.svelte';
  import Lamb from './IrishStewLamb.svelte';
  import Pan from './KeleyaZaaraPan.svelte';
  import Serve from './KeleyaZaaraServe.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#483c33" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round">
  {#if step === 1}<OnionAndParsley {progress} />
  {:else if step === 2}<Lemon step={22} {progress} />
  {:else if step === 3}<Lamb step={12} {progress} />
  {:else if step >= 4 && step <= 12}<Pan {step} {progress} />
  {:else if step === 13 || step === 14}<Serve {step} {progress} />{/if}
</g>
