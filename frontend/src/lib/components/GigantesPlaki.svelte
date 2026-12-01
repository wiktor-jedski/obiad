<svelte:options namespace="svg" />
<script lang="ts">
  import Beans from './GigantesPlakiBeans.svelte';
  import Tomatoes from './GigantesPlakiTomatoes.svelte';
  import Pan from './GigantesPlakiPan.svelte';
  import Finish from './GigantesPlakiFinish.svelte';
  import Rinse from './EasyWhiteBeanSoupPrep.svelte';
  import SoupPrep from './SoupPrep.svelte';
  import Parsley from './ShopskaSalad.svelte';
  import Saute from './MeatballsInTomatoSauceWithMozzarellaSauce.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { ease, part } from './ZucchiniKitchen.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493c33" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">
  {#if step === 2}<Rinse step={2} {progress} />
  {:else if step >= 1 && step <= 5}<Beans {step} {progress} />
  {:else if step === 6}<KitchenOven heat={ease(progress,.04,.90)} setting="180°C" fanSetting="160°C" />
  {:else if step === 7}<SoupPrep step={1} {progress} />
  {:else if step === 8 || step === 9}<Tomatoes {step} {progress} />
  {:else if step === 10}<Parsley step={7} {progress} />
  {:else if step === 11}
    <Saute step={8} {progress} />
    {#if progress > .51}<g opacity={ease(progress,.51,.60)}>{@render clock(244,47,'10 min',part(progress,.51,.96))}</g>{/if}
  {:else if step >= 12 && step <= 16}<Pan {step} {progress} />
  {:else if step >= 17 && step <= 22}<Finish {step} {progress} />{/if}
</g>
