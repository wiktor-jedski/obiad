<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './RicePaperDumplingsPrep.svelte';
  import Filling from './RicePaperDumplingsFilling.svelte';
  import Wrap from './RicePaperDumplingsWrap.svelte';
  import Pan from './RicePaperDumplingsPan.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#413c30" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=9}<Prep {step} {progress}/>
  {:else if step>=10 && step<=12}<Filling {step} {progress}/>
  {:else if step>=13 && step<=18}<Wrap {step} {progress}/>
  {:else if step>=19 && step<=25}<Pan {step} {progress}/>{/if}
</g>
