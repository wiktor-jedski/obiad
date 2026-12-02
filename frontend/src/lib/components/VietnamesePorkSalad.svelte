<svelte:options namespace="svg" />
<script lang="ts">
  import Dressing from './VietnamesePorkSaladDressing.svelte';
  import Vegetables from './VietnamesePorkSaladVegetables.svelte';
  import Pork from './VietnamesePorkSaladPork.svelte';
  import Serve from './VietnamesePorkSaladServe.svelte';
  import Toast from './RicePaperDumplingsPrep.svelte';
  import Griddle from './CurryKebabs.svelte';
  import Preheat from './SalmonAndNoodleParcels.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c30" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===4 || (step>=19 && step<=23)}<Vegetables {step} {progress}/>
  {:else if step===7}<Toast step={9} {progress}/>
  {:else if step>=1 && step<=9}<Dressing {step} {progress}/>
  {:else if step===10}<Griddle step={5} {progress}/>
  {:else if step===11}<Preheat step={1} {progress}/>
  {:else if step>=12 && step<=18}<Pork {step} {progress}/>
  {:else if step>=24 && step<=26}<Serve {step} {progress}/>{/if}
</g>
