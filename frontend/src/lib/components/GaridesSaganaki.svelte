<svelte:options namespace="svg" />
<script lang="ts">
  import Prawns from './GaridesSaganakiPrawns.svelte';
  import Prep from './GaridesSaganakiPrep.svelte';
  import Garlic from './FalafelPitaPrep.svelte';
  import Pan from './GaridesSaganakiPan.svelte';
  import Serve from './GaridesSaganakiServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c31" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===8}<Prawns {step} {progress}/>
  {:else if step===3 || step===9}<Prep {step} {progress}/>
  {:else if step===4}<Garlic step={4} {progress}/>
  {:else if step===5 || step===6 || step===7 || step===10 || step===11 || step===13}<Pan {step} {progress}/>
  {:else if step===12 || step===14}<Serve {step} {progress}/>{/if}
</g>
