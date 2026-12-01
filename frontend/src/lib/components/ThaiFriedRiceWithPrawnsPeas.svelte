<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './ThaiFriedRiceWithPrawnsPeasPrep.svelte';
  import Wok from './ThaiFriedRiceWithPrawnsPeasWok.svelte';
  import Serve from './ThaiFriedRiceWithPrawnsPeasServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#40392e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2}<Prep {step} {progress}/>
  {:else if step>=3 && step<=7}<Wok {step} {progress}/>
  {:else if step>=8 && step<=11}<Serve {step} {progress}/>{/if}
</g>
