<svelte:options namespace="svg" />
<script lang="ts">
  import Cuts from './VietnameseGrilledPorkBunThitNuongCuts.svelte';
  import Marinade from './VietnameseGrilledPorkBunThitNuongMarinade.svelte';
  import Oven from './VietnameseGrilledPorkBunThitNuongOven.svelte';
  import Noodles from './VietnameseGrilledPorkBunThitNuongNoodles.svelte';
  import Serving from './VietnameseGrilledPorkBunThitNuongServing.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#44382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===11 || step===12}<Cuts {step} {progress}/>
  {:else if step===3 || step===4}<Marinade {step} {progress}/>
  {:else if (step>=5 && step<=7) || step===10}<Oven {step} {progress}/>
  {:else if step===8 || step===9}<Noodles {step} {progress}/>
  {:else if step===13 || step===14}<Serving {step} {progress}/>{/if}
</g>
