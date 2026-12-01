<svelte:options namespace="svg" />

<script lang="ts">
  import { board, bowl, sieve, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { cloth, plate, steam } from './PierogiFood.svelte';
  import { butter } from './RadishPieFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { timer } from './PadThai.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { springform, rolls, backToFront, ring, roll } from './QuarkAndRhubarbPieFood.svelte';
  import KitchenOven from './KitchenOven.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const grease = [[-32,-39],[36,-37],[74,-25],[-70,-22],[-86,-8],[86,-8],[88,6],[-86,8],[-68,23],[70,23],[35,37],[-32,37]];
  const swipes = grease.slice(1);
  const sugar = sites(24);
  const placement = (i:number) => part(p,.03+i*.125,.168+i*.125);
</script>

{#snippet greased(t:number)}
  <clipPath id="{id}-base"><ellipse rx="93" ry="46.8"/></clipPath>
  <g clip-path="url(#{id}-base)" fill="none">
    <g opacity=".39">
    {#each swipes as end,i (end)}
      {@const u = part(t*swipes.length-i)}
      {#if u>0}<path d="M{grease[i][0]} {grease[i][1]} L{mix(grease[i][0],end[0],u)} {mix(grease[i][1],end[1],u)}" stroke="#f7e6ac" stroke-width="18"/>{/if}
    {/each}
    </g>
    <path d="M-59 -24 q16 -3 34 -2 M14 13 q27 -3 47 -1 M-42 32 l25 1" stroke="#fff1c8" stroke-width="1.7" opacity={ease(t,.78,1)}/>
  </g>
{/snippet}

{#snippet rollsInPan(puff:number,bake:number,wash:number)}
  {#each backToFront as i (i)}
    <g transform="translate({ring[i][0]} {ring[i][1]-2*puff}) scale({1.14+.07*bake}) rotate({(i%3-1)*7})">{@render roll(1,puff,bake,wash)}</g>
  {/each}
{/snippet}

{#snippet filledPan(puff:number,bake:number,wash:number)}
  {@render springform()}{@render greased(1)}{@render rollsInPan(puff,bake,wash)}
{/snippet}

{#snippet greasePan()}
  {@const down = ease(p,.025,.17)}
  {@const rub = part(p,.17,.89)}
  {@const pos = rub*swipes.length}
  {@const i = Math.min(swipes.length-1,Math.floor(pos))}
  {@const out = ease(p,.89,.98)}
  {@const x = mix(grease[i][0],swipes[i][0],pos-i)}
  {@const y = mix(grease[i][1],swipes[i][1],pos-i)}
  <g transform="translate(160 113)">
    {@render springform()}{@render greased(rub)}
    {#if out<1}<g transform="translate({x+32*out} {y-38*(1-down)-45*out})" opacity={1-out}>
      <g transform="translate(0 {-4*(1-rub)}) scale({.73-.43*rub} {.71-.50*rub})">{@render butter()}</g>
      <g transform="translate(0 {-6+.5*rub}) scale(.83)">{@render fork()}</g>
    </g>{/if}
  </g>
{/snippet}

{#snippet arrange()}
  <g transform="translate(-15 2) scale(1.04 .39)">{@render board()}</g>
  <g transform="translate(160 122)">{@render springform()}{@render greased(1)}
    {#each backToFront as i (i)}
      {#if placement(i)===1}<g transform="translate({ring[i][0]} {ring[i][1]}) scale(1.14) rotate({(i%3-1)*7})">{@render roll(1)}</g>{/if}
    {/each}
  </g>
  {#each rolls as i (i)}
    {@const u = placement(i)}
    {#if u<1}
      {@const move = ease(u,.09,.91)}
      {@const x = mix(44+38*i,160+ring[i][0],move)}
      {@const y = mix(45,122+ring[i][1],move)-25*Math.sin(Math.PI*move)}
      {#if u>0}<g transform="translate({x+16+21*(1-ease(u,0,.1))+16*ease(u,.83,1)} {y+4}) scale(.49)" opacity={ease(u,0,.08)-ease(u,.87,1)}>{@render spatula()}</g>{/if}
      <g transform="translate({x} {y}) scale({mix(.78,1.14,move)}) rotate({(i%3-1)*7*move})">{@render roll(1)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet proof()}
  {@const cover = ease(p,.035,.23)-ease(p,.72,.95)}
  {@const puff = ease(p,.26,.74)}
  <g transform="translate(160 116)">{@render filledPan(puff,0,0)}</g>
  {#if cover>0}<g transform="translate({160-37*(1-cover)} {114-109*(1-cover)-5*puff}) scale(1.64 {2.65+.08*puff})" opacity={Math.min(1,cover*5)}>{@render cloth()}</g>{/if}
  <g transform="translate(172 -1) scale(.89)" opacity={ease(p,.18,.27)}>{@render timer('',puff)}</g>
{/snippet}

{#snippet brush()}
  {@const u = part(p,.14,.95)*7}
  {@const k = Math.min(6,Math.floor(u))}
  {@const f = u-k}
  {@const approach = ease(f,0,.38)}
  {@const sweep = ease(f,.38,.88)}
  {@const lift = ease(f,.88,1)}
  {@const dip = ease(p,.01,.095)}
  {@const out = ease(p,.95,1)}
  <g transform="translate(158 117)">
    {@render springform()}{@render greased(1)}
    {#each backToFront as i (i)}
      <g transform="translate({ring[i][0]} {ring[i][1]-2}) scale(1.14) rotate({(i%3-1)*7})">{@render roll(1,1,0,ease(u-i,.38,.89))}</g>
    {/each}
  </g>
  <g transform="translate(264 65) scale(.42)">{@render bowl()}<ellipse rx={37-14*part(p,.05,.17)} ry="7.8" fill="#ebbf60" stroke="#d7a552" stroke-width="1.5"/></g>
  {@const prevX = k?158+ring[k-1][0]+11:264}
  {@const prevY = k?117+ring[k-1][1]-10:65-38*(1-dip)}
  {@const x = mix(prevX,158+ring[k][0]-11,approach)+22*sweep}
  {@const y = mix(prevY,117+ring[k][1]-7,approach)+5*sweep-8*lift-22*Math.sin(Math.PI*approach)}
  <g transform="translate({x+38*out} {y-4-40*out}) rotate({11-14*sweep}) scale(.66)" opacity={1-out}>{@render brushHead()}
    <path d="M-11 2 l4 1 4 -.1 3 2 4 -1 4 1" fill="none" stroke="#e9b64e" stroke-width="2.3" opacity={dip*(1-.83*u/7)}/>
  </g>
{/snippet}

{#snippet oven()}
  {@const insert = ease(p,.02,.22)}
  {@const door = 1-ease(p,.23,.33)+ease(p,.56,.66)}
  {@const brown = ease(p,.33,.62)}
  {@const remove = ease(p,.67,.85)}
  {#if remove<1}<g opacity={1-remove}><KitchenOven heat={1} setting="180°C" timing="20–30 min" {door}>
    {#if remove===0}<g transform="translate(160 {mix(132,94,insert)}) scale({mix(.83,.63,insert)} {mix(.79,.44,insert)})">{@render filledPan(1,brown,1)}</g>{/if}
  </KitchenOven></g>{/if}
  {#if remove>0}<g transform="translate(160 {mix(94,117,remove)}) scale({mix(.63,1,remove)} {mix(.44,1,remove)})">{@render filledPan(1,1,1)}</g>{/if}
  {#if remove>.95}<g transform="translate(-11 -20)">{@render thermometer(.66+.34*part(p,.83,.98),'93°C')}</g>{/if}
{/snippet}

{#snippet dustRolls()}
  {@const cool = ease(p,.015,.32)}
  {@const sweep = part(p,.33,.88)}
  {@const away = ease(p,.88,.99)}
  {@const sx = 68+183*sweep}
  <g transform="translate(160 133) scale(1.72 2.65)">{@render plate()}</g>
  <g transform="translate(160 119)">{@render rollsInPan(1,1,1)}</g>
  {#if cool<1}<g transform="translate(160 82)">{@render steam(p,1-cool)}</g>{/if}
  {#if p>.25 && away<1}<g transform="translate({sx+2.6*Math.sin(74*p)+31*away} {49-23*(1-ease(p,.25,.33))-29*away}) scale(.49)" opacity={ease(p,.25,.32)-away}>
    {@render sieve()}<ellipse rx={47*(1-.88*sweep)} ry={7.8*(1-.72*sweep)} fill="#fff9e9" stroke="#bdb3a3" stroke-width="1.4"/>
  </g>{/if}
  {#each rolls as i (i)}
    {#each sugar as s (s.i)}
      {@const x = 160+ring[i][0]+s.x*23}
      {@const y = 117+ring[i][1]+s.y*13.8}
      {@const at=.33+.55*(x-68)/183-.016*(s.i%3)}
      {@const fall = part(p,at,at+.08+.015*(s.i%3))}
      {#if fall>0}<ellipse cx={mix(x-5+(s.i%3)*3,x,fall)} cy={mix(65,y,fall*fall)} rx={1+(s.i%4)*.31} ry={.70+(s.i%3)*.23} fill="#fff9ec" stroke="none"/>{/if}
    {/each}
  {/each}
{/snippet}

{#if step===20}{@render greasePan()}
{:else if step===21}{@render arrange()}
{:else if step===22}{@render proof()}
{:else if step===23}{@render brush()}
{:else if step===24}{@render oven()}
{:else if step===25}{@render dustRolls()}{/if}
