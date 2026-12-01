<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './NuttyChickenCurryPrep.svelte';
  import Processor from './NuttyChickenCurryProcessor.svelte';
  import Oil from './RiceWithMincedMeatAndBroccoli.svelte';
  import Pan from './NuttyChickenCurryPan.svelte';
  import Serve from './NuttyChickenCurryServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#41382d" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
  {#if step===4}<Processor {progress}/>
  {:else if step>=1 && step<=5}<Prep {step} {progress}/>
  {:else if step===6}<Oil step={7} {progress}/>
  {:else if step>=7 && step<=12}<Pan {step} {progress}/>
  {:else if step===13}<Serve {progress}/>{/if}
</g>
