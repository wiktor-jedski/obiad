<svelte:options namespace="svg" />

<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import GarlicPrep from './BahiaStyleMoquecaPrawnStewPrep.svelte';
  import DicePepper from './ChiliConCarnePepper.svelte';
  import CorianderPrep from './ChickenCouscousPrep.svelte';
  import Hob from './ChickenInOrangeSauceRecipePolloALaNaranjaHob.svelte';
  import Serve from './ChickenInOrangeSauceRecipePolloALaNaranjaServe.svelte';
  import { ease, part } from './ZucchiniKitchen.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    {@const move = ease(progress, .41, .52)}
    <g transform="translate({-5 * move} {-18 * move}) scale({1 - .50 * move})">
      <OnionPrep action="dice" progress={part(progress, 0, .41)} />
    </g>
    <g transform="translate({320 * (1 - move)} 0)">
      <GarlicPrep step={1} progress={part(progress, .52, .98)} />
    </g>
  {:else if step === 2}
    <DicePepper {progress} />
  {:else if step === 3}
    <CorianderPrep step={2} {progress} />
  {:else if step >= 4 && step <= 10}
    <Hob {step} {progress} />
  {:else if step >= 11 && step <= 13}
    <Serve {step} {progress} />
  {/if}
</g>
