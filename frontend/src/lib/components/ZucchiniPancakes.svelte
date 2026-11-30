<svelte:options namespace="svg" />

<script lang="ts">
  import ZucchiniPrep from "./ZucchiniPrep.svelte";
  import ZucchiniDrain from "./ZucchiniDrain.svelte";
  import ZucchiniBatter from "./ZucchiniBatter.svelte";
  import ZucchiniFrying from "./ZucchiniFrying.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g
  stroke="#37372d"
  stroke-width="2"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  {#if step <= 4 || step === 9 || step === 10}
    <ZucchiniPrep {step} {progress} />
  {:else if step <= 11}
    <ZucchiniDrain {step} {progress} />
  {:else if step <= 17}
    <ZucchiniBatter {step} {progress} />
  {:else}
    <ZucchiniFrying {step} {progress} />
  {/if}
</g>
