<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { butter, cube, onionBit, pastry, tin, veg } from './RadishPieFood.svelte';

  let {step, progress: t}: {step: number; progress: number} = $props();
  const onions = veg.filter(s=>!s.radish), roots = veg.filter(s=>s.radish);
  const bubbles = [[-60,-3],[-42,7],[-34,-7],[-8,10],[34,-8],[57,8],[40,13],[15,-4]];
</script>

{#snippet simmer(t: number, heat: number)}
  <g transform="translate(146 120)" fill="none" stroke="#f9dc9b" stroke-width="1.3" opacity={heat}>
    {#each bubbles as [x,y],i (x)}{@const f = (4*t+i*.25)%1}
      <ellipse cx={x} cy={y-f*2} rx={1+2*f} ry={.8+.9*f} opacity={1-.8*f} />
    {/each}
  </g>
{/snippet}

{#snippet sherry(wine: number, reduced: number)}
  {#if wine>0}
    <ellipse cx={153-7*wine} cy="121" rx={79*wine*(1-.28*reduced)} ry={18*wine*(1-.48*reduced)} fill="#c69566" stroke="#a4784c" stroke-width="1.35" opacity={.88-.18*reduced} />
  {/if}
{/snippet}

{#snippet loading(radish: boolean, t: number, stir = 0, cooked = 0)}
  {@const items = radish?roots:onions}
  {@const tilt = ease(t,.015,.19)}
  {@const out = ease(t,.81,.99)}
  {#if out<1}
    <g transform="translate({113-72*out} {70-67*out}) rotate({25*tilt}) scale(.55 .47) translate(-71 0)">{@render bowl()}</g>
  {/if}
  {#each items as s,i (s.i)}
    {@const at = .21+.45*i/(items.length-1)}
    {@const slide = ease(t,at-.16,at)}
    {@const fall = part(t,at,at+.18)}
    {@const lx = (-70+45*s.x)*(1-slide)*.55}
    {@const ly = 9*s.y*(1-slide)*.47}
    {@const a = tilt*25*Math.PI/180}
    {@const sx = 113+Math.cos(a)*lx-Math.sin(a)*ly}
    {@const sy = 70+Math.sin(a)*lx+Math.cos(a)*ly}
    <g transform="translate({mix(sx,146+76*s.x+5*Math.sin(stir*12+s.i)*Math.sin(Math.PI*stir),fall)} {mix(sy,120+22*s.y+3*Math.cos(stir*12+s.i)*Math.sin(Math.PI*stir),fall*fall)}) rotate({s.angle*.44*fall}) scale({mix(.62,1,fall)})">
      {#if radish}{@render cube(s.i)}{:else}{@render onionBit(cooked)}{/if}
    </g>
  {/each}
{/snippet}

{#snippet stir(t: number)}
  {@const down = ease(t,0,.14)-ease(t,.86,1)}
  {#if down>0}
    <g opacity={Math.min(1,down*4)}><WoodenSpoon x={146+46*Math.sin(t*5*Math.PI)*down+38*(1-down)} y={120+9*Math.cos(t*5*Math.PI)*down-46*(1-down)} angle={22+17*Math.sin(t*5*Math.PI)} /></g>
  {/if}
{/snippet}

{#if step===11}
  {@const melt = ease(t,.20,.88)}
  {@const land = ease(t,.015,.20)}
  {@render burner(146,177,.8)}<Skillet />
  {@render fat(melt)}
  {#if melt<1}<g transform="translate(146 {mix(62,119,land)}) scale({1-melt} {(1-melt)*(1-.32*melt)})">{@render butter()}</g>{/if}
  {@render simmer(t,.65*melt)}
{:else if step===12}
  {@const stirTime = part(t,.33,1)}
  {@render burner(146,177,.8)}<Skillet />{@render fat(1)}
  {@render loading(false,part(t,0,.5),stirTime,ease(t,.47,.97))}
  {@render simmer(t,.65)}{@render stir(stirTime)}
  <g opacity={ease(t,.38,.50)}>{@render timer('~5 min',part(t,.45,.97))}</g>
{:else if step===13}
  {@const pour = part(t,.39,.72)}
  {@const wine = ease(pour,.25,.68)}
  {@const reduce = ease(t,.70,.96)}
  {@const stirring = part(t,.67,1)}
  {@render burner(146,177,.8)}<Skillet />{@render fat(1)}
  {@render sherry(wine,reduce)}
  {@render loading(false,1,stirring,1)}{@render loading(true,part(t,0,.48),stirring)}
  {#if t>=.39 && t<.72}{@render cupPour(pour,154,120,'#bf905a',.26,58)}{/if}
  {@render simmer(t,.75+.25*wine)}{@render stir(stirring)}
  <g opacity={ease(t,.71,.83)}>{@render timer('1 min',reduce)}</g>
{:else if step===14}
  {@const move = ease(t,.035,.40)}
  {@const away = ease(t,.83,.98)}
  {@const scale = 1-.39*move}
  {@const angle = -25*ease(t,.32,.50)+25*away}
  {@const a = angle*Math.PI/180}
  {@const px = 146+70*move+98*away}
  {@const py = 120-54*move-106*away-12*Math.sin(Math.PI*move)}
  {@const shellX = mix(mix(-139,141,move),160,away)}
  {@const shellY = mix(145,119,away)}
  {@const shellScale = .87+.13*away}
  <g transform="translate({-225*move} 0)">{@render burner(146,177,.8*(1-ease(t,0,.15)))}</g>
  <g transform="translate({shellX} {shellY}) scale({shellScale})">{@render tin()}{@render pastry(1)}</g>
  <g transform="translate({px} {py}) rotate({angle}) scale({scale}) translate(-146 -120)">
    <Skillet /><g opacity={1-ease(t,.47,.84)}>{@render fat(1)}{@render sherry(1,1)}</g>
  </g>
  {#each veg as s,i (s.i)}
    {@const at = .47+.24*(s.x+1)/2}
    {@const slide = ease(t,at-.12,at)}
    {@const fall = part(t,at,at+.13)}
    {@const lx = mix(76*s.x,-95,slide)*scale}
    {@const ly = (1-slide)*22*s.y*scale}
    {@const sx = px+Math.cos(a)*lx-Math.sin(a)*ly}
    {@const sy = py+Math.sin(a)*lx+Math.cos(a)*ly}
    <g transform="translate({mix(sx,shellX+77*s.x*shellScale,fall)} {mix(sy,shellY+23*s.y*shellScale,fall*fall)}) rotate({s.angle*.44+angle*(1-fall)}) scale({mix(scale,shellScale,fall)})">
      {#if s.radish}{@render cube(s.i)}{:else}{@render onionBit(1)}{/if}
    </g>
  {/each}
  <g opacity={.7*(1-ease(t,.18,.55))}>{@render steam(px,py-19,t)}</g>
{/if}
