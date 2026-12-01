<svelte:options namespace="svg" />

<script lang="ts">
  import Preheat from './SalmonAndNoodleParcels.svelte';
  import RinseCapers from './SpaghettiAllaPuttanescaPrep.svelte';
  import Potatoes from './TunaNicoisePotatoes.svelte';
  import Eggs from './TunaNicoiseEggs.svelte';
  import Prep from './TunaNicoisePrep.svelte';
  import Salad from './TunaNicoiseSalad.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#41382f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<Preheat step={1} {progress}/>
  {:else if step>=2 && step<=5}<Potatoes {step} {progress}/>
  {:else if step>=6 && step<=10}<Eggs {step} {progress}/>
  {:else if step===11}<RinseCapers step={3} {progress}/>
  {:else if step===12 || step===14 || step===15}<Prep {step} {progress}/>
  {:else if step===13 || step===16 || step===17}<Salad {step} {progress}/>{/if}
</g>
