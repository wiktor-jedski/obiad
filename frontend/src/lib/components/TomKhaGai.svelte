<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './TomKhaGaiPrep.svelte';
  import Hob from './TomKhaGaiHob.svelte';
  import Finish from './TomKhaGaiFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>
<g stroke="#423b31" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=7}<Prep {step} {progress}/>
  {:else if step>=8 && step<=13}<Hob {step} {progress}/>
  {:else if step>=14 && step<=17}<Finish {step} {progress}/>{/if}
</g>
