<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './JamaicanPepperShrimpPrep.svelte';
  import Pan from './JamaicanPepperShrimpPan.svelte';
  import Serve from './JamaicanPepperShrimpServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493d32" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Prep {step} {progress} />
  {:else if step>=4 && step<=9}<Pan {step} {progress} />
  {:else if step===10 || step===11}<Serve {step} {progress} />{/if}
</g>
