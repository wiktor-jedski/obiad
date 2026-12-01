<svelte:options namespace="svg" />
<script lang="ts">
  import Shellfish from './FishStewWithRouilleShellfish.svelte';
  import Stock from './FishStewWithRouilleStock.svelte';
  import Prep from './FishStewWithRouillePrep.svelte';
  import Hob from './FishStewWithRouilleHob.svelte';
  import Stew from './FishStewWithRouilleStew.svelte';
  import Serve from './FishStewWithRouilleServe.svelte';
  import CutCod from './FishInGreekStyleFish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c31" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===18 || step===19}<Shellfish {step} {progress}/>
  {:else if step>=3 && step<=6}<Stock {step} {progress}/>
  {:else if step===7 || (step>=9 && step<=13)}<Prep {step} {progress}/>
  {:else if step===8 || (step>=14 && step<=17)}<Hob {step} {progress}/>
  {:else if step===20}<CutCod step={15} {progress}/>
  {:else if step>=21 && step<=25}<Stew {step} {progress}/>
  {:else if step===26 || step===27}<Serve {step} {progress}/>{/if}
</g>
