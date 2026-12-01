<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './TonkatsuPorkPrep.svelte';
  import PattayaFriedRice from './PattayaFriedRice.svelte';
  import Breading from './TonkatsuPorkBreading.svelte';
  import Frying from './TonkatsuPorkFrying.svelte';
  import Sauce from './TonkatsuPorkSauce.svelte';
  import Serve from './TonkatsuPorkServe.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g class:whisking={step===4 || step===13} stroke="#493c33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Prep {step} {progress} />
  {:else if step===4}<PattayaFriedRice step={11} {progress} />
  {:else if step>=5 && step<=9}<Breading {step} {progress} />
  {:else if step>=10 && step<=12}<Frying {step} {progress} />
  {:else if step===13}<Sauce {progress} />
  {:else if step===14 || step===15}<Serve {step} {progress} />{/if}
</g>

<style>
  .whisking :global(g[stroke="#342d27"] > path[fill="none"]:not([stroke])) {
    stroke: #a4b9bc;
  }
</style>
