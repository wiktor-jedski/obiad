<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './BlackBeansHotpotPrep.svelte';
  import Pressure from './BlackBeansHotpotPressure.svelte';
  import Finish from './BlackBeansHotpotFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2}<Prep {step} {progress} />
  {:else if step>=3 && step<=8}<Pressure {step} {progress} />
  {:else if step===9 || step===10}<Finish {step} {progress} />{/if}
</g>
