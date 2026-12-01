<svelte:options namespace="svg" />
<script lang="ts">
  import Chilli from './ChilliPrawnLinguinePrep.svelte';
  import Garlic from './ChickenParmentierPrep.svelte';
  import Carrots from './JamaicanSteamedCabbageCarrots.svelte';
  import Coriander from './LaksaKingPrawnNoodlesPrep.svelte';
  import Cuts from './SteakVietnameseNoodleSaladCuts.svelte';
  import Dressing from './SteakVietnameseNoodleSaladDressing.svelte';
  import Noodles from './SteakVietnameseNoodleSaladNoodles.svelte';
  import Steak from './SteakVietnameseNoodleSaladSteak.svelte';
  import Serve from './SteakVietnameseNoodleSaladServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#41382d" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<Chilli step={5} {progress}/>
  {:else if step===2 || step===7}<Cuts {step} {progress}/>
  {:else if step===3}<Garlic step={8} {progress}/>
  {:else if step===4 || step===5}<Dressing {step} {progress}/>
  {:else if step===6}<Carrots progress={.34+.66*progress}/>
  {:else if step===8}<Coriander step={2} {progress}/>
  {:else if step>=9 && step<=11}<Noodles {step} {progress}/>
  {:else if step>=13 && step<=17}<Steak {step} {progress}/>
  {:else if step===12 || step===18 || step===19}<Serve {step} {progress}/>{/if}
</g>
