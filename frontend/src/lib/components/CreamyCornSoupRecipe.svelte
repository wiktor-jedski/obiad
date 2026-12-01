<svelte:options namespace="svg" />

<script lang="ts">
  import PotatoPeel from './PierogiFilling.svelte';
  import PotatoDice from './PotatoMoussakaRecipePrep.svelte';
  import Prep from './CreamyCornSoupRecipePrep.svelte';
  import Pot from './CreamyCornSoupRecipePot.svelte';
  import Blender from './CreamyCornSoupRecipeBlender.svelte';
  import Serve from './CreamyCornSoupRecipeServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#41382d" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<PotatoPeel step={1} {progress}/>
  {:else if step===2}<PotatoDice step={3} {progress}/>
  {:else if step>=3 && step<=6}<Prep {step} {progress}/>
  {:else if (step>=7 && step<=9) || step===12 || step===13}<Pot {step} {progress}/>
  {:else if step===10 || step===11}<Blender {step} {progress}/>
  {:else if step>=14 && step<=16}<Serve {step} {progress}/>{/if}
</g>
