<svelte:options namespace="svg" />
<script lang="ts">
  import Preheat from './SalmonAndNoodleParcels.svelte';
  import Prep from './SquashLinguinePrep.svelte';
  import Roast from './SquashLinguineRoast.svelte';
  import Pasta from './SquashLinguinePasta.svelte';
  import Finish from './SquashLinguineFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

{#if step===1}
  <Preheat step={1} {progress}/>
{:else}
  <g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    {#if step===2||step===3}<Prep {step} {progress}/>
    {:else if step>=4&&step<=6}<Roast {step} {progress}/>
    {:else if step>=7&&step<=9}<Pasta {step} {progress}/>
    {:else if step>=10&&step<=14}<Finish {step} {progress}/>{/if}
  </g>
{/if}
