<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './LemongrassBeefStewWithNoodlesPrep.svelte';
  import Processor from './LemongrassBeefStewWithNoodlesProcessor.svelte';
  import Hob from './LemongrassBeefStewWithNoodlesHob.svelte';
  import Serve from './LemongrassBeefStewWithNoodlesServe.svelte';
  import Beef from './BeefStewPrep.svelte';
  import Lime from './SamlarKariKhmerRedCurryPrep.svelte';
  import Packet from './PadSeeEwPrep.svelte';
  import RiceNoodlePrep from './RiceNoodlePrep.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 4}<Prep {step} {progress}/>
  {:else if step === 5}<Beef step={2} {progress}/>
  {:else if step === 6}<Processor {progress}/>
  {:else if step >= 7 && step <= 12}<Hob {step} {progress}/>
  {:else if step === 13}<Lime step={5} {progress}/>
  {:else if step === 14}<Packet step={2} progress={.60*progress}/>
  {:else if step === 15}<RiceNoodlePrep action="drain" minutes={4} {progress}/>
  {:else if step >= 16 && step <= 18}<Serve {step} {progress}/>{/if}
</g>
