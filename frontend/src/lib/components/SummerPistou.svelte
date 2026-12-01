<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './SummerPistouPrep.svelte';
  import Hob from './SummerPistouHob.svelte';
  import Finish from './SummerPistouFinish.svelte';
  import DrainBeans from './PorkCassouletFinish.svelte';
  import ChopGarlic from './BahiaStyleMoquecaPrawnStewPrep.svelte';
  import GrateParmesan from './GrilledCornWithGarlicMayoGratedCheesePrep.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g fill="none" stroke="#493c31" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===4}<Prep {step} {progress}/>
  {:else if step===3}<DrainBeans step={14} {progress}/>
  {:else if step===5}<ChopGarlic step={1} {progress}/>
  {:else if step===6}<GrateParmesan step={4} {progress}/>
  {:else if (step>=7 && step<=10) || step===13}<Hob {step} {progress}/>
  {:else if step===11 || step===12 || step===14 || step===15}<Finish {step} {progress}/>{/if}
</g>
