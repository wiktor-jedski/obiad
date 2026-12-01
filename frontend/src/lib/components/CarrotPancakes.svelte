<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './CarrotPancakesPrep.svelte';
  import Batter from './CarrotPancakesBatter.svelte';
  import Pan from './CarrotPancakesPan.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { timer } from './PadThai.svelte';
  import { egg } from './MushroomCroquetteFood.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { lime } from './ThaiSteamedFishFood.svelte';
  import { board, bowl, ease, mix } from './ZucchiniKitchen.svelte';
  import { mound } from './CarrotPancakesFood.svelte';

  let {step, progress}: {step: number; progress: number} = $props();
</script>

{#snippet roomTemperature(t: number)}
  {@const milk = ease(t,.035,.35)}
  {@const eggs = ease(t,.24,.50)}
  {@const rest = ease(t,.48,.965)}
  <g transform="translate(-137 11) scale(.91)">{@render fridge()}</g>
  <g transform="translate(121 78) scale(.65 .52)">{@render board()}</g>
  <g transform="translate(254 108) scale(.5)">{@render bowl()}{@render mound()}</g>
  <g transform="translate(269 151) scale(.47)">{@render lime()}</g>
  <g transform="translate(168 157) rotate(-5) scale(.56)">{@render carrot()}</g>
  <g transform="translate({mix(66,206,milk)} {mix(125,115,milk)-22*Math.sin(Math.PI*milk)}) scale({mix(.49,.81,milk)})">{@render measuringCup(.83,'#fff7e4')}</g>
  <g transform="translate({mix(43,173,eggs)} {mix(126,135,eggs)-20*Math.sin(Math.PI*eggs)}) rotate({-17+6*eggs}) scale({mix(.47,.68,eggs)})">{@render egg(true)}</g>
  <g transform="translate(158 8) scale(.91)" opacity={ease(t,.35,.50)}>{@render timer('',rest)}</g>
  <!-- The cold condensation disappears as the egg and milk stand on the counter. -->
  <g opacity={1-rest} fill="#bedce5" stroke="#7fa5b1" stroke-width=".8">
    {#each [0,1,2] as i (i)}
      <path d="M0 -3 q4 5 1 6 q-4 1 -2 -3Z" transform="translate({mix(66,206,milk)+(i-1)*6*milk} {mix(125,115,milk)-22*Math.sin(Math.PI*milk)+4+(i%2)*4}) scale({.48+.19*milk})" />
    {/each}
  </g>
{/snippet}

<g stroke="#423b30" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}{@render roomTemperature(progress)}
  {:else if step===3 || step===4}<Prep {step} {progress} />
  {:else if step===2 || (step>=5 && step<=7)}<Batter {step} {progress} />
  {:else if step>=8 && step<=11}<Pan {step} {progress} />{/if}
</g>
