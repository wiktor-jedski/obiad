<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './ChickenMarengoPrep.svelte';
  import Hob from './ChickenMarengoHob.svelte';
  import Serve from './ChickenMarengoServe.svelte';
  import Parsley from './ShopskaSalad.svelte';
  import { casserole } from './BeefBourguignonFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { definitions, stew } from './ChickenMarengoFood.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{@render definitions(id)}
<g stroke="#49392f" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2}<Prep {step} {progress}/>
  {:else if step>=3 && step<=9}<Hob {step} {progress} {id}/>
  {:else if step===10}
    <g transform="translate(49 35) scale(.27)">
      <g transform="translate(-160 -93)">{@render casserole(.24)}</g>
      {@render stew(id)}
      <g transform="scale(1.046 .94) translate(-146 -120)">{@render cover(0,.72)}</g>
      {@render steam(-70,-12,progress)}
    </g>
    <g transform="translate(28 21) scale(.91)"><Parsley step={7} {progress}/></g>
  {:else if step===11 || step===12}<Serve {step} {progress} {id}/>{/if}
</g>
