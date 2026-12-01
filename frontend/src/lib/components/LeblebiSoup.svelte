<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import HeatOliveOil from './BrunLapskausNorwegianBeefVegetableStew.svelte';
  import Prep from './LeblebiSoupPrep.svelte';
  import Hob from './LeblebiSoupHob.svelte';
  import Spices from './LeblebiSoupSpices.svelte';
  import Serve from './LeblebiSoupServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===5}<Prep {step} {progress}/>
  {:else if step===2}<OnionPrep action="dice" {progress}/>
  {:else if step===3}<HeatOliveOil step={1} {progress}/>
  {:else if step>=8 && step<=10}<Spices {step} {progress}/>
  {:else if step===14}<Serve {progress}/>
  {:else if step===4 || step===6 || step===7 || (step>=11 && step<=13)}<Hob {step} {progress}/>{/if}
</g>
