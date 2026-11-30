<svelte:options namespace="svg" />

<script lang="ts">
  import FavaFrittata from './FavaFrittata.svelte';
  import PumpkinPrep from './RoastedPumpkinWithFetaPrep.svelte';
  import Aromatics from './RoastedPumpkinWithFetaAromatics.svelte';
  import Bake from './RoastedPumpkinWithFetaBake.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

{#if step===1}
  <FavaFrittata step={8} {progress} />
{:else}
  <g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    {#if step>=2 && step<=6}<PumpkinPrep {step} {progress} />
    {:else if step>=7 && step<=9}<Aromatics {step} {progress} />
    {:else if step>=10 && step<=19}<Bake {step} {progress} />{/if}
  </g>
{/if}
