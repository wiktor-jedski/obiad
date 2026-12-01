<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Alliums from './ChickenTortillaAlliums.svelte';
  import Pepper from './ChiliConCarnePepper.svelte';
  import Chicken from './GyrosWithPastaAndVegetablesPrep.svelte';
  import { definitions } from './GyrosWithPastaAndVegetablesFood.svelte';
  import Pan from './ChickenTortillaPan.svelte';
  import Wraps from './ChickenTortillaWraps.svelte';
  import Bake from './ChickenTortillaBake.svelte';
  import { ease } from './ZucchiniKitchen.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const table=$derived(step===8?ease(progress,.005,.14):step===9?1:step===10?1-ease(progress,.90,.995):0);
</script>

<g transform={table?`translate(${6*table} ${table}) scale(${1-.045*table})`:undefined} stroke="#493c31" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    <KitchenOven setting="200°C" heat={ease(progress, .04, .94)} />
  {:else if step === 2}
    <Alliums {progress} />
  {:else if step === 3}
    <!-- Both walls have been cut lengthwise here; omit the chili recipe's subsequent cross-cuts. -->
    <Pepper progress={progress * .724} />
  {:else if step >= 4 && step <= 13}
    {@render definitions(id)}
    {#if step === 4}<Chicken step={1} {progress} {id} />
    {:else if step <= 7}<Pan {step} {progress} {id} />
    {:else if step <= 9}<Wraps {step} {progress} {id} />
    {:else}<Bake {step} {progress} {id} />{/if}
  {/if}
</g>
