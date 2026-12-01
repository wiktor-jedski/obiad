<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './SweetAndSourChickenPrep.svelte';
  import Sear from './SweetAndSourChickenSear.svelte';
  import Finish from './SweetAndSourChickenFinish.svelte';
  import Serve from './SweetAndSourChickenServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#41382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=7}<Prep {step} {progress}/>
  {:else if step>=8 && step<=13}<Sear {step} {progress}/>
  {:else if step>=14 && step<=18}<Finish {step} {progress}/>
  {:else if step===19}<Serve {progress}/>{/if}
</g>
