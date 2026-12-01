<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './StirFriedChickenWithChilliesBasilPrep.svelte';
  import Wok from './StirFriedChickenWithChilliesBasilWok.svelte';
  import Shallots from './ChickenInChineseStyleWithPeanutsAlliums.svelte';
  import Thighs from './ChickenFriedRiceCuts.svelte';
  import HeatOil from './ChickenFriedRiceFry.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#41382d" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===3 || step===4}<Prep {step} {progress}/>
  {:else if step===2}<Shallots step={5} progress={.27+.73*progress}/>
  {:else if step===5}<Thighs step={2} {progress}/>
  {:else if step===6}<HeatOil step={8} {progress}/>
  {:else if step>=7 && step<=14}<Wok {step} {progress}/>{/if}
</g>
