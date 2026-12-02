<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './NoodleBowlSaladPrep.svelte';
  import Noodles from './NoodleBowlSaladNoodles.svelte';
  import Garlic from './ChickenParmentierPrep.svelte';
  import Ginger from './SamlarKariKhmerRedCurryPrep.svelte';
  import Coriander from './KidneyBeanCurryPrep.svelte';
  import Finish from './NoodleBowlSaladFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#41382d" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===9}<Prep {step} {progress}/>
  {:else if step>=2 && step<=5}<Noodles {step} {progress}/>
  {:else if step===6}<Garlic step={8} {progress}/>
  {:else if step===7}<Ginger step={3} {progress}/>
  {:else if step===10}<Coriander step={2} {progress}/>
  {:else if step===8 || (step>=11 && step<=13)}<Finish {step} {progress}/>{/if}
</g>
