<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './CarbonadaCriollaPrep.svelte';
  import Sear from './CarbonadaCriollaSear.svelte';
  import Hob from './CarbonadaCriollaHob.svelte';
  let {step,progress}:{step:number;progress:number} = $props();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Prep {step} {progress} />
  {:else if step===4}<Sear {progress} />
  {:else if step>=5 && step<=10}<Hob {step} {progress} />{/if}
</g>
