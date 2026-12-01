<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './DalFryPrep.svelte';
  import ChoppedGreenChili from './ChickenTikkaMasalaPrep.svelte';
  import ShreddedGinger from './SamlarKariKhmerRedCurryPrep.svelte';
  import Spices from './DalFrySpices.svelte';
  import Finish from './DalFryFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#41382d" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Prep {step} {progress}/>
  {:else if step===5}<ChoppedGreenChili step={2} {progress}/>
  {:else if step===6}<ShreddedGinger step={3} {progress}/>
  {:else if step>=7 && step<=11}<Spices {step} {progress}/>
  {:else if step>=12 && step<=14}<Finish {step} {progress}/>{/if}
</g>
