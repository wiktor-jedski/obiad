<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  import Prep from './PotatoMoussakaRecipePrep.svelte';
  import Skillet from './PotatoMoussakaRecipeSkillet.svelte';
  import Sauce from './PotatoMoussakaRecipeSauce.svelte';
  import Bake from './PotatoMoussakaRecipeBake.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493c33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    <KitchenOven heat={ease(progress,.04,.89)} setting="175°C / 350°F" />
  {:else if step >= 2 && step <= 6}
    <Prep {step} {progress} />
  {:else if step >= 7 && step <= 11}
    <Skillet {step} {progress} />
  {:else if step >= 16 && step <= 23}
    <Sauce {step} {progress} />
  {:else if (step >= 12 && step <= 15) || (step >= 24 && step <= 27)}
    <Bake {step} {progress} />
  {/if}
</g>
