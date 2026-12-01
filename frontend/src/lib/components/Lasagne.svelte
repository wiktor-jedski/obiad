<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './LasagnePrep.svelte';
  import Hob from './LasagneHob.svelte';
  import Assemble from './LasagneAssemble.svelte';
  import Preheat from './SalmonAndNoodleParcels.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===4}<Prep {step} {progress}/>
  {:else if step===3 || (step>=5 && step<=13)}<Hob {step} {progress}/>
  {:else if step===14}<Preheat step={1} {progress}/>
  {:else if step>=15 && step<=25}<Assemble {step} {progress}/>{/if}
</g>
