<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import PepperPrep from './SweetAndSourChickenPrep.svelte';
  import StockPrep from './VenetianDuckRaguPrep.svelte';
  import Cuts from './VegetarianCasseroleCuts.svelte';
  import Pan from './VegetarianCasserolePan.svelte';
  import Serve from './VegetarianCasseroleServe.svelte';
  let {step, progress}: {step:number; progress:number} = $props();
</script>

<g stroke="#45392d" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<OnionPrep action="dice" {progress}/>
  {:else if step===2 || step===3 || step===5}<Cuts {step} {progress}/>
  {:else if step===4}<PepperPrep step={4} {progress}/>
  {:else if step===6}<StockPrep step={4} {progress}/>
  {:else if step>=7 && step<=12}<Pan {step} {progress}/>
  {:else if step===13}<Serve {progress}/>{/if}
</g>
