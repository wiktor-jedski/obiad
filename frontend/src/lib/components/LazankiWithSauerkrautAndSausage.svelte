<svelte:options namespace="svg" />

<script lang="ts">
  import Water from './LazankiWithSauerkrautAndSausageWater.svelte';
  import Prep from './LazankiWithSauerkrautAndSausagePrep.svelte';
  import Hob from './LazankiWithSauerkrautAndSausageHob.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#43392e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===3 || step===7 || step===8 || step===15}
    <Prep {step} {progress} />
  {:else if step===1 || step===2 || (step>=4 && step<=6) || step===13 || step===14 || step===19}
    <Water {step} {progress} />
  {:else if (step>=9 && step<=12) || (step>=16 && step<=18) || (step>=20 && step<=22)}
    <Hob {step} {progress} />
  {/if}
</g>
