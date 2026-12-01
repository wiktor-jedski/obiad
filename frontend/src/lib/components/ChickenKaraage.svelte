<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './ChickenKaraagePrep.svelte';
  import Fry from './ChickenKaraageFry.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if (step>=1 && step<=5) || step===8}<Prep {step} {progress}/>
  {:else if step===6 || step===7 || (step>=9 && step<=12)}<Fry {step} {progress}/>{/if}
</g>
