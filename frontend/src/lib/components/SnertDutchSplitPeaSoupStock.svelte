<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { lid } from './OssobucoFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './PierogiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { waterPour,point } from './MolassesBakedBeansFood.svelte';
  import { bowl,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { pea,peas,pork,belly,cube,pot,peaSurface,stock,simmer } from './SnertDutchSplitPeaSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const patches=[[-40,0],[-20,4],[4,-1],[24,-3],[38,0]];
  const items=[{k:'belly',dx:-86,dy:4,at:.45,x:184,y:108,s:.44},{k:'chop',dx:-65,dy:-10,at:.56,x:139,y:113,s:.56},{k:'cube',dx:-26,dy:7,at:.66,x:164,y:116,s:.79}];
</script>

{#snippet cover(lift:number)}
  {#if lift<1}<g transform="translate({160+31*lift} {111-59*lift}) rotate({16*lift}) scale(.65 .85)" opacity={1-ease(lift,.75,1)}>{@render lid()}</g>{/if}
{/snippet}
{#snippet foam(i:number)}
  <path d="M-11 0 Q-13 -4 -8 -5 Q-8 -9 -3 -7 Q0 -11 4 -7 Q10 -9 11 -4 Q15 -3 13 1 Q15 5 10 5 Q6 8 2 5 Q-3 9 -7 5 Q-13 6 -11 0Z" fill="#e6dfb4" stroke="#bdb997" stroke-width="1"/>
  <g stroke="#fff6d8" fill="none" stroke-width="1.3"><ellipse cx="-6" cy="-1" rx="2.5" ry="1.8"/><circle cx="-.4" cy="-3" r="1.7"/><ellipse cx="6" cy="1" rx="2.7" ry="1.6"/></g>
{/snippet}
{#snippet meatInPot(cook:number)}
  <g transform="translate(184 108) scale(.44 .37)">{@render belly(cook)}</g>
  <g transform="translate(139 113) scale(.56 .40)">{@render pork(cook)}</g>
{/snippet}

{#if step===1}
  {@const water=part(p,0,.37)}
  {@const level=ease(water,.23,.8)}
  {@const turn=27*(ease(p,.25,.38)-ease(p,.76,.83))}
  {@const away=ease(p,.75,.84)}
  {@const hot=ease(p,.72,.95)}
  {@render pot(hot,'#85766a')}
  {#if level>0}<ellipse cx="160" cy={115-3*level} rx={60.3*Math.sqrt(level)} ry={15.1*level} fill="#abc9bc" stroke="none"/>{/if}
  {#if hot>0}<ellipse cx="160" cy="112" rx="60" ry="15.1" fill={stock} opacity={hot} stroke="none"/>{/if}
  {#if away<1}<g transform="translate(140 66) rotate({turn}) translate(-61 0) scale(.94 1.08)" opacity={1-away}>{@render plate()}</g>{/if}
  {#each peas as s (s.i)}
    {@const at=.314+.117*(1+s.x)/2+.023*(s.i%3)}
    {@const slide=ease(p,at-.07,at)}
    {@const drop=part(p,at,at+.135)}
    {@const from=point(140,66,1,turn,(-25+s.x*18)*(1-slide),(-4+s.y*7)*(1-slide))}
    <g transform="translate({mix(from[0],160+53*s.x,drop)} {mix(from[1],112+12*s.y,drop*drop)}) rotate({s.angle+turn*(1-drop)}) scale({mix(.78,.94,drop)} .70)">{@render pea(s.i)}</g>
  {/each}
  {#each items as item (item.k)}
    {@const slide=ease(p,item.at-.11,item.at)}
    {@const drop=part(p,item.at,item.at+.12)}
    {@const from=point(140,66,1,turn,item.dx*(1-slide),item.dy*(1-slide))}
    {@const dissolve=item.k==='cube'?ease(p,.79,.905):0}
    {#if dissolve<1}<g transform="translate({mix(from[0],item.x,drop)} {mix(from[1],item.y,drop*drop)}) rotate({turn*(1-drop)}) scale({item.s*(1-dissolve)} {item.s*mix(1,.75,drop)*(1-dissolve)})">
      {#if item.k==='chop'}{@render pork(.26*hot)}{:else if item.k==='belly'}{@render belly(0)}{:else}{@render cube()}{/if}
    </g>{/if}
  {/each}
  {@render waterPour(water,178,112,'2 L')}{@render simmer(p,hot)}
{:else if step===2}
  {@const heat=1-.70*ease(p,.025,.18)}
  {@const opening=1-ease(p,.09,.265)+ease(p,.416,.52)-ease(p,.76,.88)}
  {@const cooking=ease(p,.18,.96)}
  {@const stir=part(p,.535,.735)*2*Math.PI}
  {@const dip=ease(p,.485,.54)-ease(p,.735,.77)}
  {@render pot(heat,stock)}{@render peaSurface(cooking,stir*.7)}{@render meatInPot(.26+.74*cooking)}{@render simmer(p,heat)}
  {#if dip>0}<g opacity={Math.min(1,dip*3)}><WoodenSpoon x={158+43*Math.cos(stir)} y={113+8*Math.sin(stir)-33*(1-dip)} angle={24+14*Math.cos(stir)}/></g>{/if}
  {@render cover(opening)}{@render clock(258,66,'45 min',cooking)}
{:else if step===3}
  {@const lift=ease(p,.013,.185)}
  {@const dip=ease(p,.165,.30)}
  {@const sweep=part(p,.295,.58)}
  {@const carry=ease(p,.585,.77)}
  {@const dump=ease(p,.78,.86)}
  {@const away=ease(p,.865,.98)}
  {@const x=mix(110+94*sweep,263,carry)+22*away}
  {@const y=mix(78+33*dip,121,carry)-37*Math.sin(Math.PI*carry)-36*away}
  {@render pot(.30,stock)}{@render peaSurface(1)}{@render meatInPot(1)}{@render simmer(p,.28)}
  <g transform="translate(269 145) scale(.53 .55)">{@render bowl()}</g>
  {#if dip>0 && away<1}<g transform="translate({x} {y}) rotate({-17-24*dump}) scale(.79)" opacity={Math.min(1,dip*3)*(1-away)}>{@render slotted()}</g>{/if}
  {#each patches as s,i (s)}
    {@const pick=ease(sweep,(s[0]+37)/94,(s[0]+54)/94)}
    {@const raft=ease(p,.096+.008*i,.229+.008*i)}
    {@const xx=mix(160+s[0],x-7+3.6*i,pick)}
    {@const yy=mix(112+s[1],y-1.6-(i%2),pick)}
    {#if raft>0}<g transform="translate({mix(xx,260+i*4.4,dump)} {mix(yy,144+i%2*2,dump*dump)}) scale({raft*(1-.39*pick)} {raft*(.74-.25*pick)})">{@render foam(i)}</g>{/if}
  {/each}
  {@render cover(lift)}
{:else if step===8}
  {@const probe=.67+.26*(ease(p,.022,.18)-ease(p,.32,.412))}
  {@const close=ease(p,.40,.48)}
  {@const carry=ease(p,.475,.716)}
  {@const away=ease(p,.723,.79)}
  {@const x=mix(106,249,carry)}
  {@const y=mix(113,131,carry)-58*Math.sin(Math.PI*carry)}
  <g transform="translate(-33 0)">{@render pot(.30,stock)}{@render peaSurface(1)}<g transform="translate(184 108) scale(.44 .37)">{@render belly()}</g>{@render simmer(p,.25)}</g>
  <g transform="translate(250 136) scale(.83 .88)">{@render plate()}</g>
  <g transform="translate({x} {y}) scale({mix(.56,.85,carry)} {mix(.40,.79,carry)})">{@render pork()}</g>
  {#if p<.414}<g transform="translate(106 113) scale(.98) translate(-171 -134)">{@render thermometer(probe,'63°C')}</g>{/if}
  {#if close>0 && away<1}<g transform="translate({x+5+19*away} {y-2-29*(1-close+away)}) scale(.78)" opacity={Math.min(1,close*4)*(1-away)}>{@render tongs(1-close+away)}</g>{/if}
  {#if p<.39}<g opacity={1-ease(p,.30,.39)}>{@render clock(56,54,'45 min',1)}</g>{/if}
  {#if carry>.97}<g opacity={ease(p,.704,.77)}>{@render clock(250,79,'3 min',ease(p,.726,.97))}</g>{/if}
{/if}
