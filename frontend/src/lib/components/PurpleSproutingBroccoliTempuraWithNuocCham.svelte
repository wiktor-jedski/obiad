<svelte:options namespace="svg" />
<script lang="ts">
  import ChilliPrep from './RosemaryBraisedRedCabbageWithKabanosPrep.svelte';
  import Prep from './PurpleSproutingBroccoliTempuraWithNuocChamPrep.svelte';
  import Fry from './PurpleSproutingBroccoliTempuraWithNuocChamFry.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===2}<ChilliPrep step={3} {progress}/>
  {:else if step===1 || step===3 || step===4 || step===5 || step===7}<Prep {step} {progress}/>
  {:else if step===6 || (step>=8 && step<=11)}<Fry {step} {progress}/>{/if}
</g>
