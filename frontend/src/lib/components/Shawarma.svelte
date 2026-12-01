<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './ShawarmaPrep.svelte';
  import Hob from './ShawarmaHob.svelte';
  import Cuts from './ShawarmaCuts.svelte';
  import Serve from './ShawarmaServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c30" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=6}<Prep {step} {progress}/>
  {:else if step>=7 && step<=10}<Hob {step} {progress}/>
  {:else if step===11 || step===12}<Cuts {step} {progress}/>
  {:else if step>=13 && step<=16}<Serve {step} {progress}/>{/if}
</g>
