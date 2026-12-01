<svelte:options namespace="svg" />
<script lang="ts">
  import PotatoChop from './PotatoMoussakaRecipePrep.svelte';
  import TomatoChop from './PapasChorreadasRecipePotatoesWithCreamAndCheeseSaucePrep.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import EggBeat from './EggDropSoup.svelte';
  import Parmesan from './GrilledCornWithGarlicMayoGratedCheesePrep.svelte';
  import Potatoes from './MoussakaPotatoes.svelte';
  import Aubergine from './MoussakaAubergine.svelte';
  import Bowl from './MoussakaBowl.svelte';
  import Pan from './MoussakaPan.svelte';
  import { ease, part } from './ZucchiniKitchen.svelte';
  let {step, progress}: {step:number; progress:number} = $props();
</script>

<g stroke="#493c33" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    {@const swap=ease(progress,.43,.54)}
    <g transform="translate({125-17*swap} {120-71*swap}) scale({.78-.04*swap}) translate(-160 -124)"><PotatoChop step={3} progress={part(progress,0,.47)} /></g>
    <g transform="translate({241-58*swap} {174-25*swap}) scale({.42+.45*swap}) translate(-160 -124)"><TomatoChop step={4} progress={part(progress,.51,1)} /></g>
  {:else if step===2}<Potatoes {progress}/>
  {:else if step===3}<KitchenOven heat={ease(progress,.04,.90)} setting="Grill · HIGH"/>
  {:else if step===5 || step===6 || step===12}<Aubergine {step} {progress}/>
  {:else if step===7}<EggBeat step={8} {progress}/>
  {:else if step===8}<Parmesan step={4} {progress}/>
  {:else if step===9}<Bowl {progress}/>
  {:else if step===4 || step===10 || step===11 || (step>=13 && step<=16)}<Pan {step} {progress}/>
  {/if}
</g>
