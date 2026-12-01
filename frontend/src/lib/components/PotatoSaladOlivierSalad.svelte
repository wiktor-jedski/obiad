<svelte:options namespace="svg" />
<script lang="ts">
  import Roots from './PotatoSaladOlivierSaladRoots.svelte';
  import Cuts from './PotatoSaladOlivierSaladCuts.svelte';
  import Pot from './PotatoSaladOlivierSaladPot.svelte';
  import Eggs from './EmpanadasChop.svelte';
  import Bowl from './PotatoSaladOlivierSaladBowl.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c31" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2}<Roots {step} {progress}/>
  {:else if step===3 || step===10 || step===11}<Cuts {step} {progress}/>
  {:else if (step>=4 && step<=7) || step===12}<Pot {step} {progress}/>
  {:else if step===8 || step===9}<Eggs step={step-3} {progress}/>
  {:else if step>=13 && step<=16}<Bowl {step} {progress}/>{/if}
</g>
