<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './VenetianDuckRaguPrep.svelte';
  import Hob from './VenetianDuckRaguHob.svelte';
  import Braise from './VenetianDuckRaguBraise.svelte';
  import Pull from './VenetianDuckRaguPull.svelte';
  import Pasta from './VenetianDuckRaguPasta.svelte';
  import Finish from './VenetianDuckRaguFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#504035" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Prep {step} {progress}/>
  {:else if step>=5 && step<=9}<Hob {step} {progress}/>
  {:else if step>=10 && step<=13}<Braise {step} {progress}/>
  {:else if step===14 || step===15}<Pull {step} {progress}/>
  {:else if step===17 || step===18}<Pasta {step} {progress}/>
  {:else if step===16 || step===19 || step===20}<Finish {step} {progress}/>{/if}
</g>
