<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './FettucineAlfredoPrep.svelte';
  import ChopParsley from './ShopskaSalad.svelte';
  import Pasta from './FettucineAlfredoPasta.svelte';
  import Finish from './FettucineAlfredoFinish.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#483c30" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">
  {#if step>=1 && step<=3}<Prep {step} {progress} />
  {:else if step===4}<g transform="translate(8 19) scale(.95)"><ChopParsley step={7} {progress} /></g>
  {:else if step>=5 && step<=8}<Pasta {step} {progress} />
  {:else if step>=9 && step<=12}<Finish {step} {progress} />{/if}
</g>
