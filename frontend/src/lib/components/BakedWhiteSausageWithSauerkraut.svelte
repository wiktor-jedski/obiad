<svelte:options namespace="svg" />

<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import OnionMoons from './TarbesSaladPrep.svelte';
  import MushroomPrep from './LazankiWithSauerkrautAndSausagePrep.svelte';
  import KrautPrep from './LazankiWithSauerkrautAndSausageWater.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { ease, part } from './ZucchiniKitchen.svelte';
  import Hob from './BakedWhiteSausageWithSauerkrautHob.svelte';
  import Bake from './BakedWhiteSausageWithSauerkrautBake.svelte';
  import Marinade from './BakedWhiteSausageWithSauerkrautMarinade.svelte';

  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#483b30" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    {#if progress<.32}<OnionPrep action="peel" progress={part(progress,.02,.28)} />{/if}
    {#if progress>.28}<g opacity={ease(progress,.28,.32)}><OnionMoons step={1} progress={part(progress,.32,.96)} /></g>{/if}
  {:else if step===2}<MushroomPrep step={8} {progress} />
  {:else if step===3}<KrautPrep step={2} {progress} />
  {:else if (step>=4 && step<=8) || step===11}<Hob {step} {progress} />
  {:else if step===9}<KitchenOven setting="180°C" heat={ease(progress,.13,.86)} />
  {:else if step===14}<Marinade {progress} />
  {:else if step===10 || step===12 || step===13 || (step>=15 && step<=18)}<Bake {step} {progress} />{/if}
</g>
