<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './TraditionalCroatianGoulashPrep.svelte';
  import Sear from './TraditionalCroatianGoulashSear.svelte';
  import Hob from './TraditionalCroatianGoulashHob.svelte';
  import Serve from './TraditionalCroatianGoulashServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if (step>=1 && step<=4) || (step>=8 && step<=10)}<Prep {step} {progress}/>
  {:else if step>=5 && step<=7}<Sear {step} {progress}/>
  {:else if step>=11 && step<=17}<Hob {step} {progress}/>
  {:else if step===18 || step===19}<Serve {step} {progress}/>{/if}
</g>
