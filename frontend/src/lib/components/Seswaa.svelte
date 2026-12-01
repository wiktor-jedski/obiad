<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import BeefStewPrep from './BeefStewPrep.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import Braise from './SeswaaBraise.svelte';
  import Finish from './SeswaaFinish.svelte';
  import { ease } from './ZucchiniKitchen.svelte';

  let {step, progress}: {step: number; progress: number} = $props();
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<KitchenOven heat={ease(progress,.04,.90)} setting="160°C" />
  {:else if step===2 || step===3}<BeefStewPrep step={step-1} {progress} />
  {:else if step===5}<g transform="translate(-13 0)"><OnionPrep action="peel" {progress} /></g>
  {:else if step===4 || (step>=6 && step<=10)}<Braise {step} {progress} />
  {:else if step>=11 && step<=14}<Finish {step} {progress} />
  {/if}
</g>
