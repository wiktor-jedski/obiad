<svelte:options namespace="svg" />
<script lang="ts">
  import Stock from './SnertDutchSplitPeaSoupStock.svelte';
  import Prep from './SnertDutchSplitPeaSoupPrep.svelte';
  import Carving from './SnertDutchSplitPeaSoupCarving.svelte';
  import Hob from './SnertDutchSplitPeaSoupHob.svelte';
  import Serve from './SnertDutchSplitPeaSoupServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g fill="none" stroke="#493c31" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if (step>=1 && step<=3) || step===8}<Stock {step} {progress}/>
  {:else if step>=4 && step<=7}<Prep {step} {progress}/>
  {:else if step===9 || step===10 || step===15}<Carving {step} {progress}/>
  {:else if (step>=11 && step<=14) || (step>=16 && step<=18)}<Hob {step} {progress}/>
  {:else if step===19}<Serve {progress}/>{/if}
</g>
