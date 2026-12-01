<svelte:options namespace="svg" />
<script lang="ts">
  import Scallions from './ChickenFriedRiceCuts.svelte';
  import Prep from './ThaiPorkPeanutCurryPrep.svelte';
  import Pan from './ThaiPorkPeanutCurryPan.svelte';
  import Finish from './ThaiPorkPeanutCurryFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#41382d" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<g transform="translate(0 6)"><Scallions step={6} {progress}/></g>
  {:else if step>=2 && step<=4}<Prep {step} {progress}/>
  {:else if (step>=5 && step<=12) || step===15}<Pan {step} {progress}/>
  {:else if step===13 || step===14 || step===16}<Finish {step} {progress}/>{/if}
</g>
