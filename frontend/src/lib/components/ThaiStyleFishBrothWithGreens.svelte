<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './ThaiStyleFishBrothWithGreensPrep.svelte';
  import Hob from './ThaiStyleFishBrothWithGreensHob.svelte';
  import Serve from './ThaiStyleFishBrothWithGreensServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===3 || step===6}
    <Prep {step} {progress}/>
  {:else if step===4 || step===5 || (step>=7 && step<=9)}
    <Hob {step} {progress}/>
  {:else if step===10 || step===11}
    <Serve {step} {progress}/>
  {/if}
</g>
