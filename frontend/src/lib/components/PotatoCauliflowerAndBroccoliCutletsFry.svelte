<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { dough, patty } from './PotatoCauliflowerAndBroccoliCutletsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const batch=[[107,111,-8],[178,111,7],[147,136,-2]];
  const served=[[-34,-3,-9],[25,-7,11],[-2,11,-4]];
  // World coordinates on the small skillet that sits beside the shaping bowl.
  const small=.67, panX=111, panY=52;
</script>

{#snippet pan(x:number,y:number,size:number)}
  <g transform="translate({x} {y}) scale({size})">{@render burner(146,173,.61)}<Skillet/>{@render oil(1,1,p)}</g>
{/snippet}

{#snippet mixingBowl(amount:number)}
  <g transform="translate(66 113) scale(.80 .83)">{@render bowl()}</g>
  <g transform="translate(66 111) scale({.78*amount} {.79*amount})">{@render dough(1,1,1)}</g>
{/snippet}

{#snippet dampen(t:number)}
  {@const rip=ease(t,.015,.17)}
  <g transform="translate(66 166) scale(.43 .39)">
    {@render bowl()}<ellipse rx="63" ry="13" fill="#a2cdd2" stroke="#81a9af" stroke-width="2"/>
    <ellipse rx={6+45*rip} ry={2+8*rip} fill="none" stroke="#e1efdf" opacity={1-rip} stroke-width="3"/>
  </g>
  {#each [-4,1,7] as dx,i (dx)}
    {@const rise=part(t,.06+i*.022,.27+i*.019)}
    {#if rise>0 && rise<1}<path d="M0 -3 q-2.7 3.8 -.8 4.7 q2.9 1.2 .8 -4.7Z" transform="translate({66+dx*(1+rise)} {165-(17+i*3)*Math.sin(Math.PI*rise)})" fill="#a6d2d7" stroke="#6e9fa8" stroke-width=".6"/>{/if}
  {/each}
{/snippet}

{#snippet shape()}
  {@const sticky=ease(p,.025,.095)-ease(p,.12,.19)}
  {@const dust=ease(p,.17,.23)}
  {@const work=ease(p,.22,.295)}
  {@const ticks=2*part(p,.28,.97)}
  {@const n=Math.min(1,Math.floor(ticks))}
  {@const f=ticks-n}
  {@render pan(panX,panY,small)}
  {@render mixingBowl(1-.055*(n+ease(f,.22,.45)))}
  {#if sticky>0}
    <path d="M70 108 Q83 {111-8*sticky} {83+18*sticky} {108-19*sticky} L{86+18*sticky} {111-19*sticky} Q90 113 73 117Z" fill="#e6d098" stroke="#af9464" stroke-width="1.2"/>
    <g transform="translate({81+20*sticky} {109-21*sticky}) scale({.34+.12*sticky} {.39+.12*sticky})">{@render patty(0)}</g>
  {/if}
  {#if p>=.12 && p<.30}
    {@const carry=ease(p,.12,.167)}
    {@const exit=ease(p,.23,.29)}
    <g transform="translate({46+35*carry} {73-22*exit}) rotate({-5-27*dust}) scale(.64)" opacity={carry*(1-exit)}>
      {@render spoon()}<path d="M-12 0 q2 -6 9 -7 q8 -4 13 3 q-7 5 -22 4Z" fill="#f2e7cb" stroke="#b8aa89" opacity={1-dust}/>
    </g>
    {#each [-6,-2,2,6,9] as dx,i (dx)}
      {@const fall=part(p,.171+i*.006,.21+i*.006)}
      {#if fall>0}<ellipse cx={77+dx*fall} cy={73+34*fall*fall} rx={2.2+fall} ry="1.6" fill="#f5ebd3" stroke="none" opacity={1-work}/>{/if}
    {/each}
  {/if}
  {@render dampen(ticks>0?f:1)}
  {#each batch.slice(0,2) as d,i (d)}
    {@const t=part(ticks-i)}
    {@const take=ease(t,.21,.37)}
    {@const turn=ease(t,.37,.61)}
    {@const move=ease(t,.64,.92)}
    {@const x=mix(80+48*take,panX+small*d[0],move)}
    {@const y=mix(106-29*take,panY+small*d[1],move)-9*Math.sin(move*Math.PI)}
    {#if take>0}
      <g transform="translate({x} {y}) rotate({d[2]*move+17*Math.sin(Math.PI*turn)}) scale({mix(.78,small,move)*Math.sqrt(take)})">
        {@render patty(turn)}
        <path d="M-12 -6 q3 -3 7 -2 m8 9 4 -1" fill="none" stroke="#fff8dc" stroke-width="2" opacity={1-move}/>
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet fry()}
  {@const frame=ease(p,.17,.29)}
  {@const plateIn=ease(p,.67,.78)}
  {@const zoom=mix(mix(small,1,frame),.63,plateIn)}
  {@const px=mix(mix(panX,0,frame),-24,plateIn)}
  {@const py=mix(mix(panY,0,frame),31,plateIn)}
  {@const plateX=mix(361,207,plateIn)}
  {@const load=ease(p,.08,.19)}
  {@render pan(px,py,zoom)}
  {#if frame<1}<g transform="translate({-96*frame} 0)" opacity={1-frame}>{@render mixingBowl(.89)}{@render dampen(1)}</g>{/if}
  {#if plateIn>0}<g transform="translate({plateX} 136) scale(1.34 1.48)">{@render plate()}</g>{/if}
  {#each batch as d,i (d)}
    {@const turnTime=part(p,.30+i*.103,.426+i*.103)}
    {@const turn=ease(turnTime,.23,.79)}
    {@const arch=Math.sin(Math.PI*turn)}
    {@const lift=part(p,.746+i*.067,.853+i*.067)}
    {@const serve=ease(lift,.17,.79)}
    {@const loadX=i===2?mix(118,px+zoom*d[0],load):px+zoom*d[0]}
    {@const loadY=i===2?mix(77,py+zoom*d[1],load)-9*Math.sin(Math.PI*load):py+zoom*d[1]}
    {@const x=mix(loadX,plateX+served[i][0]*1.17,serve)}
    {@const y=mix(loadY,135+served[i][1]*1.3,serve)-26*arch-30*Math.sin(Math.PI*serve)}
    {@const size=mix(zoom,1.02,serve)}
    {@const gold=turn<.50?.2*ease(p,.20+i*.025,.33+i*.038):.82+.18*ease(p,.50+i*.035,.68+i*.02)}
    {#if serve===0 && (i<2 || load>.95)}
      <g transform="translate({px+zoom*d[0]} {py+zoom*d[1]}) scale({zoom})" opacity={1-arch*.85}>
        {#each [-23,-14,7,23] as dx,j (dx)}
          {@const b=(p*7+j*.24+i*.21)%1}
          <ellipse cx={dx} cy={(j%2?-8:10)-b*3} rx={1.3+b*2.7} ry={.9+b*1.7} fill="none" stroke="#f2df9e" stroke-width="1.25" opacity={1-b*.84}/>
        {/each}
      </g>
    {/if}
    {#if i===2 && p<.22}
      <g transform="translate({x+3} {y+4}) rotate({-8+16*load}) scale({zoom*.94})" opacity={1-ease(p,.18,.22)}>{@render spatula()}</g>
    {/if}
    {#if (turnTime>0 && turnTime<1) || (lift>0 && lift<1)}
      {@const t=lift>0?lift:turnTime}
      {@const under=ease(t,0,.2)-ease(t,.78,1)}
      <g transform="translate({x+3+24*(1-under)} {y+3-11*(1-under)}) rotate({-17*arch}) scale({size})" opacity={Math.min(1,under*3)}>{@render spatula()}</g>
    {/if}
    <g transform="translate({x} {y}) rotate({mix(d[2],served[i][2],serve)+arch*11}) scale({size} {size*Math.max(.065,Math.abs(Math.cos(Math.PI*turn)))})">{@render patty(i===2?ease(p,0,.07):1,gold,Number(turn>.5))}</g>
  {/each}
  <g transform="translate({plateX} 108)">{@render steam(p,.50*ease(p,.84,.99))}</g>
{/snippet}

{#if step===17}{@render shape()}{:else if step===18}{@render fry()}{/if}
