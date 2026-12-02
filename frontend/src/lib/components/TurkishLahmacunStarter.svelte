<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, sieve, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import PierogiDough, { dough } from './PierogiDough.svelte';
  import { cloth } from './PierogiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { jugPour } from './MushroomChestnutRotoloFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const grains=sites(35), flour='#faf0d7', water='#a1cccf';
</script>

{#snippet mound(well:number, wet=0, cover=0, cracks=0)}
  <path d="M-61 1 Q-53 -6 -42 -7 Q-31 -19 -15 -19 Q-4 {-28+9*well} 7 {-24+7*well} Q29 -19 43 -7 Q58 -5 61 2 Q58 12 16 13 Q-36 17 -61 5Z" fill={flour} stroke="#bcab8c"/>
  <path d="M-44 1 q8 -7 17 -7 M24 7 q13 -2 17 -5 M-12 9 l5 -.7" stroke="#d7c6a9" fill="none"/>
  {#if well>0}<g transform="translate(0 -8) scale({well} {well})">
    <ellipse rx="24" ry="8.5" fill="#c7b492" stroke="#b19d7c"/>
    {#if wet>0}<ellipse rx={23.4*wet} ry={7.8*wet} fill={water} stroke="#87adb0" stroke-width=".7"/>{/if}
    {#if cover>0}<path d="M-25 -1Q-22 -8 -2 -9Q17 -10 24 -5Q29 2 17 6Q-3 10 -21 5Z" transform="translate({-23*(1-cover)} 0) scale({cover} 1)" fill={flour} stroke="#d3c4a8" stroke-width="1"/>{/if}
    {#if cracks>0}<path d="M-19 -3l7 3 6 -2 8 4 5 -3 9 2 M-5 -2l1 -4 5 -2 M2 2l-1 4 3 1" pathLength="1" stroke-dasharray="1" stroke-dashoffset={1-cracks} fill="none" stroke="#9c815b" stroke-width="1.7"/>{/if}
  </g>{/if}
{/snippet}

{#snippet powder(t:number,x:number,y:number,destY:number,yeast:boolean)}
  {@const tilt=ease(t,.04,.22)-ease(t,.78,1)}
  {@const gone=ease(t,.76,1)}
  <g transform="translate({x+29*gone} {y-16*gone}) rotate({-44*tilt}) scale(.72)" opacity={1-gone}>
    {@render spoon()}<ellipse rx={11*(1-ease(t,.21,.69))} ry="4.7" fill={yeast?'#c79358':'#fffaf0'} stroke="#b5a285" stroke-width=".8"/>
  </g>
  {#each grains as s (s.i)}
    {@const f=part(t,.2+s.i*.009,.44+s.i*.009)}
    {#if f>0 && f<1}<ellipse cx={mix(x-3+s.x*3,160+s.x*17,f)} cy={mix(y+2,destY+s.y*4,f*f)} rx="1.35" ry="1" fill={yeast?'#ba8751':'#fffaf3'} stroke="#bba68d" stroke-width=".5"/>{/if}
  {/each}
{/snippet}

{#if step===5}
  <PierogiDough step={10} progress={p}/>
  {@render clock(247,51,'10 min',part(p,.12,.91))}
  {#each grains as s (s.i)}<ellipse cx={158+s.x*76} cy={131+s.y*23} rx="1.2" ry=".7" stroke="none" fill={flour} opacity={Math.abs(s.x)>.64?.88:0}/>{/each}
{:else}
  <g transform="translate(160 126)">{@render bowl()}</g>
  {#if step===1}
    {@const load=ease(p,.08,.51)}
    {@const retire=ease(p,.49,.59)}
    {@const well=ease(p,.64,.91)}
    <g transform="translate(160 124) scale({Math.sqrt(load)} {Math.sqrt(load)})">{@render mound(well)}</g>
    {#if retire<1}
      {@const shake=5*Math.sin(p*70)*(ease(p,.03,.12)-ease(p,.46,.54))}
      <g transform="translate({160+shake+28*retire} {48-23*retire}) rotate({shake*.5}) scale(.75)" opacity={1-retire}>
        {@render sieve()}<g transform="scale({.78*Math.sqrt(1-load)} {.40*(1-load)})">{@render mound(0)}</g>
      </g>
      {#each grains as s (s.i)}
        {@const f=(p*6+s.i*.059)%1}
        <ellipse cx={160+shake+s.x*(18+22*f)} cy={72+47*f} rx="1.1" ry="1.5" fill={flour} stroke="#b9aa8a" stroke-width=".45" opacity={(ease(p,.05,.10)-ease(p,.46,.53))*Math.sin(Math.PI*f)}/>
      {/each}
    {/if}
    {#if p>.54}
      {@const lower=ease(p,.54,.67)-ease(p,.91,.99)}
      <g transform="translate({160+16*well*Math.sin(well*2*Math.PI)+33*(1-lower)} {116-37*(1-lower)+4*Math.cos(well*2*Math.PI)}) scale(.82)" opacity={lower}>{@render spoon()}</g>
    {/if}
  {:else if step===2 || step===3 || step===4}
    {@const wet=step===2?ease(p,.36,.52):1}
    {@const cover=step===2?ease(p,.72,.92):1}
    {@const cracks=step===3?ease(p,.40,.73):step===4?1:0}
    {@const gather=step===4?ease(p,.48,.93):0}
    <g transform="translate(160 124) scale({1-.49*gather} {1-.38*gather})" opacity={1-gather}>
      {@render mound(1,wet,cover,cracks)}
      {#if step===2}<g opacity={(1-wet*.70)*(1-cover)}>
        {#each grains as s (s.i)}{#if p>=.015+.255*(.44+s.i*.009)}<ellipse cx={s.x*17} cy={-8+s.y*4} rx="1.4" ry=".96" fill="#bb894f" stroke="none"/>{/if}{/each}
      </g>{/if}
    </g>
    {#if step===2}
      {#if p<.285}{@render powder(part(p,.015,.27),149,66,116,true)}{/if}
      {#if p>=.26 && p<.66}<g opacity={ease(p,.26,.30)-ease(p,.60,.66)}>{@render jugPour(part(p,.27,.62),189,61,163,116,water,.74)}</g>{/if}
      {#if p>.62}
        {@const tuck=ease(p,.70,.92)}
        {@const down=ease(p,.62,.70)-ease(p,.92,1)}
        <g transform="translate({123+48*tuck+20*(1-down)} {117-37*(1-down)-3*Math.sin(tuck*Math.PI)}) rotate({15*tuck}) scale(.74)" opacity={down}>{@render spoon()}</g>
      {/if}
    {:else if step===4}
      {@const add=ease(p,.09,.28)}
      {@const beat=Math.sin(part(p,.43,.92)*Math.PI*6)}
      <ellipse cx="160" cy="116" rx={add*34} ry={add*8} opacity={.88*(1-gather)} fill={water} stroke="#82a6a8"/>
      <g transform="translate({160+5*beat*gather} 122) scale({.83*gather} {.72*gather})">{@render dough(1,.35*Math.max(0,beat),.86*Math.max(0,-beat))}</g>
      {#if p<.37}<g opacity={1-ease(p,.31,.37)}>{@render jugPour(part(p,0,.36),190,55,159,116,water,.86)}</g>{/if}
      {#if p>.24 && p<.51}<g opacity={ease(p,.24,.28)}>{@render powder(part(p,.27,.51),146,63,116,false)}</g>{/if}
      {#if p>.35 && gather<1}<g opacity={(1-gather)*ease(p,.35,.47)}>{#each grains as s (s.i)}<circle cx={155+s.x*17} cy={116+s.y*4} r="1" fill="#fff" stroke="#c6b69b" stroke-width=".4"/>{/each}</g>{/if}
    {/if}
  {:else if step===6}
    {@const growth=ease(p,.37,.76)}
    <g transform="translate(160 {123-4*growth}) scale({.82+.24*growth} {.72+.27*growth})">{@render dough(0)}</g>
  {/if}
  {#if step===3 || step===6}
    {@const cover=ease(p,.03,.29)-ease(p,.74,.98)}
    {@const growth=step===6?ease(p,.37,.76):0}
    {@render clock(66,55,step===3?'15 min':'30 min',ease(p,.30,.75))}
    {#if cover>0}<g transform="translate({160+92*(1-cover)} {124-76*(1-cover)-12*growth}) rotate({15*(1-cover)}) scale(1.17 {1.19+.13*growth})" opacity={Math.min(1,4*cover)}>{@render cloth()}</g>{/if}
  {/if}
{/if}
