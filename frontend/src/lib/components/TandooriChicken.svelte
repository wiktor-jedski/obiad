<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './TandooriChickenPrep.svelte';
  import Marinade from './TandooriChickenMarinade.svelte';
  import Grill from './TandooriChickenGrill.svelte';
  import PeelGinger from './KidneyBeanCurryPrep.svelte';
  import CrushGarlic from './BlackBeansHotpotPrep.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#503d30" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===4 || step===7}<Prep {step} {progress}/>
  {:else if step===3 || step===5 || step===9 || step===10 || step===11}<Marinade {step} {progress}/>
  {:else if step===6}<PeelGinger step={1} {progress}/>
  {:else if step===8}<CrushGarlic step={2} {progress}/>
  {:else if step>=12 && step<=17}<Grill {step} {progress}/>{/if}
</g>
