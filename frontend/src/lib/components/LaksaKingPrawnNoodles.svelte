<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './LaksaKingPrawnNoodlesPrep.svelte';
  import Broth from './LaksaKingPrawnNoodlesBroth.svelte';
  import Stock from './LaksaKingPrawnNoodlesStock.svelte';
  import Simmer from './LaksaKingPrawnNoodlesSimmer.svelte';
  import Serve from './LaksaKingPrawnNoodlesServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c31" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Prep {step} {progress}/>
  {:else if step===6}<Stock {progress}/>
  {:else if step>=4 && step<=9}<Broth {step} {progress}/>
  {:else if step>=10 && step<=13}<Simmer {step} {progress}/>
  {:else if step===14}<Serve {progress}/>{/if}
</g>
