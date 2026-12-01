<svelte:options namespace="svg" />
<script lang="ts">
  import Preheat from './FennelDauphinoise.svelte';
  import SoupPrep from './SoupPrep.svelte';
  import Prep from './StuffedLambTomatoesPrep.svelte';
  import Chop from './StuffedLambTomatoesChop.svelte';
  import Pan from './StuffedLambTomatoesPan.svelte';
  import Tray from './StuffedLambTomatoesTray.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g fill="none" stroke="#483b31" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<Preheat step={1} {progress}/>
  {:else if step===2 || step===3 || step===5}<Prep {step} {progress}/>
  {:else if step===4 || step===13}<Chop herbs={step===13} {progress}/>
  {:else if step===7}<SoupPrep step={1} {progress}/>
  {:else if (step>=8 && step<=12) || step===14}<Pan {step} {progress}/>
  {:else if step===6 || (step>=15 && step<=21)}<Tray {step} {progress}/>{/if}
</g>
