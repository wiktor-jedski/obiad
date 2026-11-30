<svelte:options namespace="svg" />

<script lang="ts">
  import ChickenCouscousPrep from "./ChickenCouscousPrep.svelte";
  import KatsuVegetables from "./KatsuVegetables.svelte";
  import KatsuSauce from "./KatsuSauce.svelte";
  import KatsuCoating from "./KatsuCoating.svelte";
  import KatsuFrying from "./KatsuFrying.svelte";
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g
  stroke="#493c33"
  stroke-width="2"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step === 1}<ChickenCouscousPrep step={1} {progress} />
  {:else if step <= 3}<KatsuVegetables {step} {progress} />
  {:else if step <= 11}<KatsuSauce {step} {progress} />
  {:else if step <= 17}<KatsuCoating {step} {progress} />
  {:else if step <= 22}<KatsuFrying {step} {progress} />{/if}
</g>
