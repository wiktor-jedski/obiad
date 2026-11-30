<svelte:options namespace="svg" />

<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import Prep from './ChickenLiverWithChickpeasPrep.svelte';
  import Pan from './ChickenLiverWithChickpeasPan.svelte';

  let {step, progress}: {step: number; progress: number} = $props();
</script>

<g fill="none" stroke="#493c31" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===3}<OnionPrep action="dice" {progress} />
  {:else if step===1 || step===2 || (step>=4 && step<=6)}<Prep {step} {progress} />
  {:else if step>=7 && step<=11}<Pan {step} {progress} />{/if}
</g>
