<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './YakiUdonPrep.svelte';
  import Water from './YakiUdonWater.svelte';
  import Wok from './YakiUdonWok.svelte';
  import Serve from './YakiUdonServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#39352d" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<Prep {progress}/>
  {:else if step>=2 && step<=5}<Water {step} {progress}/>
  {:else if step>=6 && step<=11}<Wok {step} {progress}/>
  {:else if step===12}<Serve {progress}/>{/if}
</g>
