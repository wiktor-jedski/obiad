<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import PotatoCuts from './BengaliChickenCurryWithPotatoesPrep.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { basin,colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { tap } from './KoshariFood.svelte';
  import { water } from './MolassesBakedBeansFood.svelte';
  import { pan,clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { cupPour,lid } from './OssobucoFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { beds,pinto,bundle } from './SpanishBeansWithChickenChorizoFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cuts=[-53,-31,-11,11,31,53];
  const cutCenters=cuts.slice(1,-1);
  const hull='M-67 1Q0 21 67 1Q60 34 29 47Q0 57 -29 47Q-60 34 -67 1Z';
</script>

{#snippet cutFace(x:number,y:number,open:number)}
  <g transform="translate({x+.3} {y}) scale({open} 1)"><ellipse rx="3.5" ry="9.5" fill="#ce7450" stroke="#8f4431" stroke-width="1.1"/><path d="m-1 -5 1 .8m-.1 3.4 .9 -.4m-2.5 4.5 .9 .6" stroke="#f3c79d" stroke-width="1.6"/></g>
{/snippet}

{#if step===1}
  {@const fill=ease(p,.12,.43)}
  {@const level=49-48*fill}
  {@const pour=part(p,0,.53)}
  {@const soak=ease(p,.48,.95)}
  <g transform="translate(139 89) scale(1.38 1.49)">
    {@render bowl()}<ellipse rx="65" ry="14" fill="#d5e5dd" stroke="#bed0c4"/>
    <clipPath id="{id}-glass"><path d={hull}/><ellipse rx="65" ry="14"/></clipPath>
    <g clip-path="url(#{id}-glass)">
      <path d={hull} fill="#deeee4" stroke="none"/>
      {#each beds[0] as b (b.i)}<g transform="translate({b.x*(.52+.09*soak)} {34-.9*Math.abs(b.x)/12+b.y*(.34+.20*soak)-3*soak}) rotate({b.a}) scale({.59+.24*soak})">{@render pinto(b.i)}</g>{/each}
      {#if fill>0}
        <path d="M-70 {level}h140v55h-140Z" fill="#91c1c6" fill-opacity=".51" stroke="none"/>
        <ellipse cy={level} rx={65*Math.sqrt(fill)} ry={13.6*fill} fill="#b4d8d6" fill-opacity=".69" stroke="#90b5b7" stroke-width="1"/>
      {/if}
    </g>
    <path d="M-56 14q2 6 6 10m94 -6 3 -6" stroke="#f2fcf1" stroke-width="2.4" fill="none"/>
  </g>
  {#if pour<1}<g opacity={1-ease(pour,.83,1)}>{@render cupPour(pour,162,46,158,Math.min(134,89+1.49*level),water,1,.72)}</g>{/if}
  {#if soak>0}<g opacity={ease(soak,0,.17)}>
    <path d="M245 51c-14 -1 -20 17 -8 24q11 6 19 -5q-11 5 -15 -3q-4 -9 4 -16Z" fill="#eacb87" stroke="#9b8356" stroke-width="1.5"/><path d="M259 51v5m-2.5 -2.5h5m5 7v3m-1.5 -1.5h3" fill="none" stroke="#bd9b60"/>
    {@render clock(247,95,'≥4 h',soak)}
  </g>{/if}
{:else if step===2}
  {@const flow=ease(p,.06,.16)-ease(p,.57,.68)}
  {@const shake=part(p,.12,.80)}
  {@const x=158+14*Math.sin(shake*4*Math.PI)}
  {@const lift=8*ease(p,.64,.78)}
  {@const runoff=ease(p,.10,.23)-ease(p,.76,.96)}
  {@render basin()}
  <g stroke="#8abcc5" stroke-width="2.2" fill="none" opacity={runoff}>
    {#each [-17,-7,4,15] as dx (dx)}<path d="M{x+dx} {144-lift}q{-dx*.18} 11 {-dx*.42} {20+lift}" stroke-dasharray="5 5" stroke-dashoffset={-135*p}/>{/each}
    <ellipse cx={x} cy="166" rx={10+2*Math.cos(p*35)} ry="2" stroke-width="1.2"/>
  </g>
  <g transform="translate({x} {98-lift})">{@render colander()}
    {#each beds[0] as b (b.i)}<g transform="translate({.71*b.x+1.4*flow*Math.sin(p*32+b.i)} {.58*b.y}) rotate({b.a}) scale(.69)">{@render pinto(b.i)}</g>{/each}
  </g>
  {@render tap(161,33,50,flow)}
  <path d="m145 96 -4 -4m19 2 2 -4m9 6 4 -3" fill="none" opacity={flow} stroke="#d8eef0"/>
{:else if step===4}
  {@const gather=ease(p,.09,.46)}
  {@const tie=ease(p,.43,.92)}
  <g transform="translate(-5 -14) scale(1.04 1.18)">{@render board()}</g>
  <g transform="translate(159 120) scale(1.48)">
    <g transform="translate(-12 0) scale({1-.98*tie} {1-.78*tie})" opacity={1-ease(tie,.81,1)} fill="none">
      <path d="M-44 -19q6 -8 15 -4q16 4 29 14l8 14q6 8 24 11q7 1 11 -3" stroke="#8b704b" stroke-width="3"/><path d="M-44 -19q6 -8 15 -4q16 4 29 14l8 14q6 8 24 11q7 1 11 -3" stroke="#f3dfb2" stroke-width="1.5"/>
    </g>
    {@render bundle(gather,tie)}
  </g>
{:else if step===9}
  {@const time=4*part(p,.52,.96)}
  {@const k=Math.min(3,Math.floor(time))}
  {@const f=time-k}
  {@const hit=.56}
  {@const done=Math.min(4,Math.floor(time+1-hit))}
  <g transform="translate(263 50) scale(.40)">{@render burner(0,77,.36)}{@render pan(0,0,'#a8663d')}<g transform="scale(.86 .96)">{@render lid()}</g>{@render steam(-40,-20,p)}</g>
  <g transform="translate(10 5) scale(.66)"><PotatoCuts step={2} progress={part(p,.01,.49)}/></g>
  <g transform="translate(74 62) scale(.76)">{@render board()}</g>
  <g transform="translate(209 152) scale(1.16)">
    <defs><g id="{id}-link"><path d="M-49 -7q3 -7 11 -5q31 5 70 -1q12 -3 16 6q4 8 -2 14q-35 9 -84 4q-12 -.2 -12 -11q0 -4 1 -7Z" fill="#af4836" stroke="#753b2d" stroke-width="1.6"/><path d="M-38 -8q15 3 26 2m10 .6q18 -.6 31 -4" stroke="#db7953" stroke-width="2" fill="none"/><ellipse cx="-45" rx="4.7" ry="9.6" fill="#c9704e" stroke="#894331" stroke-width="1.3"/><path d="m-46 -5 1 .8m.5 3.5 1 -.4m-2.4 4.7 1 .7" stroke="#efc296" stroke-width="1.7"/></g></defs>
    {#each cuts.slice(0,-1) as left,j (left)}
      {#if j<done || done===4}
        {@const loose=ease(time-Math.min(j,3),hit,.84)}
        <clipPath id="{id}-chunk{j}"><rect x={left} y="-17" width={cuts[j+1]-left} height="38"/></clipPath>
        <g transform="translate({j<4?-5.5*(done-j-1+ease(time-done+1,hit,.84)):0} {(j%2?2:-2)*loose})">
          <use href="#{id}-link" clip-path="url(#{id}-chunk{j})"/>
          {#if j>0}{@render cutFace(left,j===4?-1:1,j===4?loose:1)}{/if}
        </g>
      {/if}
    {/each}
    {#if done<4}
      <clipPath id="{id}-rest"><rect x={cuts[done]} y="-17" width={53-cuts[done]} height="38"/></clipPath>
      <use href="#{id}-link" clip-path="url(#{id}-rest)"/>
      {#if done>0}{@render cutFace(cuts[done],1,ease(time-done+1,hit,.84))}{/if}
    {/if}
    {#if p>.495 && p<.99}
      {@const x=mix(cutCenters[k],cutCenters[Math.min(3,k+1)],ease(f,.83,1))}
      <g opacity={ease(p,.495,.53)-ease(p,.96,.99)}><ChefKnife transform="translate({x} {-26+38*(ease(f,.04,hit)-ease(f,.62,.84))}) rotate(-100) scale(.62) translate(48 22)"/></g>
    {/if}
  </g>
{/if}
