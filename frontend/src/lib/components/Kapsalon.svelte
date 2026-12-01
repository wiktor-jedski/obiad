<svelte:options namespace="svg" />

<script lang="ts">
  import { definitions } from './KapsalonFood.svelte';
  import KapsalonPrep from './KapsalonPrep.svelte';
  import KapsalonHob from './KapsalonHob.svelte';
  import KapsalonAssembly from './KapsalonAssembly.svelte';
  import KapsalonSalad from './KapsalonSalad.svelte';

  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

<g stroke="#493a2d" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
  {@render definitions(id)}
  {#if step===1 || step===8}
    <KapsalonPrep {id} {step} {progress}/>
  {:else if step===2 || step===3}
    <KapsalonHob {id} {step} {progress}/>
  {:else if (step>=4 && step<=7) || step===10 || step===11}
    <KapsalonAssembly {id} {step} {progress}/>
  {:else if step===9}
    <KapsalonSalad {progress}/>
  {/if}
</g>
