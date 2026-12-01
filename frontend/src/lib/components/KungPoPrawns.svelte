<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './KungPoPrawnsPrep.svelte';
  import Ginger from './SamlarKariKhmerRedCurryPrep.svelte';
  import Garlic from './KatsuVegetables.svelte';
  import Wok from './KungPoPrawnsWok.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c31" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=5}<Prep {step} {progress}/>
  {:else if step===6}<Ginger step={3} {progress}/>
  {:else if step===7}<Garlic step={3} {progress}/>
  {:else if step>=8 && step<=14}<Wok {step} {progress}/>{/if}
</g>
