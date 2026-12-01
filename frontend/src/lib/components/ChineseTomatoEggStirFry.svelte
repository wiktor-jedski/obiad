<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './ChineseTomatoEggStirFryPrep.svelte';
  import Scallions from './PorkGyozaPrep.svelte';
  import Eggs from './ChineseTomatoEggStirFryEggs.svelte';
  import Finish from './ChineseTomatoEggStirFryFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#4a3b30" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<Prep {progress}/>
  {:else if step===2}<g transform="translate(4.8 24) scale(.97)"><Scallions step={1} {progress}/></g>
  {:else if step>=3 && step<=7}<Eggs {step} {progress}/>
  {:else if step>=8 && step<=12}<Finish {step} {progress}/>{/if}
</g>
