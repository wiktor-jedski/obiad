<svelte:options namespace="svg" />

<script lang="ts">
  import { definitions } from './PastaWithStrawberriesFood.svelte';
  import Prep from './PastaWithStrawberriesPrep.svelte';
  import Blend from './PastaWithStrawberriesBlend.svelte';
  import Serving from './PastaWithStrawberriesServing.svelte';
  import PastaWater from './LazankiWithSauerkrautAndSausageWater.svelte';
  let { step, progress }:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{@render definitions(id)}
<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Prep {id} {step} {progress} />
  {:else if step===4}<Blend {id} {progress} />
  {:else if step===5 || step===6}<PastaWater step={step===5?13:14} {progress} />
  {:else if step>=7 && step<=9}<Serving {id} {step} {progress} />{/if}
</g>
