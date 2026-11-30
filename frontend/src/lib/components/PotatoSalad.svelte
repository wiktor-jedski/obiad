<svelte:options namespace="svg" />

<script lang="ts">
  import PotatoSaladBowl from "./PotatoSaladBowl.svelte";
  import PotatoSaladCook from "./PotatoSaladCook.svelte";
  import PotatoSaladPrep from "./PotatoSaladPrep.svelte";
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g
  stroke="#42382e"
  stroke-width="2.2"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  {#if step === 1 || step === 2 || step === 5}
    <PotatoSaladCook {step} {progress} />
  {:else if step === 4 || step === 6 || step === 10}
    <PotatoSaladPrep {step} {progress} />
  {:else}
    <PotatoSaladBowl {step} {progress} />
  {/if}
</g>
