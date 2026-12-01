<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { batterBowl } from './PancakeBatter.svelte';
  import { bakeTin } from './FainaBread.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const measure = $derived(part(p,.01,.53)*4);
  const n = $derived(Math.min(3,Math.floor(measure)));
  const f = $derived(measure-n);
  const oil = $derived(step===4 ? (n+ease(f,.55,.81))/4 : 1);
  const batter = $derived(step===4 ? 0 : step===5 ? ease(p,.632,.893) : 1);
  const bake = $derived(step===6 ? ease(p,.39,.78) : 0);
  const camera = $derived(step===4 ? ease(p,.59,.78) : step===5 ? 1-ease(p,.3,.49) : ease(p,.07,.23)-ease(p,.87,.99));
  const door = $derived(step===4 ? ease(p,.59,.71)-ease(p,.89,.98) : step===5 ? ease(p,.01,.135)-ease(p,.43,.53) : ease(p,.025,.13)-ease(p,.31,.39)+ease(p,.77,.845)-ease(p,.958,1));
  const rack = $derived(step===4 ? ease(p,.728,.87) : step===5 ? 1-ease(p,.205,.425) : ease(p,.135,.275)-ease(p,.86,.955));
  const grip = $derived(step===4 ? 0 : step===5 ? ease(p,.13,.205)-ease(p,.425,.50) : ease(p,.02,.10)-ease(p,.275,.308)+ease(p,.805,.859)-ease(p,.956,1));
  const frameX = $derived(mix(69,160,camera));
  const frameY = $derived(mix(60,106,camera));
  const frameScale = $derived(mix(.51,1,camera));
  const panScale = $derived(mix(.98,.58*frameScale,rack));
</script>

{#snippet mitts()}
  {#if grip > 0}
    {#each [-1,1] as side (side)}
      <g transform="translate({side*(94+27*(1-grip))} 4) scale({side} 1) rotate(11)" opacity={grip}>
        <path d="M28 -9 L8 -16 Q-4 -21 -10 -16 Q-16 -9 -6 -5 L1 -2 L-5 -3 Q-12 -4 -12 1 Q-12 9 2 9 L27 10Z" fill="#b76552" stroke="#714238" stroke-width="1.7" />
        <path d="M2 -13 l15 18 m-4 -17 10 12 M-3 -8 l6 6 m4 8 12 -14 m-18 7 11 -12" fill="none" stroke="#e9b08b" stroke-width="1.4" />
        <path d="M23 -12 L32 -10 L30 13 L22 10Z" fill="#e6ba94" stroke="#805948" stroke-width="1.4" />
      </g>
    {/each}
  {/if}
{/snippet}

{#snippet pan()}
  {@render bakeTin(oil,batter,bake,step===4 ? ease(p,.88,1) : 1)}
  {@render mitts()}
{/snippet}

<g transform="translate({frameX} {frameY}) scale({frameScale}) translate(-160 -106)">
  <KitchenOven heat={1} {door} setting="220 °C" timing={step===6 && p>.31 ? '25–30 min' : undefined}>
    {#if rack === 1}<g transform="translate(160 106) scale(.58)">{@render pan()}</g>{/if}
  </KitchenOven>
</g>
{#if rack < 1}
  <g transform="translate({mix(160,frameX,rack)} {mix(136,frameY,rack) - 6*Math.sin(Math.PI*rack)}) scale({panScale})">{@render pan()}</g>
{/if}

{#if step === 4 && p < .62}
  {@const leave = ease(p,.53,.62)}
  {@const tip = ease(f,.36,.56)-ease(f,.82,1)}
  {@const sx = 144+13*tip+91*leave}
  {@const sy = 87+18*tip-47*leave}
  {@const charge = ease(f,.06,.24)-ease(f,.54,.79)}
  {@const head = part(f,.5,.56)}
  {@const tail = part(f,.76,.82)}
  <g transform="translate({sx} {sy}) rotate({25+35*tip}) scale(.87)" opacity={1-leave}>
    {@render spoon()}
    {#if charge > 0}<ellipse rx={11*Math.sqrt(charge)} ry={4.6*Math.sqrt(charge)} transform="rotate(-21)" fill="#d5b341" stroke="#b69b4c" stroke-width="1" />{/if}
  </g>
  {#if head > tail}
    <path d="M{sx+7} {sy+8} Q{sx+8} {sy+15} 161 136" fill="none" stroke="#dfbd4c" stroke-width="3.2" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />
  {/if}
  <g transform="translate({144+92*leave} {87-51*leave}) scale(.76) translate(-159 -120)" opacity={1-leave}>
    {@render oilBottle(.107*(ease(f,0,.19)-ease(f,.24,.35)))}
  </g>
{:else if step === 5 && p > .465}
  {@const enter = ease(p,.465,.585)}
  {@const leave = ease(p,.9,.988)}
  {@const tilt = ease(p,.54,.634)-ease(p,.885,.975)}
  {@const head = part(p,.607,.641)}
  {@const tail = part(p,.872,.91)}
  <g transform="translate({151-38*(1-enter)-38*leave} {96-30*(1-enter)-30*leave}) rotate({58*tilt}) scale(.72) translate(-67 0)" opacity={enter-leave}>
    {@render batterBowl('#e8ca85',1-ease(p,.606,.876))}
  </g>
  {#if head > tail}
    <path d="M151 96 Q156 107 151 136" fill="none" stroke="#dfbd76" stroke-width={5.5+2*Math.sin(Math.PI*batter)} pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />
    <path d="M150 96 Q155 108 150 136" fill="none" stroke="#f2d896" stroke-width="1.9" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />
  {/if}
{/if}
