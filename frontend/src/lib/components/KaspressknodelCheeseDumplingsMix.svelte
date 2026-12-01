<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import Skillet from './Skillet.svelte';
  import { burner, fat, measuringCup } from './CarbonaraFood.svelte';
  import { butter } from './BeefStroganoffFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { shells, eggContents } from './CrackedEgg.svelte';
  import { bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { breadCube } from './TiroleanDumplingsFood.svelte';
  import { crumbSites, crumbMix, shreds, ribbon, flecks, onions, dice, powder } from './KaspressknodelCheeseDumplingsFood.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const eggs=[[-27,125],[28,189]];
</script>

{#snippet basin()}
  <g transform="translate(160 128) scale(1.23 1.03)">{@render bowl()}</g>
{/snippet}

{#snippet bread(wet:number, motion:number, folded:number)}
  {#each crumbSites as s (s.i)}
    {@const theta=.45*Math.sin(motion*Math.PI*4)}
    <g transform="translate({160+(s.x*Math.cos(theta)-s.y*Math.sin(theta))*(64-7*folded)} {124+(s.y*Math.cos(theta)+s.x*Math.sin(theta))*12+1.6*wet}) rotate({s.angle*.5+9*Math.sin(theta)}) scale({(1+.12*wet)*(1-.55*folded)} {(1-.12*wet)*(1-.63*folded)})" opacity={1-folded}>
      {@render breadCube(s.i,wet)}
    </g>
  {/each}
{/snippet}

{#snippet fold(t:number, x=160, y=125)}
  {@const reach=ease(t,0,.12)-ease(t,.86,1)}
  {@const f=2*part(t,.11,.86)}
  {@const a=f*2*Math.PI}
  {#if reach>0}
    <g opacity={Math.min(1,4*reach)}><WoodenSpoon x={x-41*Math.cos(a)} y={y+6*Math.sin(a)-10*Math.max(0,-Math.sin(a))-34*(1-reach)} angle={15+19*Math.sin(a)}/></g>
  {/if}
{/snippet}

{#snippet soak()}
  {@const tip=ease(p,.025,.12)-ease(p,.34,.44)}
  {@const pour=ease(p,.135,.34)}
  {@const stream=ease(p,.12,.155)-ease(p,.32,.355)}
  {@const leave=ease(p,.355,.47)}
  {@const absorb=ease(p,.63,.95)}
  {@const pool=pour*(1-absorb)}
  {@const turn=part(p,.40,.73)}
  {@render basin()}
  {#if pool>0}<ellipse cx={mix(165,160,pour)} cy="127" rx={78*Math.sqrt(pool)} ry={14*Math.sqrt(pool)} fill="#fff7de" stroke="#d7cdb5" stroke-width="1.2"/>{/if}
  {@render bread(.32*pour+.68*absorb,turn,0)}
  {#if stream>0}<path d="M169 66 q-4 18 -5 {58*stream}" fill="none" stroke="#f9efce" stroke-width="6.4"/><path d="M170 66 q-4 16 -5 {58*stream}" fill="none" stroke="#fffdf2" stroke-width="2"/>{/if}
  {#if leave<1}<g transform="translate({169+45*leave} {66-65*leave}) rotate({-73*tip}) scale(.83) translate(27 25)" opacity={1-leave}>{@render measuringCup(1-pour,'#fff6dd')}</g>{/if}
  {#if p>=.31 && p<.58}<g opacity={ease(p,.31,.34)*(1-ease(p,.52,.58))}>{@render seasoning(part(p,.31,.54),'salt',133,123,26)}</g>{/if}
  {@render fold(turn)}
{/snippet}

{#snippet enrich()}
  {@const add=part(p,.01,.36)}
  {@const stir=part(p,.58,.98)}
  {@const blend=ease(stir,.15,.87)}
  {@const wave=Math.sin(stir*Math.PI*4)}
  {@const herb=part(p,.46,.64)}
  {@render basin()}
  {#if blend>0}<g transform="translate({160+3*wave} 126)" opacity={blend}>{@render crumbMix(0,0)}</g>{/if}
  {#if blend<1}{@render bread(1,stir,blend)}{/if}
  {#if add<1}{@render feeder(add)}{/if}
  {#if blend<1}
    {#each shreds as s (s.i)}
      <g transform={transfer(add,s.i,shreds.length,160+55*s.x+5*wave,123+10*s.y-4*(1-s.x*s.x),s.angle,.93)} opacity={1-blend}>{@render ribbon(s.i)}</g>
    {/each}
  {/if}
  {#each eggs as e,i (e)}
    {@const egg=part(p,.28+i*.105,.49+i*.105)}
    {@const drop=ease(egg,.26,.61)}
    {#if egg>0 && egg<1}<g transform="translate({e[0]} 0)" opacity={ease(egg,0,.09)}>{@render shells(egg)}</g>{/if}
    {#if drop>0 && blend<1}<g transform="translate({mix(179+e[0],e[1],drop)+wave*6} {mix(62,124,drop*drop)}) scale({.48+.38*drop+blend*.62} {.57+.22*drop-.49*blend})" opacity={1-blend}>{@render eggContents()}</g>{/if}
  {/each}
  {#if herb>0 && herb<1}<g transform="translate({163+29*(1-ease(herb,0,.18))+40*ease(herb,.76,1)} {69-20*ease(herb,.76,1)}) rotate({-31*ease(herb,.1,.35)}) scale(.76)" opacity={ease(herb,0,.09)-ease(herb,.76,1)}>{@render spoon()}</g>{/if}
  {#if herb>0 && blend<1}
    {#each dice as s (s.i)}
      {@const fall=part(herb,.18+.013*s.i,.42+.013*s.i)}
      <g transform="translate({mix(163+5*s.x,159+29*s.x,fall)+4*wave} {mix(67+3*s.y,124+6*s.y,fall*fall)}) rotate({s.angle}) scale(.73)" opacity={ease(herb,0,.09)*(1-blend)}>{@render flecks(0,0)}</g>
    {/each}
  {/if}
  {@render fold(stir)}
{/snippet}

{#snippet fryOnion()}
  {@const drop=ease(p,.06,.18)}
  {@const melt=ease(p,.18,.38)}
  {@const leave=ease(p,.16,.26)}
  {@const add=part(p,.30,.62)}
  {@const brown=ease(p,.58,.93)}
  {@const stir=part(p,.51,.98)}
  {@const theta=.55*Math.sin(stir*4*Math.PI)}
  {@render burner(146,173,.7)}<Skillet/>{@render fat(melt*1.12,.28)}
  {#if leave<1}<g transform="translate({141-76*leave} {71-39*leave}) rotate({-27*drop}) scale(.88)" opacity={1-leave}>{@render spoon()}</g>{/if}
  {#if melt<1}<g transform="translate({mix(141,146,drop)} {mix(67,118,drop*drop)}) scale({.94*(1-melt)})">{@render butter()}</g>{/if}
  {#if p>=.30 && add<1}<g opacity={ease(p,.30,.33)}>{@render feeder(add)}</g>{/if}
  {#if p>=.30}
    {#each dice as d (d.i)}
      <g transform={transfer(add,d.i,dice.length,146+74*(d.x*Math.cos(theta)-d.y*Math.sin(theta)),120+19*(d.y*Math.cos(theta)+d.x*Math.sin(theta)),d.angle,1.08-.15*brown)} opacity={ease(p,.30,.33)}>{@render onions(brown)}</g>
    {/each}
  {/if}
  {@render fold(stir,146,122)}
{/snippet}

{#snippet foldOnions()}
  {@const add=part(p,.015,.59)}
  {@const leave=ease(add,.78,.99)}
  {@const angle=ease(add,.015,.29)*.39}
  {@const lipY=86}
  {@const stir=part(p,.48,.96)}
  {@const blend=ease(stir,.15,.89)}
  {@const wave=Math.sin(stir*Math.PI*4)}
  {@render basin()}
  <g transform="translate({160+4*wave} {126-2*Math.max(0,wave)}) rotate({2.5*wave})">{@render crumbMix(0,blend)}</g>
  {#if leave<1}
    <g transform="translate({141-51*leave} {lipY-33*leave}) rotate({angle*180/Math.PI}) scale(.53) translate(-243 -120)" opacity={1-leave}><g transform="translate(292 0) scale(-1 1)"><Skillet/>{@render fat(.9,.32)}</g></g>
  {/if}
  {#if blend<1}
    {#each dice as d (d.i)}
      {@const at=.25+.42*d.i/(dice.length-1)}
      {@const slide=1-ease(add,at-.14,at)}
      {@const fall=part(add,at,at+.18)}
      {@const dx=(-97+74*d.x)*.53*slide}
      {@const dy=19*d.y*.53*slide}
      <g transform="translate({mix(141+dx*Math.cos(angle)-dy*Math.sin(angle),160+52*d.x,fall)+wave*6} {mix(lipY+dx*Math.sin(angle)+dy*Math.cos(angle),122+11*d.y,fall*fall)}) rotate({d.angle}) scale({mix(.49,.86,fall)*(1-.56*blend)})" opacity={1-blend}>{@render onions(1)}</g>
    {/each}
  {/if}
  {@render fold(stir)}
{/snippet}

{#snippet knead()}
  {@const tip=ease(p,.02,.15)}
  {@const leave=ease(p,.32,.44)}
  {@const amount=ease(p,.13,.34)}
  {@const work=part(p,.37,.93)*3}
  {@const s=work%1}
  {@const lift=Math.sin(Math.PI*part(s,0,.56))}
  {@const press=Math.sin(Math.PI*part(s,.49,.98))}
  {@const smooth=ease(p,.39,.91)}
  {@const reach=ease(p,.34,.42)-ease(p,.9,.99)}
  {@render basin()}
  <g transform="translate({160+6*lift-3*press} {126-4*lift+2*press}) rotate({7*lift-4*press}) scale({1-.10*lift+.10*press} {1+.14*lift-.15*press})">
    {@render crumbMix(smooth,1)}
    {#if amount>0 && smooth<1}<g transform="translate(-5 -3) scale({.84*amount*(1-.45*smooth)} {.63*amount*(1-.68*smooth)})" opacity={1-smooth}>{@render powder()}</g>{/if}
    <path d="M-48 0 Q-44 -17 -28 -19 Q-11 -18 -9 -7 Q-22 -13 -32 -3 Q-42 5 -48 0Z" fill="#ebd39e" stroke="#b69b6b" stroke-width="1.6" opacity={lift}/>
  </g>
  {#if leave<1}<g transform="translate({143-37*leave} {68-36*leave}) rotate({35*tip}) scale(.60) translate(-69 0)" opacity={1-leave}>
    {@render bowl()}{#if amount<1}<g transform="scale({1.45*(1-amount)} {.94*(1-amount)})">{@render powder()}</g>{/if}
  </g>{/if}
  {#each crumbSites as d (d.i)}
    {@const f=part(p,.125+.005*d.i,.226+.005*d.i)}
    {#if f>0 && f<1}<ellipse cx={mix(142+d.x*2,155+23*d.x,f)} cy={mix(68,122+5*d.y,f*f)} rx={2+d.i%2} ry="2" fill="#f4ead3" stroke="#d8cbb1" stroke-width=".45"/>{/if}
  {/each}
  {#if reach>0}
    <g opacity={Math.min(1,reach*3)}><WoodenSpoon x={128+32*ease(s,.05,.49)+13*press-32*ease(s,.77,1)} y={122-19*lift+6*press-33*(1-reach)} angle={-15+33*lift+23*press}/></g>
  {/if}
{/snippet}

{#if step===3}{@render soak()}
{:else if step===5}{@render enrich()}
{:else if step===7}{@render fryOnion()}
{:else if step===8}{@render foldOnions()}
{:else if step===9}{@render knead()}{/if}
