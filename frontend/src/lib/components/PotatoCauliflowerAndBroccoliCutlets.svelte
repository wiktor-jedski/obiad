<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './PotatoCauliflowerAndBroccoliCutletsPrep.svelte';
  import Mix from './PotatoCauliflowerAndBroccoliCutletsMix.svelte';
  import Fry from './PotatoCauliflowerAndBroccoliCutletsFry.svelte';
  import PotatoSaladPrep from './PotatoSaladPrep.svelte';
  import ZucchiniFrying from './ZucchiniFrying.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#3f392e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=9}<Prep {step} {progress}/>
  {:else if step===10}<PotatoSaladPrep step={4} {progress}/>
  {:else if step>=11 && step<=15}<Mix {step} {progress}/>
  {:else if step===16}<ZucchiniFrying step={18} {progress}/>
  {:else if step===17 || step===18}<Fry {step} {progress}/>{/if}
</g>
