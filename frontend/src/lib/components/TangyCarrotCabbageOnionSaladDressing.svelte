<svelte:options namespace="svg" />
<script lang="ts">
  import { board, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { kernel } from './VietnameseChickenSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { pepper, ingredient, dressing } from './TangyCarrotCabbageOnionSaladFood.svelte';

  let {step, progress: p}: {step: number; progress: number} = $props();
  const halves = [[63,103],[83,138],[236,103],[255,138]];
  const sugar = sites(26);
</script>

{@render board()}
{#if step===6}
  {@const t = 4*part(p,.035,.97)}
  {@const amount = (ease(t,.35,.72)+ease(t,1.35,1.72)+ease(t,2.35,2.72)+ease(t,3.35,3.72))*.2}
  <g transform="translate(161 133)">{@render dressing(amount)}</g>
  {#each halves as pos,i (pos)}
    {@const f = part(t-i)}
    {@const raise = ease(f,.02,.28)-ease(f,.77,1)}
    {@const pinch = ease(f,.28,.52)-.45*ease(f,.68,.78)}
    {@const sign = i<2 ? -1 : 1}
    {@const x = mix(pos[0],161+sign*7,raise)}
    {@const y = mix(pos[1],71,raise)-8*Math.sin(Math.PI*raise)}
    {@render stream(`M${x} ${y+4} Q${x+4} 98 ${161+sign*6} 133`,.30,.69,f,'#b7c469',3.3)}
    <g transform="translate({x} {y}) rotate({sign*(9+154*raise)}) scale({.83*(1-.38*pinch)} {.83*(1-.13*pinch)})">{@render limeHalf()}</g>
  {/each}
{:else if step===7}
  {@const t = 3*part(p,.015,.61)}
  {@const stir = part(p,.61,.955)}
  {@const swirl = 4*Math.PI*stir}
  {@const blend = ease(stir,.08,.91)}
  {@const oil = ease(t,1.38,1.77)}
  {@const tip = ease(t,.22,.46)-ease(t,.73,.92)}
  {@const spoonX = 147+28*(1-ease(t,0,.2))+32*ease(t,.77,1)}
  {@const spoonY = 77-14*(1-ease(t,0,.2))-23*ease(t,.77,1)}
  <g transform="translate(161 133)">{@render dressing(.8+.20*oil,oil,blend)}</g>
  {#if t<1}<g transform="translate({spoonX} {spoonY}) rotate({-41*tip}) scale(.89)" opacity={1-ease(t,.79,1)}>{@render spoon()}</g>{/if}
  {#each pepper as b (b.i)}
    {@const fall = part(t,.28+.19*b.order,.55+.19*b.order)}
    {@const x = mix(145+b.x*12,161+(b.x*Math.cos(swirl)-b.y*Math.sin(swirl))*39,blend)}
    {@const y = mix(133+b.y*3,133+(b.y*Math.cos(swirl)+b.x*Math.sin(swirl))*7.5,blend)}
    <g transform="translate({mix(spoonX+7*b.x-6*tip,x,fall)} {mix(spoonY+2.5*b.y+3*tip,y,fall*fall)}) rotate({b.angle+60*blend})">{@render ingredient(b)}</g>
  {/each}
  {#if t<2.1}
    {@const away = ease(t,1.85,2.1)}
    <g transform="translate({68-83*away} 104)" opacity={1-away}>
      <g transform="scale(.86) rotate(84) translate(-167 -62)">{@render oilBottle(0)}</g>
      <rect x="-12" y="21" width="24" height="16" rx="3" fill="#faf1ce" stroke="#b08f54" stroke-width="1"/>
      <g transform="translate(0 29) rotate(-17) scale(.83)">{@render kernel(.6)}</g>
    </g>
  {/if}
  {#if t>=1 && t<2}{@render spoonPour(t-1,173,133,'#deb552',false)}{/if}
  {#if t>=2}
    {@const s = part(t-2)}
    {@const tilt = ease(s,.18,.38)-ease(s,.77,.94)}
    {@const sx = 160+31*(1-ease(s,0,.19))+42*ease(s,.77,1)}
    {@const sy = 78-14*(1-ease(s,0,.19))-20*ease(s,.77,1)}
    {#if s<1}<g transform="translate({sx} {sy}) rotate({-43*tilt}) scale(.84)" opacity={1-ease(s,.81,1)}>{@render spoon()}</g>{/if}
    {#if blend<1}
      {#each sugar as b (b.i)}
        {@const drop = part(s,.29+.23*b.i/26,.52+.23*b.i/26)}
        {@const dx = 157+b.x*(11+24*blend)+7*Math.sin(swirl)*blend}
        <rect x="-1.6" y="-1.35" width="3.2" height="2.7" rx=".4" transform="translate({mix(sx+8.8*b.x-7*tilt,dx,drop)} {mix(sy-1.2+3.1*b.y+4*tilt,133+b.y*(3+4*blend),drop*drop)}) rotate({b.angle+36*drop}) scale({1-blend})" fill={b.i%3?'#b8854d':'#916337'} stroke="#815631" stroke-width=".45"/>
      {/each}
    {/if}
  {/if}
  {#if stir>0 && stir<1}
    {@const dip = ease(stir,0,.12)-ease(stir,.86,1)}
    <path d="M128 132q8 -5 19 -5m24 13q13 -.5 21 -4" stroke="#fff0b0" stroke-width="1.7" opacity={dip}/>
    <g opacity={dip}><WoodenSpoon x={161+32*Math.cos(swirl)} y={132+6.6*Math.sin(swirl)-33*(1-dip)} angle={15+12*Math.sin(swirl)}/></g>
  {/if}
{/if}
