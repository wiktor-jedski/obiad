<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './EasyWhiteBeanSoupPrep.svelte';
  import Hob from './EasyWhiteBeanSoupHob.svelte';
  import Finish from './EasyWhiteBeanSoupFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493b33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Prep {step} {progress} />
  {:else if (step>=5 && step<=9) || step===13 || step===14}<Hob {step} {progress} />
  {:else if (step>=10 && step<=12) || step===15}<Finish {step} {progress} />{/if}
</g>
