<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './SamlarKariKhmerRedCurryPrep.svelte';
  import Pot from './SamlarKariKhmerRedCurryPot.svelte';
  import Serve from './SamlarKariKhmerRedCurryServe.svelte';
  let { step, progress }: { step:number; progress:number } = $props();
</script>

<g stroke="#43382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 6}<Prep {step} {progress} />
  {:else if step >= 7 && step <= 18}<Pot {step} {progress} />
  {:else if step === 19}<Serve {progress} />{/if}
</g>
