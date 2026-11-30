<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import Skillet from './Skillet.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { timer } from './PadThai.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { tin } from './RadishPieFood.svelte';
  import { bowl, ease, mix, part, sieve } from './ZucchiniKitchen.svelte';
  import { cod, dishX, fishDish, pieces, portion, scatter, strand, topping } from './FishInGreekStyleFood.svelte';
  let {step, progress: p}: {step: number; progress: number} = $props();
  const id = $props.id();
  const crystals = [[-29,-1],[0,-6],[24,4]];
</script>

{#snippet fridgeBody()}
  <clipPath id="{id}-cabinet"><path d="M0 0 H320 V58 H276 V200 H0Z" /></clipPath>
  <g clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
{/snippet}

{#snippet fridgeDoor(open: number)}
  <g transform="matrix({mix(-1,.30,open)} {.105*open} 0 1 276 60)">
    <path d="M0 0 H116 V112 H0Z M9 9 V103 H107 V9Z" fill="#dbe6db" fill-rule="evenodd" />
    <rect x="9" y="9" width="98" height="94" fill="#c6e1de" fill-opacity=".26" stroke="#90aaa5" stroke-width="1.5" />
    <path d="M98 22 l-14 16 m18 -7 -8 9" fill="none" stroke="#ecf4e9" stroke-width="2.4" />
    <path d="M110 32 v26" stroke="#758b88" stroke-width="4" />
  </g>
{/snippet}

{#snippet thaw()}
  {@const slide = ease(p,.07,.35)}
  {@const night = ease(p,.42,.90)}
  {@render fridgeBody()}
  <!-- Overnight passage is visible without inventing a fixed thawing time. -->
  <g transform="translate(69 47)">
    <g opacity={1-night}><path d="M4 -22 Q-7 -6 3 4 Q10 12 22 8 Q15 24 -2 23 Q-20 21 -23 5 Q-26 -13 -10 -21 Q-2 -24 4 -22Z" fill="#dfd9b8" stroke="#b6b090" /><path d="M25 -18 v7 m-3.5 -3.5 h7 M-29 12 v5 m-2.5 -2.5 h5" stroke="#dddac1" /></g>
    <g opacity={night} fill="#ebbe66" stroke="#c19852"><circle r="15" />{#each [0,45,90,135,180,225,270,315] as a (a)}<path d="M0 -21 v-5" transform="rotate({a})" stroke-width="2.8" />{/each}</g>
  </g>
  <g transform="translate({mix(83,215,slide)} {mix(128,115,slide)-8*Math.sin(slide*Math.PI)}) scale({mix(1,.50,slide)})">
    <g transform="translate(0 11) scale(.91 .70)">{@render bowl()}</g>
    <g transform="translate(0 -10) scale(.96 .75)">{@render sieve()}</g>
    {#each [-1,1] as side (side)}
      <g transform="translate({side*3} {-13+side*4}) rotate({-4+side*5}) scale(.60 .43)">
        {@render cod()}
        <path d="M-61 -1 Q-42 -6 -32 -11 Q-15 -20 9 -20 Q24 -17 40 -17 Q62 -18 69 -8 Q71 -2 56 1 L39 -1 L29 6 L8 3 L-6 7 L-29 2Z" fill="#cfe6e2" stroke="#94b8bd" stroke-width="1.5" opacity={.88*(1-night)} />
      </g>
    {/each}
    <g opacity={1-night} stroke="#f5ffff" stroke-width="1.4">{#each crystals as xy (xy)}<path transform="translate({xy[0]} {xy[1]-14})" d="M-4 0 h8 m-6 -4 4 8 m0 -8 -4 8" />{/each}</g>
    {#if p>.40 && p<.92}<ellipse cx="0" cy={13+6*((p*9)%1)} rx="1.4" ry="2.3" fill="#81b5be" stroke="none" />{/if}
  </g>
  {@render fridgeDoor(1-ease(p,.35,.47))}
{/snippet}

{#snippet arrange()}
  {@const placed = part(p,.025,.45)*6}
  {@const ladling = part(p,.47,.97)*3}
  {@const col = Math.min(2,Math.floor(ladling))}
  {@const beat = ladling-col}
  {@const travel = ease(beat,.20,.49)-ease(beat,.81,1)}
  {@const target = 160+dishX[col]}
  {@const lx = mix(72,target,travel)}
  {@const ly = mix(56,102,travel)-25*Math.sin(travel*Math.PI)-6*(1-ease(beat,.025,.14))}
  {@const full = ease(beat,.10,.20)-ease(beat,.53,.76)}
  <g transform="translate(0 -4) scale(.5)">
    <Skillet /><ellipse cx="146" cy="120" rx={88-4*ladling} ry={28-1.6*ladling} fill="#b85831" stroke="#a24d2e" />
    {#each scatter as s (s.i)}<g transform="translate({146+s.x*(76-3*ladling)} {120+s.y*(21-ladling)}) rotate({s.angle*.5})">{@render strand(s.i,1)}</g>{/each}
    <g transform="translate(142 88)">{@render steam(p,.9)}</g>
  </g>
  <g transform="translate(154 -4) scale(.5)" opacity={1-ease(p,.45,.52)}>
    <Skillet /><ellipse cx="146" cy="120" rx="90" ry="28" fill="#b79b59" stroke="#dbc482" />
  </g>
  <g transform="translate(160 134)">{@render tin()}</g>
  {#each pieces as i (i)}
    {@const move = ease(placed-i,.07,.93)}
    {@const k = i%3}
    {@const x = mix(227+(k-1)*25,160+dishX[k],move)}
    {@const y = mix(i<3 ? 50.5 : 61.5,134+(i<3 ? -12 : 12),move)-18*Math.sin(Math.PI*move)}
    {#if move>0 && move<1}<g transform="translate({x} {y+3}) scale(.57)">{@render slotted()}</g>{/if}
    <g transform="translate({x} {y}) scale({mix(.41,.82,move)} {mix(.31,.67,move)})">
      {@render portion(k,1,1)}{@render topping(i,ease(ladling-k,i<3 ? .56 : .62,i<3 ? .74 : .80))}
    </g>
  {/each}
  {#if p>.45 && p<.99}
    {@const flow = ease(beat,.51,.57)-ease(beat,.72,.79)}
    {#if flow>0}<path d="M{lx} {ly+2} Q{target-2} {ly+10} {target} {123+22*ease(beat,.57,.73)}" fill="none" stroke="#bf6137" stroke-width={5.6*flow} />{/if}
    <g transform="translate({lx} {ly}) rotate({-29*(1-full)*travel}) scale(.77) translate(11 0)" opacity={ease(p,.45,.48)-ease(p,.96,.99)}>
      <KitchenLadle {full} liquid="#c36b3b" />{#if full>.1}<path d="M-18 0 q3 -3 7 -1 m-.8 .8 6 -1.5" stroke="#f2a353" stroke-width="1.4" opacity={full} />{/if}
    </g>
  {/if}
  <g transform="translate(165 113)">{@render steam(p,ease(p,.64,.97)*.86)}</g>
{/snippet}

{#snippet cover(lid: number)}
  <g transform="translate(0 {-39*(1-lid)})" opacity={ease(lid,0,.2)}>
    <ellipse cy="-4" rx="99" ry="35" fill="#d4e5e0" fill-opacity=".36" stroke="#769c9f" stroke-width="2.6" />
    <path d="M-98 -4 Q-86 26 0 29 Q85 28 98 -4 v4 Q84 34 0 34 Q-89 32 -98 0Z" fill="#93b6b6" stroke="#698f94" stroke-width="1.6" />
    <path d="M-71 -20 q23 -12 54 -11" fill="none" stroke="#edf5ed" stroke-width="3.3" />
  </g>
{/snippet}
{#snippet supperPlate(x: number, y: number, scale: number)}
  <g transform="translate({x} {y}) scale({scale})">{@render plate()}</g>
  <g transform="translate({x+59*scale} {y-10*scale}) rotate(146) scale({.52*scale})">{@render fork()}</g>
{/snippet}
{#snippet serveOrChill()}
  {@const serve = ease(p,.04,.32)}
  {@const lid = ease(p,.44,.64)}
  {@const slide = ease(p,.64,.85)}
  {@const size = mix(.70,.40,slide)}
  {@render fridgeBody()}
  <g transform="translate({mix(82,216,slide)} {mix(100,120,slide)-10*Math.sin(slide*Math.PI)}) scale({size})">
    {@render fishDish(4)}{@render cover(lid)}
    <g transform="translate(0 -20)">{@render steam(p,1-ease(p,.15,.46))}</g>
  </g>
  {@render fridgeDoor(1-ease(p,.85,.98))}
  {@render supperPlate(79,165,.85)}
  {@const x = mix(82,79,serve)}
  {@const y = mix(108.4,162,serve)-16*Math.sin(serve*Math.PI)}
  {#if serve>0 && serve<1}<g transform="translate({x} {y+5}) scale(.73)">{@render slotted()}</g>{/if}
  <g transform="translate({x} {y}) scale({mix(.574,1.05,serve)} {mix(.469,.87,serve)})">{@render portion(1,1,1)}{@render topping(4,1)}<g transform="translate(0 -12)">{@render steam(p,.80*serve)}</g></g>
{/snippet}

{#snippet reheatOrRest()}
  {@const door = 1-ease(p,.08,.19)+ease(p,.42,.55)-ease(p,.75,.88)}
  {@const pullHot = ease(p,.55,.73)}
  {@const pullCold = ease(p,.14,.43)}
  {@const uncover = 1-ease(p,.51,.65)}
  <g transform="translate(-25 3) scale(.64)">
    <KitchenOven heat={ease(p,.20,.43)-ease(p,.55,.73)} {door} setting="">
      {#snippet children()}
        {#if pullHot===0}<g transform="translate(160 {107+5*ease(p,0,.10)}) scale(.62 .31)">{@render fishDish()}</g>{/if}
      {/snippet}
    </KitchenOven>
  </g>
  <g transform="translate(85 -4) scale(.73)">{@render fridgeBody()}</g>
  {#if pullCold===1}<g transform="translate(85 -4) scale(.73)">{@render fridgeDoor(1-ease(p,.44,.55))}</g>{/if}
  {@render supperPlate(78,174,.85)}{@render supperPlate(242,174,.85)}
  {#each [0,1] as k (k)}
    {@const pull = k===0 ? pullHot : pullCold}
    {@const sx = k===0 ? 77.4 : 243.4}
    {@const target = k===0 ? 63 : 215}
    {@const x = mix(sx,target,pull)}
    {@const y = mix(k===0 ? 74.7 : 86,122,pull)-5*Math.sin(Math.PI*pull)}
    {@const size = mix(k===0 ? .397 : .32,.55,pull)}
    {@const height = mix(k===0 ? .198 : .32,.42,pull)}
    {@const serve = k===0 ? ease(p,.77,.98) : ease(p,.77,.96)}
    {#if k===1 || pull>0}
      <g transform="translate({x} {y}) scale({size} {height})">
        {@render fishDish(serve>0 ? 4 : -1)}
        {#if k===1}{@render cover(uncover)}
        {:else}<g transform="translate(0 -15)">{@render steam(p,pull)}</g>{/if}
      </g>
      {@const px = mix(x,k===0 ? 78 : 242,serve)}
      {@const py = mix(y+12*height,171,serve)-13*Math.sin(serve*Math.PI)}
      {#if serve>0 && serve<1}<g transform="translate({px} {py+4}) scale(.6)">{@render slotted()}</g>{/if}
      {#if serve>0}<g transform="translate({px} {py}) scale({mix(.82*size,1.08,serve)} {mix(.67*height,.86,serve)})">
        {@render portion(1,1,1)}{@render topping(4,1)}
        {#if k===0}<g transform="translate(0 -14)">{@render steam(p,serve*.83)}</g>{/if}
      </g>{/if}
    {/if}
    {#if k===1 && pull<1}<g transform="translate(85 -4) scale(.73)">{@render fridgeDoor(ease(p,.02,.14))}</g>{/if}
  {/each}
  {#if p>.45 && p<.77}<g transform="translate(260 105) scale(.55)" opacity={ease(p,.45,.49)-ease(p,.72,.77)}>{@render timer('',part(p,.49,.73))}</g>{/if}
{/snippet}

{#if step===1}{@render thaw()}
{:else if step===19}{@render arrange()}
{:else if step===20}{@render serveOrChill()}
{:else if step===21}{@render reheatOrRest()}{/if}
