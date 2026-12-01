<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './PanangChickenCurryKaengPanangGaiPrep.svelte';
  import Paste from './PanangChickenCurryKaengPanangGaiPaste.svelte';
  import Hob from './PanangChickenCurryKaengPanangGaiHob.svelte';
  import Serve from './PanangChickenCurryKaengPanangGaiServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>
<g stroke="#43382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if (step>=1 && step<=4) || (step>=8 && step<=10)}<Prep {step} {progress}/>
  {:else if step>=5 && step<=7}<Paste {step} {progress}/>
  {:else if step>=11 && step<=19}<Hob {step} {progress}/>
  {:else if step>=20 && step<=22}<Serve {step} {progress}/>{/if}
</g>
