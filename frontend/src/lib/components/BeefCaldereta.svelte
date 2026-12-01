<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './BeefCalderetaPrep.svelte';
  import BeefPrep from './BeefStewPrep.svelte';
  import Hob from './BeefCalderetaHob.svelte';
  import Pressure from './BeefCalderetaPressure.svelte';
  import Fry from './BeefCalderetaFry.svelte';
  import Mix from './BeefCalderetaMix.svelte';
  import Finish from './BeefCalderetaFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#483b31" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2}<Prep {step} {progress}/>
  {:else if step===3}<BeefPrep step={2} {progress}/>
  {:else if step>=4 && step<=8}<Hob {step} {progress}/>
  {:else if step===9 || step===11 || step===14}<Pressure {step} {progress}/>
  {:else if step===10}<Fry {progress}/>
  {:else if step===12 || step===13}<Mix {step} {progress}/>
  {:else if step>=15 && step<=17}<Finish {step} {progress}/>{/if}
</g>
