<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './KaspressknodelCheeseDumplingsPrep.svelte';
  import Mix from './KaspressknodelCheeseDumplingsMix.svelte';
  import Finish from './KaspressknodelCheeseDumplingsFinish.svelte';
  import TiroleanDumplingsCuts from './TiroleanDumplingsCuts.svelte';
  import OnionPrep from './OnionPrep.svelte';

  let {step, progress}: {step:number; progress:number} = $props();
</script>

<g stroke="#423a30" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===4}<Prep {step} {progress}/>
  {:else if step===2}<g transform="translate(6.4 25) scale(.96)"><TiroleanDumplingsCuts step={5} progress={.60*progress}/></g>
  {:else if step===3 || step===5 || (step>=7 && step<=9)}<Mix {step} {progress}/>
  {:else if step===6}<OnionPrep action="dice" {progress}/>
  {:else if step>=10 && step<=13}<Finish {step} {progress}/>{/if}
</g>
