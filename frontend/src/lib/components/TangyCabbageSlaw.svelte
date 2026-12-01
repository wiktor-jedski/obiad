<svelte:options namespace="svg" />
<script lang="ts">
  import Lemon from './SalmonPrawnRisottoLemon.svelte';
  import Dressing from './TangyCabbageSlawDressing.svelte';
  import Slice from './TangyCabbageSlawSlice.svelte';
  import Carrots from './ThaiCoconutVegBrothPrep.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { ease, part } from './ZucchiniKitchen.svelte';
  import Finish from './TangyCabbageSlawFinish.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g fill="none" stroke="#493c31" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1 || step === 2}<Lemon step={step + 6} {progress} />
  {:else if step === 3 || step === 4}<Dressing {step} {progress} />
  {:else if step === 5}<Slice {progress} />
  {:else if step === 6}<Carrots step={3} {progress} />
  {:else if step === 7}
    <g class="red-onion" style:--knife-opacity={1 - ease(progress, .94, .99)}>
      <OnionPrep action="dice" progress={part(progress, 0, .94)} />
    </g>
  {:else if step === 8 || step === 9}<Finish {step} {progress} />{/if}
</g>

<style>
  .red-onion :global([fill='#f0e6ba']) { fill: #ce98b0; }
  .red-onion :global([stroke='#c1b282']), .red-onion :global([stroke='#a99b72']) { stroke: #985774; }
  .red-onion :global([fill='#f1e5bc']) { fill: #efd4e0; stroke: #a06582; }
  .red-onion :global([stroke='#c3b688']) { stroke: #c492aa; }
  .red-onion :global(g[stroke='#342d27']) { opacity: var(--knife-opacity); }
</style>
