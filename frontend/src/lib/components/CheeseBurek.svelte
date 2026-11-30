<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './CheeseBurekPrep.svelte';
  import Shaping from './CheeseBurekShaping.svelte';
  import Tray from './CheeseBurekTray.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

<g stroke="#493d32" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=7}<Prep {step} {progress}/>
  {:else if step>=8 && step<=14}<Shaping {id} {step} {progress}/>
  {:else if step>=15 && step<=24}<Tray {step} {progress}/>{/if}
</g>
