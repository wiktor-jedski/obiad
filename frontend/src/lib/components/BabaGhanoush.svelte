<svelte:options namespace="svg" />
<script lang="ts">
  import Grill from './BabaGhanoushGrill.svelte';
  import Flesh from './BabaGhanoushFlesh.svelte';
  import GarlicPress from './PaprikaCreamPorkStewPrep.svelte';
  import Mix from './BabaGhanoushMix.svelte';
  import Finish from './BabaGhanoushFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493e33" stroke-width="1.85" stroke-linejoin="round" stroke-linecap="round">
  {#if step>=1 && step<=5}<Grill {step} {progress}/>
  {:else if step===6 || step===7}<Flesh {step} {progress}/>
  {:else if step===8}<GarlicPress step={8} {progress}/>
  {:else if step>=9 && step<=12}<Mix {step} {progress}/>
  {:else if step>=13 && step<=16}<Finish {step} {progress}/>{/if}
</g>
