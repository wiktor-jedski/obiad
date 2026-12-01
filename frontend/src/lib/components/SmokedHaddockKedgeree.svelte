<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import MeltButter from './BeefPumpkinStewStart.svelte';
  import ChopParsley from './ShopskaSalad.svelte';
  import Prep from './SmokedHaddockKedgereePrep.svelte';
  import Rice from './SmokedHaddockKedgereeRice.svelte';
  import Fish from './SmokedHaddockKedgereeFish.svelte';
  import Eggs from './SmokedHaddockKedgereeEggs.svelte';
  import Finish from './SmokedHaddockKedgereeFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c31" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round">
  {#if step===1}<OnionPrep action="dice" {progress}/>
  {:else if step===2 || step===22}<Prep {step} {progress}/>
  {:else if step===3}<MeltButter step={5} {progress}/>
  {:else if step>=4 && step<=8}<Rice {step} {progress}/>
  {:else if (step>=9 && step<=11) || step===13}<Fish {step} {progress}/>
  {:else if step===12 || (step>=14 && step<=16)}<Eggs {step} {progress}/>
  {:else if step===20}<ChopParsley step={7} {progress}/>
  {:else if (step>=17 && step<=19) || step===21 || step===23 || step===24}<Finish {step} {progress}/>{/if}
</g>
