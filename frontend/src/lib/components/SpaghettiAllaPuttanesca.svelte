<svelte:options namespace="svg" />

<script lang="ts">
  import OssobucoPrep from './OssobucoPrep.svelte';
  import ShopskaSalad from './ShopskaSalad.svelte';
  import Prep from './SpaghettiAllaPuttanescaPrep.svelte';
  import Sauce from './SpaghettiAllaPuttanescaSauce.svelte';
  import Pasta from './SpaghettiAllaPuttanescaPasta.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}<OssobucoPrep step={4} {progress} />
  {:else if step >= 2 && step <= 5}<Prep {step} {progress} />
  {:else if step >= 6 && step <= 9}<Sauce {step} {progress} />
  {:else if step === 11}<g transform="translate(10 15) scale(.94)"><ShopskaSalad step={7} {progress} /></g>
  {:else if step === 10 || (step >= 12 && step <= 15)}<Pasta {step} {progress} />{/if}
</g>
