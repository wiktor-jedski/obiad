<svelte:options namespace="svg" />
<script lang="ts">
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { paste } from './ChickenCouscousFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { herbs } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { season } from './EggplantAdoboFood.svelte';
  import { sideBowl, plated, oilPoint, oilTrace, morsel, greens, grains, bits } from './StovetopEggplantWithHarissaChickpeasAndCuminYogurtFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
</script>

{#snippet harissaSalad()}
  {@const carry=ease(p,.08,.28)}
  {@const drop=part(p,.28,.39)}
  {@const stir=part(p,.40,.92)}
  {@const ang=stir*2*Math.PI}
  {@const blend=ease(stir,.03,.87)}
  {@const sx=mix(59,164,carry)+37*Math.sin(ang)}
  {@const sy=mix(71,97,carry)-17*Math.sin(Math.PI*carry)+21*ease(p,.37,.45)+8*Math.sin(ang)-32*ease(p,.92,1)}
  <g transform="translate(161 121) scale(1.20 1.12)">{@render bowl()}</g>
  {#each bits as b (b.i)}
    {@const startX=(b.tomato?34:-26)+b.x*(b.tomato?30:34)}
    {@const dx=mix(startX,62*b.x,blend)}
    {@const dy=mix(b.y*9,b.y*12,blend)}
    {@const x=dx*Math.cos(ang)-dy*4.2*Math.sin(ang)}
    {@const y=dx/4.2*Math.sin(ang)+dy*Math.cos(ang)}
    <g transform="translate({161+x} {118+y}) rotate({b.angle+18*Math.sin(ang)}) scale(1.09)">{@render morsel(b.tomato,b.i,blend,0)}</g>
  {/each}
  {#if p<.44}<g transform="translate(60 77) scale(.43 .49)" opacity={1-ease(p,.29,.44)}>{@render bowl()}<ellipse rx="63" ry="13" fill="#ac422b" stroke="#843621"/>{#each [-27,8,31] as x (x)}<g transform="translate({x} -3)">{@render paste()}</g>{/each}</g>{/if}
  {#if drop>0 && blend<1}
    <g transform="translate({mix(164,159,drop)-11*blend} {mix(95,117,drop*drop)}) scale({.73+1.4*blend} {.70-.5*blend})" opacity={1-blend}>{@render paste()}</g>
    <path d="M146 116 Q158 110 175 114 T193 117" fill="none" stroke="#c15e36" stroke-width={3*blend} opacity={Math.sin(Math.PI*blend)}/>
  {/if}
  <g transform="translate({sx} {sy}) rotate({-24*(ease(p,.245,.31)-ease(p,.37,.46))+9*Math.sin(ang)}) scale(.83)" opacity={1-ease(p,.92,1)}>
    {@render spoon()}{#if drop===0}<g transform="translate(-1 -2) scale(.89)">{@render paste()}</g>{/if}
  </g>
{/snippet}

{#snippet cuminYogurt()}
  {@const tip=ease(p,.07,.17)-ease(p,.30,.40)}
  {@const dust=part(p,.15,.28)}
  {@const stir=part(p,.34,.69)}
  {@const theta=2.7*Math.PI*stir}
  {@const coat=ease(stir,.045,.93)}
  {@const sx=157+37*Math.sin(theta)*ease(p,.34,.40)}
  {@const sy=73+9*tip+44*ease(p,.29,.37)+8*Math.cos(theta)*ease(p,.34,.40)-32*ease(p,.68,.74)}
  <g transform="translate(161 122) scale(1.18 1.12)">{@render sideBowl(coat,part(p,.75,.98),theta)}</g>
  {#if dust>0 && coat<1}
    <g transform="translate(153 121) scale({dust*(1+coat*1.9)} {dust*(1-.63*coat)})" opacity={1-coat}>
      <path d="M-15 0 Q-10 -2 -5 -5 Q-1 -8 3 -5 Q8 -3 13 -.5 Q17 1 11 2.6 Q-2 5 -14 2Z" fill="#a16e3e" stroke="#895c37" stroke-width="1"/>
      <path d="M-5 -3 l3 -.9 m4 1.5 2 .3 m-13 3 2 -1" stroke="#c59c5f" fill="none" stroke-width="1.3"/>
    </g>
  {/if}
  {#each grains as g (g.i)}
    {@const fall=part(p,.115+.005*g.i,.19+.005*g.i)}
    {#if fall>0 && fall<1}<ellipse cx={mix(151+g.x*3,153+g.x*11,fall)} cy={mix(85,120+3*g.y,fall*fall)} rx="1.22" ry=".88" fill="#a26d37" stroke="none"/>{/if}
  {/each}
  {#if p<.745}
    <g transform="translate({sx} {sy}) rotate({-47*tip+8*Math.sin(theta)}) scale(.92)" opacity={1-ease(p,.68,.745)}>
      {@render spoon()}
      {#if dust<1}<path transform="scale({1-dust})" d="M-12 1 Q-10 -5 -6 -6 Q-3 -10 3 -8 Q11 -8 12 -5 Q8 2 -3 3 Q-9 4 -12 1Z" fill="#a97949" stroke="#8a6139" stroke-width="1"/>{/if}
    </g>
  {/if}
  {@render season('salt',part(p,.70,.85),143,122)}
  {@render season('pepper',part(p,.85,1),182,125)}
{/snippet}

{#snippet garnish()}
  {@const sprinkle=part(p,.09,.46)}
  {@const sx=mix(61,231,sprinkle)}
  {@const sy=72+3*Math.sin(sprinkle*5*Math.PI)}
  {@const oilTime=.30*part(p,.55,.98)}
  {@const trace=part(oilTime,.045,.205)}
  {@const landing=oilPoint(trace)}
  <g transform="translate(13 1)">
    {@render plated(id,0,0)}
    {#if p<.54}<g transform="translate({sx} {sy}) rotate({-28+6*Math.sin(p*35)}) scale(.87)" opacity={1-ease(p,.46,.54)}>{@render spoon()}</g>{/if}
    {#each greens as s (s.i)}
      {@const at=.09+.37*(s.x+1)/2}
      {@const f=part(p,at,at+.094)}
      {@const fromX=f===0?sx:146+85*s.x}
      {@const fromY=f===0?sy:72+3*Math.sin((s.x+1)*2.5*Math.PI)}
      <g transform="translate({mix(fromX+s.y*7,146+85*s.x,f)} {mix(fromY-3+s.y*2,119+24*s.y,f*f)}) rotate({s.angle-20*(1-f)}) scale({.59+.25*f})">{@render herbs(s.i)}</g>
    {/each}
    {@render oilTrace(trace)}
    {#if p>=.55 && oilTime<.24}<g transform="translate({landing[0]} {landing[1]}) scale(.81) translate(-159 -120)" opacity={ease(p,.55,.578)*(1-ease(oilTime,.217,.24))}>{@render oilBottle(oilTime)}</g>{/if}
  </g>
{/snippet}

{#snippet serve()}
  {@const arrange=ease(p,.055,.52)}
  {@const place=ease(p,.22,.89)}
  {@const size=mix(1,.83,arrange)}
  <g transform="translate({mix(159,112,arrange)} {mix(122,130,arrange)}) scale({size}) translate(-146 -121)">{@render plated(id,1,1)}</g>
  <ellipse cx="251" cy="142" rx={26*place} ry={4.5*place} fill="#79694f" opacity={.13*place} stroke="none"/>
  {#if place>0}<g transform="translate({mix(267,251,place)} {mix(53,109,place)}) scale(.64)" opacity={ease(place,0,.18)}>{@render sideBowl(1,1)}</g>{/if}
{/snippet}

{#if step===8}{@render harissaSalad()}
{:else if step===11}{@render cuminYogurt()}
{:else if step===12}{@render garnish()}
{:else if step===13}{@render serve()}{/if}
