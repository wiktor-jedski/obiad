<svelte:options namespace="svg" />
<script lang="ts">
  import Bowls from './ProvencalOmeletteCakeBowls.svelte';
  import Prep from './ProvencalOmeletteCakePrep.svelte';
  import Pan from './ProvencalOmeletteCakePan.svelte';
  import Filling from './ProvencalOmeletteCakeFilling.svelte';
  import Tin from './ProvencalOmeletteCakeTin.svelte';
  import Serve from './ProvencalOmeletteCakeServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493e33" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===7 || step===12 || step===14}<Bowls {step} {progress}/>
  {:else if step===3 || step===4 || (step>=8 && step<=11)}<Prep {step} {progress}/>
  {:else if step===5 || step===6 || step===13 || (step>=15 && step<=20)}<Pan {step} {progress}/>
  {:else if step>=21 && step<=23}<Filling {step} {progress}/>
  {:else if step>=24 && step<=28}<Tin {step} {progress}/>
  {:else if step===29 || step===30}<Serve {step} {progress}/>{/if}
</g>
