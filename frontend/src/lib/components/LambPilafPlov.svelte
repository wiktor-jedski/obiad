<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './LambPilafPlovPrep.svelte';
  import Cuts from './LambPilafPlovCuts.svelte';
  import Hob from './LambPilafPlovHob.svelte';
  import Finish from './LambPilafPlovFinish.svelte';
  import GarlicPress from './PaprikaCreamPorkStewPrep.svelte';
  import MeltButter from './BeefPumpkinStewStart.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===10 || step===12}
    <Prep {step} {progress}/>
  {:else if step===3 || step===11}
    <Cuts {step} {progress}/>
  {:else if step===4}
    <GarlicPress step={8} {progress}/>
  {:else if step===5}
    <MeltButter step={5} {progress}/>
  {:else if (step>=6 && step<=9) || (step>=13 && step<=17)}
    <Hob {step} {progress}/>
  {:else if step===18 || step===19}
    <Finish {step} {progress}/>
  {/if}
</g>
