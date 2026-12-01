<svelte:options namespace="svg" />

<script lang="ts">
  import Starter from './QuarkAndRhubarbPieStarter.svelte';
  import Shape from './QuarkAndRhubarbPieShape.svelte';
  import Bake from './QuarkAndRhubarbPieBake.svelte';
  import PierogiDough from './PierogiDough.svelte';
  import MeltButter from './SweetPastaWithTwarog.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493a30" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 4}<PierogiDough step={8} {progress} />
  {:else if step === 7}<MeltButter step={3} {progress} />
  {:else if step >= 1 && step <= 11}<Starter {step} {progress} />
  {:else if step >= 12 && step <= 19}<Shape {step} {progress} />
  {:else if step >= 20 && step <= 25}<Bake {step} {progress} />{/if}
</g>
