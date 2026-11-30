<svelte:options namespace="svg" />

<script lang="ts">
  import Water from './PierogiWithSauerkrautAndMushroomsWater.svelte';
  import Pan from './PierogiWithSauerkrautAndMushroomsPan.svelte';
  import Dough from './PierogiWithSauerkrautAndMushroomsDough.svelte';
  import Storage from './PierogiWithSauerkrautAndMushroomsStorage.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import FryOnion from './MushroomCroquettePrep.svelte';
  import KrautWater from './LazankiWithSauerkrautAndSausageWater.svelte';
  import KrautPrep from './LazankiWithSauerkrautAndSausagePrep.svelte';
  import PierogiDough from './PierogiDough.svelte';
  import PierogiShaping from './PierogiShaping.svelte';
  import PierogiBoiling from './PierogiBoiling.svelte';
  import { part } from './ZucchiniKitchen.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493b2c" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 6}<KrautWater step={2} {progress} />
  {:else if step === 9}<KrautPrep step={3} {progress} />
  {:else if step <= 8}<Water {step} {progress} />
  {:else if step === 10}<OnionPrep action="dice" {progress} />
  {:else if step === 11}<FryOnion step={3} {progress} />
  {:else if step <= 14}<Pan {step} {progress} />
  {:else if step === 19}<PierogiDough step={12} {progress} />
  {:else if step === 20}<PierogiShaping step={13} {progress} />
  {:else if step <= 23}<Dough {step} {progress} />
  {:else if step === 26}
    {#if progress < .59}
      <PierogiBoiling step={18} progress={part(progress,.17,.59)} />
      {#if progress < .19}{@render seasoning(part(progress,0,.19),'salt',191,115,24)}{/if}
    {:else}<g class="float-time"><PierogiBoiling step={19} progress={part(progress,.59,1)} /></g>{/if}
  {:else if step === 27}<PierogiBoiling step={20} progress={.15+.85*progress} />
  {:else if step === 28}<Pan {step} {progress} />
  {:else}<Storage {step} {progress} />{/if}
</g>

<style>
  .float-time :global(text) { fill: #eadcc1; font-weight: 600; }
</style>
