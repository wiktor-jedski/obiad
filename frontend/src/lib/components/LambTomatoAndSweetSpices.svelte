<svelte:options namespace="svg" />
<script lang="ts">
  import Leaves from './LambTomatoAndSweetSpicesLeaves.svelte';
  import Grate from './LambTomatoAndSweetSpicesGrate.svelte';
  import Prep from './LambTomatoAndSweetSpicesPrep.svelte';
  import Mix from './LambTomatoAndSweetSpicesMix.svelte';
  import Wrap from './LambTomatoAndSweetSpicesWrap.svelte';
  import Braise from './LambTomatoAndSweetSpicesBraise.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>
<g stroke="#493c33" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Leaves {step} {progress}/>
  {:else if step===4 || step===7}<Grate {step} {progress}/>
  {:else if step===5 || step===9 || step===10 || step===14}<Prep {step} {progress}/>
  {:else if step===6 || step===8 || step===11 || step===12}<Mix {step} {progress}/>
  {:else if step===13 || (step>=15 && step<=18)}<Wrap {step} {progress}/>
  {:else if step>=19 && step<=25}<Braise {step} {progress}/>{/if}
</g>
