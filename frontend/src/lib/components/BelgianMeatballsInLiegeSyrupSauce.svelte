<svelte:options namespace="svg" />

<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import Parsley from './ShopskaSalad.svelte';
  import SlicedOnions from './RoastedPorkRibsWithOnionPrep.svelte';
  import RollMeatballs from './MeatballsInTomatoSauceWithMozzarellaPrep.svelte';
  import HeatOil from './OssobucoPrep.svelte';
  import Prep from './BelgianMeatballsInLiegeSyrupSaucePrep.svelte';
  import Pan from './BelgianMeatballsInLiegeSyrupSaucePan.svelte';
  import Finish from './BelgianMeatballsInLiegeSyrupSauceFinish.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    {@const pan = ease(progress, .42, .55)}
    {@const overview = ease(progress, .88, 1)}
    <g transform="translate(160 119) scale({mix(.89,.5,overview)}) translate({-mix(160+324*pan,322,overview)} -119)">
      <OnionPrep action="dice" progress={part(progress,0,.42)} />
      <g transform="translate(324 0)"><Parsley step={7} progress={part(progress,.54,.88)} /></g>
    </g>
  {:else if step === 2}
    {@const aside = ease(progress, .85, .98)}
    <g transform="translate({-22*aside} {-9*aside}) scale({1-.10*aside})"><SlicedOnions step={4} progress={part(progress,0,.85)} /></g>
  {:else if step === 3 || step === 4}<Prep {step} {progress} />
  {:else if step === 5}<RollMeatballs step={4} {progress} />
  {:else if step === 6}<HeatOil step={7} {progress} />
  {:else if step >= 7 && step <= 15}<Pan {step} {progress} />
  {:else if step >= 16 && step <= 18}<Finish {step} {progress} />{/if}
</g>
