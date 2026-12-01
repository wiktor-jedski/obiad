<svelte:options namespace="svg" />

<script lang="ts">
  import { board, bowl, spoon, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { egg as wholeEgg } from './MushroomCroquetteFood.svelte';
  import { egg } from './MacaroniPieFood.svelte';
  import { filling as quark } from './CheeseBurekFood.svelte';
  import { butter } from './RadishPieFood.svelte';
  import { timer } from './PadThai.svelte';
  import { measuringCup, burner } from './CarbonaraFood.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { beat, cupPour, batterBowl } from './PancakeBatter.svelte';
  import { cloth } from './PierogiFood.svelte';
  import { mound } from './CarrotPancakesFood.svelte';
  import { dough } from './PierogiDough.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const grains = sites(30), pores = sites(19);
  const milk = '#fff8e4', starter = '#e8d5a9', eggWash = '#edc365';
</script>

{#snippet chillShelf()}
  {@const wait = ease(p,.58,.96)}
  <g transform="translate(-127 10) scale(.87)">{@render fridge()}</g>
  <g transform="translate(118 59) scale(.68 .66)">{@render board()}</g>
  {#each [[58,114,165,116],[67,125,200,146],[84,118,255,140],[49,113,239,105]] as a,i (a)}
    {@const move = ease(p,.025+i*.072,.34+i*.074)}
    <g transform="translate({mix(a[0],a[2],move)} {mix(a[1],a[3],move)-24*Math.sin(Math.PI*move)}) scale({mix(.38,.82,move)})">
      {#if i===0}{@render measuringCup(.76,milk)}
      {:else if i===1}{@render wholeEgg(true)}
      {:else if i===2}{@render butter()}
      {:else}<g transform="scale(.50)">{@render bowl()}</g><g transform="scale(.87)">{@render quark()}</g>{/if}
      {#if i<2}<g opacity={1-wait} fill="#bedce5" stroke="#7ca6b7" stroke-width="1"><path d="M-7 0 q-5 7 -1 8 q6 .3 1 -8Z M2 4 q-4 5 -1 6 q5 1 1 -6Z" /></g>{/if}
    </g>
  {/each}
  <g transform="translate(147 8) scale(.88)" opacity={ease(p,.42,.6)}>{@render timer('',wait)}</g>
{/snippet}

<!-- The lip stays fixed while either the pot or a mixing bowl pours. -->
{#snippet pour(t:number, x:number, y:number, color:string, pot:boolean)}
  {@const tip = ease(t,.06,.27)-ease(t,.72,.92)}
  {@const out = ease(t,.73,1)}
  {@const head = part(t,.24,.34)}
  {@const tail = part(t,.66,.76)}
  {#if out<1}<g transform="translate({x-68*out} {y-46*out}) rotate({43*tip}) scale(.57)" opacity={1-out}>
    {#if pot}
      {@const level = 1-ease(t,.24,.67)}
      <g transform="translate(-224 -112)"><SoupVessel/>
        {#if level>0}<ellipse cx={221-61*level} cy="112" rx={61*level} ry={15.5*Math.sqrt(level)} fill={color} stroke="none"/>{/if}
      </g>
    {:else}<g transform="translate(-69 0)">{@render batterBowl(color,1-ease(t,.24,.67))}</g>{/if}
  </g>{/if}
  {#if head>tail}<path d="M{x} {y} Q{x+11} {y+7} {x+14} 124" fill="none" stroke={color} stroke-width="5.6" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
{/snippet}

{#snippet dry(t:number, x:number, y:number, color:string, isSpoon:boolean, dissolve:number, spread=29)}
  {@const tip = ease(t,.01,.23)-ease(t,.66,.84)}
  {@const gone = ease(t,.68,1)}
  {@const used = ease(t,.20,.63)}
  {#if t>=0 && gone<1}
    <g transform="translate({x-49*gone} {y-38*gone}) rotate({isSpoon?-53*tip:40*tip})" opacity={1-gone}>
      {#if isSpoon}<g transform="scale(.72)">{@render spoon()}<g transform="translate(-1 -4) scale(.25 .31)">{@render mound(1-used,color,true)}</g></g>
      {:else}<g transform="scale(.49) translate(-68 0)">{@render bowl()}<g transform="translate(0 -3)">{@render mound(1-used,color,true)}</g></g>{/if}
    </g>
  {/if}
  {#each grains as s (s.i)}
    {@const drop = part(t,.20+.012*s.i,.43+.013*s.i)}
    {#if drop>0 && dissolve<1}<ellipse cx={mix(x,151+s.x*spread,drop)} cy={mix(y,122+7*s.y,drop*drop)} rx={isSpoon?1.8:3.1} ry={isSpoon?1.25:1.9} fill={color} stroke={isSpoon?'#aa966e':'#c6b796'} stroke-width=".65" opacity={1-dissolve}/>{/if}
  {/each}
{/snippet}

{#snippet surface(rise:number)}
  <ellipse rx={57+6*rise} ry={11+5*rise} cy={-1-3*rise} fill={starter} stroke="#bb9d73" stroke-width="1.3"/>
  <path d="M-45 0 q15 -9 35 -7 m28 12 q17 1 25 -4" transform="translate(0 {-rise*3})" fill="none" stroke="#fae9c9" stroke-width="2"/>
  {#if rise>0}{#each pores as s (s.i)}<ellipse cx={52*s.x} cy={-5+11*s.y} rx={2+s.i%3} ry={1+s.i%2} fill="#c7af86" stroke="#f7e9c8" stroke-width="1" opacity={rise}/>{/each}{/if}
{/snippet}

{#snippet rise(ball:boolean)}
  {@const elapsed = ease(p,.38,.76)}
  {@const dust = part(p,.03,.24)}
  {@const cover = ease(p,.21,.38)-ease(p,.76,.95)}
  <g transform="translate(160 126)">{@render bowl()}
    {#if ball}<g transform="translate(0 {-2-3*elapsed}) scale({.90+.24*elapsed} {.71+.21*elapsed})">{@render dough(0)}</g>
    {:else}{@render surface(elapsed)}{/if}
    {#each grains as s (s.i)}
      {@const fall = part(dust,.015*s.i,.44+.015*s.i)}
      {#if fall>0}<circle cx={mix(-46+2.9*s.i,s.x*(ball?35:48)*(1+.12*elapsed),fall)} cy={mix(-64,ball?-14-8*elapsed+6*s.y:-4-4*elapsed+7*s.y,fall*fall)} r={1.05+(s.i%3)*.25} fill="#fff7e2" stroke="#caba97" stroke-width=".4"/>{/if}
    {/each}
  </g>
  {#if p<.27}<g transform="translate({111+91*dust} {50-50*ease(p,.21,.27)}) scale(.40)" opacity={1-ease(p,.21,.27)}>{@render sieve()}<ellipse rx="47" ry="8" fill="#fcf3dc"/></g>{/if}
  {#if cover>0}<g transform="translate({160+57*(1-cover)} {118-94*(1-cover)-elapsed*4}) scale(1.26 {1.12+.08*elapsed})" opacity={Math.min(1,cover*5)}>{@render cloth()}</g>{/if}
  {#if p>.31}<g opacity={ease(p,.31,.41)}>{@render clock(254,51,'1 h',elapsed)}</g>{/if}
{/snippet}

{#if step===1}{@render chillShelf()}
{:else if step===2}
  {@const t = part(p,0,.49)}
  {@const warm = ease(p,.31,.85)}
  {@render burner(160,168,.64*(ease(p,.05,.22)-ease(p,.84,.98)))}<SoupVessel/>
  {#if t>.25}<ellipse cx="160" cy="113" rx={58*Math.sqrt(ease(t,.25,.76))} ry={13.5*Math.sqrt(ease(t,.25,.76))} fill={milk} stroke="#cfc5ae" stroke-width="1.2"/>{/if}
  {@render cupPour(t,166,113,milk,.42,57)}
  <g transform="translate(-11 -22)">{@render thermometer(.65+.35*warm,'37°C')}</g>
{:else if step===3}
  {@const stir = part(p,.55,.96)}
  {@const turn = stir*12.6}
  {@const smooth = ease(stir,.12,.87)}
  <g transform="translate(160 126)">{@render batterBowl(milk,ease(p,.07,.19))}<ellipse rx="61" ry="12.4" fill="#efdfbd" stroke="none" opacity={smooth}/></g>
  {#if p<.28}{@render pour(part(p,0,.28),136,60,milk,true)}{/if}
  {#if p>=.21}{@render dry(part(p,.21,.48),119,67,'#c7a87c',false,smooth)}{/if}
  {#if p>=.41}{@render dry(part(p,.41,.69),176,61,'#fff7e5',true,smooth)}{/if}
  {#if stir>0 && stir<1}<g opacity={ease(stir,0,.12)-ease(stir,.88,1)}><WoodenSpoon x={160+35*Math.sin(turn)} y={122+7*Math.cos(turn)-31*(1-ease(stir,0,.12))} angle={22+10*Math.sin(turn)}/></g>{/if}
{:else if step===5}
  {@const t = part(p,0,.54)}
  {@const whip = part(p,.4,.98)}
  {@const smooth = ease(whip,.12,.88)}
  <g transform="translate(160 126)">{@render batterBowl('#efdfbd')}
    <g opacity={1-smooth}>{@render mound(.9*ease(t,.36,.83),'#f5e9d1',true)}</g>
    <g opacity={smooth}>{@render surface(0)}</g>
  </g>
  {@render dry(t,142,69,'#f5e9d1',false,smooth)}{@render beat(160,124,whip)}
{:else if step===6 || step===11}{@render rise(step===11)}
{:else if step===8}
  {@const work = part(p,.24,.98)}
  {@const gather = ease(p,.24,.56)}
  {@const butterIn = ease(p,.64,.78)}
  {@const absorbed = ease(p,.76,.95)}
  <g transform="translate(160 126)">{@render bowl()}
    <g opacity={1-gather}>{@render surface(1)}{@render mound(.76*ease(p,.08,.23),'#f2e7ca',true)}</g>
    <g transform="scale({.72+.2*gather} {.64+.13*gather})" opacity={gather}>{@render dough(1,.16*Math.sin(work*19)**2,.35*Math.max(0,Math.sin(work*20)))}
      <path d="M-39 1 Q-26 -13 -14 -10 Q-20 -2 0 -7 Q14 -12 23 -6 Q3 -9 -6 -2 Q-25 4 -39 1Z" fill="#e8b34e" stroke="#f5cb6b" opacity={butterIn*(1-absorbed)}/>
    </g>
  </g>
  {@render dry(part(p,0,.30),137,61,'#f5ead3',false,gather)}
  {#if p>=.15}{@render dry(part(p,.15,.43),179,60,'#a78e5b',true,ease(p,.32,.55))}{/if}
  {#if p>=.56 && p<.87}{@render pour(part(p,.56,.87),132,63,'#eebc50',true)}{/if}
  {#if work>0 && work<1}<g opacity={ease(work,0,.08)-ease(work,.93,1)}><WoodenSpoon x={160+28*Math.sin(work*19)} y={118+6*Math.cos(work*19)-31*(1-ease(work,0,.1))} angle={19+13*Math.sin(work*19)}/></g>{/if}
{:else if step===9}
  {@const whip = part(p,.02,.56)}
  {@const picked = ease(p,.62,.68)}
  {@const carry = ease(p,.68,.82)}
  {@const tip = ease(p,.82,.87)}
  {@const off = ease(p,.90,.99)}
  <g transform="translate(123 125)">{@render bowl()}{@render egg(ease(whip,.16,.85),0)}</g>
  <g transform="translate(249 140) scale(.42)">{@render bowl()}<ellipse rx={39*ease(p,.86,.92)} ry={8*ease(p,.86,.92)} fill={eggWash} stroke="none"/></g>
  {@render beat(123,124,whip)}
  {#if p>.51 && off<1}<g transform="translate({mix(145,246,carry)+29*off} {mix(124,118,carry)-32*Math.sin(Math.PI*carry)-36*(1-ease(p,.51,.63))-53*off}) rotate({-42*tip}) scale(.75)" opacity={ease(p,.51,.59)-off}>
    {@render spoon()}<ellipse transform="rotate(-20)" rx={10.8*picked*(1-ease(p,.84,.91))} ry="3.5" fill={eggWash} stroke="none"/>
  </g>{/if}
  {#if p>.84 && p<.92}<path d="M244 119 Q246 129 248 140" fill="none" stroke={eggWash} stroke-width={3*(ease(p,.84,.86)-ease(p,.89,.92))}/>{/if}
{:else if step===10}
  {@const cycle = part(p,.28,.96)*3}
  {@const f = cycle-Math.min(2,Math.floor(cycle))}
  {@const fold = ease(f,.02,.33)-ease(f,.46,.78)}
  {@const press = ease(f,.32,.57)-ease(f,.68,.96)}
  {@const smooth = ease(p,.37,.93)}
  <g transform="translate(160 126)">{@render bowl()}
    <path d="M-59 1 Q-55 -7 -32 -8 Q-14 -7 -20 -10 Q-43 -17 -53 -10 Q-60 -9 -59 -3Z M26 -6 Q53 -10 59 -3 Q50 2 38 3Z" fill="#d9bb8d" stroke="#c0a376" opacity={1-smooth}/>
    <ellipse cx="-17" cy="0" rx={38*ease(p,.10,.24)} ry={8*ease(p,.10,.24)} fill={eggWash} stroke="none" opacity={1-smooth}/>
    <g transform="translate({3*fold} {-2-3*fold}) scale({.92-.02*smooth} {.77-.06*smooth})">{@render dough(1-smooth,press*.7,fold*.85)}
      <path d="M-28 -10 q10 -10 21 -9 m9 20 q13 -2 20 -8" stroke="#f1c96b" fill="none" stroke-width="4" opacity={ease(p,.11,.25)*(1-smooth)}/>
    </g>
  </g>
  {#if p<.35}{@render pour(part(p,0,.35),133,62,eggWash,false)}{/if}
  {#if cycle>0 && cycle<3}<g opacity={ease(cycle,0,.16)-ease(cycle,2.78,3)}><WoodenSpoon x={139+25*press+13*fold} y={109-12*fold+14*press} angle={-27+34*press}/></g>{/if}
{/if}
