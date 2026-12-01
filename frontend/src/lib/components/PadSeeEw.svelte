<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './PadSeeEwPrep.svelte';
  import Wok from './PadSeeEwWok.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#3b352d" stroke-width="2.05" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Prep {step} {progress}/>
  {:else if step>=5 && step<=9}<Wok {step} {progress}/>{/if}
</g>
