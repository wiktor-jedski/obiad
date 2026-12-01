<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './CevapiSausagesPrep.svelte';
  import Shape from './CevapiSausagesShape.svelte';
  import Cook from './CevapiSausagesCook.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#433b31" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 4}<Prep {step} {progress} />
  {:else if step >= 5 && step <= 7}<Shape {step} {progress} />
  {:else if step >= 8 && step <= 10}<Cook {step} {progress} />{/if}
</g>
