<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './BelgianStoempPrep.svelte';
  import Pot from './BelgianStoempPot.svelte';
  import Pan from './BelgianStoempPan.svelte';
  import Serve from './BelgianStoempServe.svelte';
  import ButterScene from './RadishPiePan.svelte';
  import ParsleyScene from './ShopskaSalad.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c30" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">
  {#if step===1 || step===2 || step===5 || step===6}<Prep {step} {progress} />
  {:else if step===3 || step===4 || (step>=15 && step<=17)}<Pot {step} {progress} />
  {:else if step===7}<ButterScene step={11} {progress} />
  {:else if step>=8 && step<=13}<Pan {step} {progress} />
  {:else if step===14}<ParsleyScene step={7} {progress} />
  {:else if step===18 || step===19}<Serve {step} {progress} />{/if}
</g>
