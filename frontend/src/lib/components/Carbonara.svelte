<svelte:options namespace="svg" />

<script lang="ts">
  import CarbonaraCut from "./CarbonaraCut.svelte";
  import CarbonaraPot from "./CarbonaraPot.svelte";
  import CarbonaraEggs from "./CarbonaraEggs.svelte";
  import CarbonaraPan from "./CarbonaraPan.svelte";
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g
  stroke="#423830"
  stroke-width="2.2"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step === 1}
    <CarbonaraCut {progress} />
  {:else if step === 2 || step === 3 || step === 6 || step === 9}
    <CarbonaraPot {step} {progress} />
  {:else if step === 7 || step === 8}
    <CarbonaraEggs {step} {progress} />
  {:else}
    <CarbonaraPan {step} {progress} />
  {/if}
</g>
