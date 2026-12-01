<svelte:options namespace="svg" />

<script lang="ts">
  import Cuts from './TiroleanDumplingsCuts.svelte';
  import HamDice from './PastaCasseroleWithHamDice.svelte';
  import Pan from './TiroleanDumplingsPan.svelte';
  import Bowl from './TiroleanDumplingsBowl.svelte';
  import Pot from './TiroleanDumplingsPot.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c30" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===5}<Cuts {step} {progress}/>
  {:else if step===2}<HamDice {progress}/>
  {:else if step===3 || step===4 || step===16 || step===17}<Pan {step} {progress}/>
  {:else if step>=6 && step<=10}<Bowl {step} {progress}/>
  {:else if step>=11 && step<=15}<Pot {step} {progress}/>{/if}
</g>
