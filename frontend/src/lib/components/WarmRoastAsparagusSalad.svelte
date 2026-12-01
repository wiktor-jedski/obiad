<svelte:options namespace="svg" />

<script lang="ts">
  import SalmonAndNoodleParcels from './SalmonAndNoodleParcels.svelte';
  import Prep from './WarmRoastAsparagusSaladPrep.svelte';
  import Tray from './WarmRoastAsparagusSaladTray.svelte';
  import Pot from './WarmRoastAsparagusSaladPot.svelte';
  import Dressing from './WarmRoastAsparagusSaladDressing.svelte';
  import Serve from './WarmRoastAsparagusSaladServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    <SalmonAndNoodleParcels step={1} {progress}/>
  {:else if step===2 || step===4 || step===8 || step===17}
    <Prep {step} {progress}/>
  {:else if step===3 || step===5 || step===6 || step===7 || (step>=9 && step<=11)}
    <Tray {step} {progress}/>
  {:else if step===12 || step===16}
    <Pot {step} {progress}/>
  {:else if step===13 || step===14 || step===18}
    <Dressing {step} {progress}/>
  {:else if step===15 || step===19}
    <Serve {step} {progress}/>
  {/if}
</g>
