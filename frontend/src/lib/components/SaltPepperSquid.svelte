<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './SaltPepperSquidPrep.svelte';
  import Mix from './SaltPepperSquidMix.svelte';
  import Fry from './SaltPepperSquidFry.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493e33" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===4 || step===8}
    <Prep {step} {progress}/>
  {:else if step===3 || step===5 || step===6 || step===7 || step===10}
    <Mix {step} {progress}/>
  {:else if step===9 || (step>=11 && step<=13)}
    <Fry {step} {progress}/>
  {/if}
</g>
