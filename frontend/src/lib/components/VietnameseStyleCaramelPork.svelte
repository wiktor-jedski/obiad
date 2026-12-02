<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './VietnameseStyleCaramelPorkPrep.svelte';
  import Ginger from './TandooriChickenPrep.svelte';
  import Fry from './VietnameseStyleCaramelPorkFry.svelte';
  import Wok from './VietnameseStyleCaramelPorkWok.svelte';
  import Serve from './VietnameseStyleCaramelPorkServe.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493c33" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1 || step === 3 || step === 4}<Prep {step} {progress}/>
  {:else if step === 2}<Ginger step={7} {progress}/>
  {:else if step === 5}<Fry {progress}/>
  {:else if step >= 6 && step <= 10}<Wok {step} {progress}/>
  {:else if step === 11}<Serve {progress}/>{/if}
</g>
