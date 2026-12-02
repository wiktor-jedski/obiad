<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './BeefPhoPrep.svelte';
  import Steak from './BeefPhoSteak.svelte';
  import Stock from './BeefPhoStock.svelte';
  import Serve from './BeefPhoServe.svelte';
  import Lime from './SamlarKariKhmerRedCurryPrep.svelte';
  import RiceNoodles from './PadSeeEwPrep.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#43392e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || (step>=4 && step<=6) || step===12 || step===13 || step===16}<Stock {step} {progress}/>
  {:else if step===2 || step===3 || step===10}<Prep {step} {progress}/>
  {:else if step>=7 && step<=9}<Steak {step} {progress}/>
  {:else if step===11}<Lime step={5} {progress}/>
  {:else if step===14}<RiceNoodles step={2} {progress}/>
  {:else if step===15 || (step>=17 && step<=19)}<Serve {step} {progress}/>{/if}
</g>
