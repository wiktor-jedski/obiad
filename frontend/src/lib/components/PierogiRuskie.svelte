<svelte:options namespace="svg" />

<script lang="ts">
  import PierogiFilling from "./PierogiFilling.svelte";
  import PierogiDough from "./PierogiDough.svelte";
  import PierogiShaping from "./PierogiShaping.svelte";
  import PierogiBoiling from "./PierogiBoiling.svelte";
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g
  stroke="#493b2c"
  stroke-width="2.3"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step <= 7}<PierogiFilling {step} {progress} />
  {:else if step <= 12}<PierogiDough {step} {progress} />
  {:else if step <= 17}<PierogiShaping {step} {progress} />
  {:else}<PierogiBoiling {step} {progress} />{/if}
</g>
