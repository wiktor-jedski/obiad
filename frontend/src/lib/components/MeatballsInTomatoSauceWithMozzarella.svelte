<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './MeatballsInTomatoSauceWithMozzarellaPrep.svelte';
  import Alliums from './MeatballsInTomatoSauceWithMozzarellaAlliums.svelte';
  import Sauce from './MeatballsInTomatoSauceWithMozzarellaSauce.svelte';
  import Bake from './MeatballsInTomatoSauceWithMozzarellaBake.svelte';

  let { step, progress }: { step:number; progress:number } = $props();
</script>

<g stroke="#493f34" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Prep {step} {progress} />
  {:else if step>=5 && step<=7}<Alliums {step} {progress} />
  {:else if step>=8 && step<=12}<Sauce {step} {progress} />
  {:else if step>=13 && step<=16}<Bake {step} {progress} />{/if}
</g>
