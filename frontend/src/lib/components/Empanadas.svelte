<svelte:options namespace="svg" />

<script lang="ts">
  import PierogiDough from './PierogiDough.svelte';
  import PierogiShaping from './PierogiShaping.svelte';
  import BeefPan from './ChiliConCarnePan.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  import Dough from './EmpanadasDough.svelte';
  import Chop from './EmpanadasChop.svelte';
  import Filling from './EmpanadasFilling.svelte';
  import Shaping from './EmpanadasShaping.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493a30" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}<PierogiDough step={8} {progress} />
  {:else if step >= 2 && step <= 4}<Dough {step} {progress} />
  {:else if step >= 5 && step <= 7}<Chop {step} {progress} />
  {:else if step === 8}<Filling {step} {progress} />
  {:else if step === 9}<BeefPan step={3} {progress} />
  {:else if step >= 10 && step <= 12}<Filling {step} {progress} />
  {:else if step === 13}<KitchenOven setting="200°C" heat={ease(progress,.04,.94)} />
  {:else if step === 14}<Dough {step} {progress} />
  {:else if step === 15}<PierogiShaping step={13} {progress} />
  {:else if step >= 16 && step <= 19}<Shaping {step} {progress} />{/if}
</g>
