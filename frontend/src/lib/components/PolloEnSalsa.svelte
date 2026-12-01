<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './PolloEnSalsaPrep.svelte';
  import Garlic from './BlackBeansHotpotPrep.svelte';
  import Saute from './PolloEnSalsaSaute.svelte';
  import Pressure from './PolloEnSalsaPressure.svelte';
  import Serve from './PolloEnSalsaServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c33" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<Prep {progress}/>
  {:else if step===2}<Garlic {step} {progress}/>
  {:else if step>=3 && step<=6}<Saute {step} {progress}/>
  {:else if step>=7 && step<=9}<Pressure {step} {progress}/>
  {:else if step===10}<Serve {progress}/>{/if}
</g>
