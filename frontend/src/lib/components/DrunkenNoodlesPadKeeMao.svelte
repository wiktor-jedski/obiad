<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './DrunkenNoodlesPadKeeMaoPrep.svelte';
  import Cuts from './DrunkenNoodlesPadKeeMaoCuts.svelte';
  import BeefCut from './BeefStroganoffPrep.svelte';
  import WokPrep from './BeefAndBroccoliStirFryWokPrep.svelte';
  import Wok from './DrunkenNoodlesPadKeeMaoWok.svelte';
  let {step, progress}: {step:number; progress:number} = $props();
</script>

<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 3}<Prep {step} {progress}/>
  {:else if step === 4 || step === 5}<Cuts {step} {progress}/>
  {:else if step === 6}<g transform="translate(0 5)"><BeefCut step={4} {progress}/></g>
  {:else if step === 7}<WokPrep action="oil" {progress}/>
  {:else if step >= 8 && step <= 13}<Wok {step} {progress}/>{/if}
</g>
