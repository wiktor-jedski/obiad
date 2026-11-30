<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './CannelloniWithPumpkinAndBechamelPrep.svelte';
  import Filling from './CannelloniWithPumpkinAndBechamelFilling.svelte';
  import Sauce from './CannelloniWithPumpkinAndBechamelSauce.svelte';
  import Bake from './CannelloniWithPumpkinAndBechamelBake.svelte';

  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=5}<Prep {step} {progress} />
  {:else if step>=6 && step<=11}<Filling {step} {progress} />
  {:else if step>=13 && step<=18}<Sauce {step} {progress} />
  {:else if step===12 || (step>=19 && step<=25)}<Bake {step} {progress} />{/if}
</g>
