<svelte:options namespace="svg" />
<script lang="ts">
  import { beef } from './MeatCroquettesFood.svelte';
  import { pan, clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { thermometer, steam } from './ChickenCouscousTools.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { strand } from './BitterballenDutchMeatballsFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mix, part, ease } from './ZucchiniKitchen.svelte';
  let {step,progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const bands=[-26,-9,-1,7,23];
  const shreds=sites(24);
  function seam(y:number){return `-40,${y+2} -29,${y+3} -16,${y+1} -2,${y+2} 7,${y-1} 19,${y} 28,${y-2} 40,${y-3}`}
</script>

{#if step===1}
  {@const cooked=ease(p,.08,.56)}
  {@const poke=ease(p,.43,.55)-ease(p,.61,.72)}
  {@render burner(160,177,.48)}{@render pan(160,108,'#a9bab0')}
  <g transform="translate(154 104) scale(1.37 1.15)">{@render beef(cooked)}</g>
  <clipPath id="{id}-water"><ellipse cx="160" cy="108" rx="80" ry="19"/></clipPath>
  <g clip-path="url(#{id}-water)"><path d="M74 107 q31 -5 61 2 t54 0 t58 -2 v24 H74Z" fill="#b6cabc" opacity=".59" stroke="none"/>
    <path d="M92 108 q12 -3 25 -2 m7 5 q14 2 24 0 m40 -5 q15 -2 23 -1" stroke="#e1e4c8" stroke-width="1.7" fill="none"/>
  </g>
  {@render bubbles(p,160,108,76,15,.77)}
  <g opacity={.5+.45*cooked}>{@render steam(155,76,p)}</g>
  {#if p>.40 && p<.73}<g transform="translate({139-22*(1-poke)} {99-33*(1-poke)}) scale(-.84 .84)" opacity={ease(p,.4,.46)-ease(p,.65,.73)}>{@render fork()}</g>{/if}
  <g transform="translate(-13 -32)">{@render thermometer(p,'63°C')}</g>
{:else if step===2}
  {@const reach=ease(p,.03,.19)}
  {@const lift=ease(p,.2,.34)}
  {@const carry=ease(p,.32,.6)}
  {@const rest=ease(p,.6,.95)}
  {@const release=ease(p,.61,.74)}
  {@const x=mix(92,231,carry)}
  {@const y=mix(108-31*lift,130,carry)-17*Math.sin(Math.PI*carry)}
  <g transform="translate(90 112) scale(.71 .84) translate(-160 -108)">{@render pan(160,108,'#abb8a6')}{@render bubbles(p,160,108,74,14,.32)}</g>
  <g transform="translate(233 142) scale(.83 .91)">{@render plate()}</g>
  {#if release<1}<g transform="translate({x+18*(1-reach)+31*release} {y+5-34*(1-reach)-28*release}) scale(.98)" opacity={1-release}>{@render slotted()}</g>{/if}
  <g transform="translate({x} {y}) scale(.99 1)">{@render beef(1)}</g>
  {#if lift>0 && carry<.6}
    {#each [0,1,2] as d (d)}{@const drip=part(p,.235+.025*d,.35+.025*d)}
      {#if drip>0 && drip<1}<ellipse cx={90+d*6} cy={mix(89,114,drip)} rx="1.7" ry="2.7" fill="#aebead" stroke="none"/>{/if}
    {/each}
  {/if}
  {#if carry<.08}<path d="M70 109 q10 2 29 1 t18 0" fill="none" stroke="#c6d1bc" stroke-width="2" opacity={(1-lift)*.9}/>{/if}
  <g opacity={1-.85*rest}>{@render steam(x,y-20,p)}</g>
  {#if carry>.88}<g opacity={ease(carry,.88,1)}>{@render clock(234,67,'≥3 min',rest)}</g>{/if}
{:else if step===3}
  {@const run=4*part(p,.04,.90)}
  {@const active=Math.min(3,Math.floor(run))}
  {@const f=run-active}
  {@const pull=ease(f,.22,.71)}
  {@const reset=ease(f,.74,1)}
  {@const pullY=112+active*9}
  <g transform="translate(159 133) scale(1.46 1.52)">{@render plate()}</g>
  <defs><g id="{id}-joint">{@render beef(1)}</g></defs>
  {#each [0,1,2,3] as i (i)}
    {@const pulled=ease(run-i,.22,.71)}
    {@const split=ease(pulled,.04,.53)}
    <g transform="translate(121 128) scale(1.38 1.25)">
      <clipPath id="{id}-grain{i}"><polygon points="{seam(bands[i])} {seam(bands[i+1]).split(' ').reverse().join(' ')}"/></clipPath>
      {#if split<1}<g opacity={1-split} transform="translate({pulled*14} 0)"><use href="#{id}-joint" clip-path="url(#{id}-grain{i})"/></g>{/if}
    </g>
    {#if split>0}<g opacity={split}>
      {#each [0,1,2,3,4,5] as j (j)}
        {@const site=shreds[i*6+j]}
        {@const x=mix(124+(j%3-1)*17,183+38*site.x,pulled)}
        {@const y=mix(113+i*9,132+11*site.y,pulled)}
        <g transform="translate({x} {y}) rotate({site.angle*.63}) scale({.88+(j%3)*.10} .85)">{@render strand(i+j)}</g>
      {/each}
    </g>{/if}
  {/each}
  {#if p<.97}
    {@const contact=ease(f,.02,.22)-ease(f,.72,.90)}
    <g opacity={1-ease(p,.90,.97)}>
      <g transform="translate(103 {pullY+1-22*(1-ease(p,.02,.10))-16*ease(p,.89,.97)}) scale(-1 1)">{@render fork()}</g>
      <g transform="translate({138+73*pull*(1-reset)} {pullY-18*(1-contact)+9*reset*(active<3?1:0)}) rotate({11+11*pull})">{@render fork()}</g>
    </g>
  {/if}
{/if}
