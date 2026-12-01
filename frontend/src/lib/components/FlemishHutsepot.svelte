<svelte:options namespace="svg" />

<script lang="ts">
  import Roots from './FlemishHutsepotRoots.svelte';
  import Leek from './FlemishHutsepotLeek.svelte';
  import Hob from './FlemishHutsepotHob.svelte';
  import Serve from './FlemishHutsepotServe.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493c32" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || (step>=5 && step<=7)}<Roots {step} {progress} />
  {:else if step>=8 && step<=10}<Leek {step} {progress} />
  {:else if step===14 || step===18 || step===19}<Serve {step} {progress} />
  {:else if step===3 || step===4 || (step>=11 && step<=17)}<Hob {step} {progress} />{/if}
</g>
