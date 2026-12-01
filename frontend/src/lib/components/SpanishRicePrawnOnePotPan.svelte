<svelte:options namespace="svg" />
<script lang="ts">
  import type { Snippet } from 'svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { cover, oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { sites, strip } from './MejadraKitchen.svelte';
  import { tipped, transfer, type Lip } from './KungPoPrawnsFood.svelte';
  import { pepperRibbon } from './PaprikaCreamPorkStewFood.svelte';
  import { coin } from './ChorizoSoftBoiledEggSaladFood.svelte';
  import { bite } from './StuffedPepperFood.svelte';
  import { openedCan, bubbles } from './ChiliConCarneFood.svelte';
  import { longGrain } from './CurryRiceWithChickenFood.svelte';
  import { kettle, water } from './BeefStewFood.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { meat as prawn } from './PrawnFennelBisqueFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';

  let { step, progress:p }: { step:number; progress:number } = $props();
  const id = $props.id();
  const veg = sites(45), rice = sites(132), tomatoBits = sites(17), prawns = sites(11);
  const fryPlate: Lip = {x:146,y:79,r:85,s:.65};
  const riceBowl: Lip = {x:139,y:75,r:70,s:.71};
  const chilledBowl: Lip = {x:148,y:78,r:70,s:.75};
  function stage(n:number,a:number,b:number) { return step===n ? part(p,a,b) : Number(step>n); }

  const oily = $derived(ease(stage(6,.03,.18)));
  const loadingVeg = $derived(stage(6,.18,.61));
  const soft = $derived(ease(stage(6,.57,.93)));
  const loadingRice = $derived(stage(7,0,.28));
  const can = $derived(stage(7,.27,.54));
  const juice = $derived(ease(can,.25,.80));
  const waterTime = $derived(stage(7,.52,.79));
  const wet = $derived(ease(waterTime,.28,.76));
  const absorbed = $derived(ease(stage(8,.28,.94)));
  const loadingPrawns = $derived(stage(10,0,.39));
  const splashTime = $derived(stage(10,.39,.61));
  const splash = $derived(ease(splashTime,.32,.76));
  const pink = $derived(ease(stage(11,.11,.89)));
  const cooked = $derived(.86*absorbed+.14*pink);
  const broth = $derived((.34*juice+.66*wet)*(1-.96*absorbed)+.16*splash*(1-pink));
  const lift = $derived(step===8 ? 1-ease(p,.025,.27) : step===9 ? ease(p,.015,.25) : 1);
  const stir = $derived(step===6 ? part(p,.55,.95) : step===7 ? part(p,.76,.98) : step===9 ? part(p,.25,.67) : step===10 ? part(p,.59,.97) : 0);
  const swing = $derived(Math.PI*2*part(stir,.09,.87));
  const push = $derived(.91*Math.sin(swing));
  const cs = $derived(Math.cos(push)), sn = $derived(Math.sin(push));
  const scrape = $derived(ease(stage(9,.70,.90)));
  const groove = $derived(scrape*(1-ease(stage(10,.64,.91))));
  const boil = $derived(step===6 ? .25*soft : step===7 ? .16+.65*wet : .73-.49*absorbed+.19*splash*(1-pink));

  function panPoint(u:number,v:number,rx:number,ry:number,clearTrail=true) {
    const x = 146+rx*(u*cs-v*sn), y = 120+ry*(u*sn+v*cs);
    if (!groove || !clearTrail) return {x,y};
    const h = part(x,113,174);
    const offset = y-(126-2*h-17*h*(1-h));
    const reach = 113+61*scrape;
    const sweep = groove*ease(x,105,116)*(1-ease(x,reach,reach+8));
    return {x,y:y+Math.sign(offset)*Math.max(0,10-Math.abs(offset))*sweep};
  }
</script>

{#snippet aromatics(i:number)}
  {#if i%6===0 || i%6===1}<g transform="scale(.90 {.91-.12*soft})">{@render strip(i,.32*soft)}</g>
  {:else if i%6===2 || i%6===3}<g style:filter={i%6===3?'hue-rotate(86deg) saturate(.74)':undefined} transform="scale(.71 {.76-.20*soft})">{@render pepperRibbon(i)}</g>
  {:else if i%6===4}{@render coin(i,.70*soft)}
  {:else}<g transform="scale(.72)">{@render bite('garlic')}<g transform="translate(5 2)">{@render bite('garlic')}</g></g>{/if}
{/snippet}
{#snippet grain(i:number)}{@render longGrain(i,cooked,juice*(.35+.24*absorbed))}{/snippet}
{#snippet shrimp(i:number)}<g transform="rotate({i%3===0?166:0}) scale({.59-.03*pink} {.51+.035*pink})">{@render prawn(pink)}</g>{/snippet}

<!-- One trajectory per piece, from the level dish, across its tipping rim, to the pan. -->
{#snippet batch(t:number,lip:Lip,points:typeof rice,rx:number,ry:number,food:Snippet<[number]>,platter:boolean,enter:boolean,submerged:number)}
  {@const incoming = enter ? 1-ease(t,0,.1) : 0}
  <g transform="translate({-22*incoming} {-17*incoming})" opacity={1-incoming}>
    {#if t<1}
      {@const leave = ease(t,.84,1)}
      <g transform="translate({-14*leave} {-4*leave}) {tipped(t,lip)}" opacity={1-leave}>
        {#if platter}{@render plate()}{:else}{@render bowl()}{/if}
      </g>
    {/if}
    {#each points as s (s.i)}
      {@const end = panPoint(s.x,s.y,rx,ry,points!==prawns)}
      {@const pos = t<1 ? transfer(t,lip,(lip.r-14)*s.x,(platter?16:12)*s.y,end.x,end.y,s.i) : {x:end.x,y:end.y,turn:0,fall:1}}
      <g transform="translate({pos.x} {pos.y}) rotate({s.angle*(.26+.74*pos.fall)+pos.turn+push*22}) scale({mix(lip.s,1,pos.fall)})" opacity={1-submerged*pos.fall*(s.i%4?.70:.28)}>{@render food(s.i)}</g>
    {/each}
  </g>
{/snippet}

{#snippet cannedTomatoes()}
  {#each tomatoBits as s (s.i)}
    {@const from = .25+.021*s.i}
    {@const f = part(can,from,from+.17)}
    {#if f>0}
      {@const pos = panPoint(-s.y,s.x,80,22)}
      {@const drop = ease(f,.73,1)}
      <g transform="translate({mix(158+2*s.x,pos.x,drop)} {mix(62,120,f*f)+(pos.y-120)*drop}) rotate({s.angle+65*f+push*19}) scale({.65+.25*drop} {.72-.18*absorbed})" opacity={1-.41*broth}>{@render bite('tomato')}</g>
    {/if}
  {/each}
  {#if step===7 && p>=.27 && can<1}
    {@const arrive = ease(can,0,.10)}
    {@const leave = ease(can,.83,1)}
    {@const tip = ease(can,.09,.28)-ease(can,.78,.93)}
    {@render jet(can,.22,.73,158,62,156,120,'#bf5035',8)}
    <g transform="translate({158-16*(1-arrive)-38*leave} {62-24*(1-arrive)-20*leave}) rotate({111*tip}) scale(.94) translate(-19 0)" opacity={arrive-leave}>{@render openedCan('tomato',1-ease(can,.22,.79))}</g>
  {/if}
{/snippet}

{#snippet addWater(t:number,small:boolean)}
  {@const enter = ease(t,0,.12)}
  {@const leave = ease(t,.79,1)}
  {@const tip = ease(t,.10,.27)-ease(t,.72,.87)}
  {@const px = small?150:177}
  {@const py = small?72:62}
  {@const size = small?.54:.73}
  {@render jet(t,.25,.69,px,py,small?146:169,120,water,small?2.8:5.7)}
  <g transform="translate({px+22*(1-enter)+35*leave} {py-27*(1-enter)-34*leave}) rotate({-43*tip}) scale({size}) translate(66 42)" opacity={enter-leave}>
    {@render kettle((small?.31:.81)-(small?.11:.75)*ease(t,.26,.75),1,p,id+'-kettle',tip)}
  </g>
{/snippet}

<defs>
  <path id="{id}-trail" d="M111 126 Q132 117 148 119.5 Q164 119.5 176 124 Q165 122.6 151 123.6 Q131 123 119 126.7Z" />
  <clipPath id="{id}-sweep"><rect x="108" y="115" width={69*scrape} height="18" /></clipPath>
  <mask id="{id}-furrow" maskUnits="userSpaceOnUse" x="-60" y="-50" width="450" height="300">
    <rect x="-60" y="-50" width="450" height="300" fill="white" stroke="none" />
    {#if groove>0}<g clip-path="url(#{id}-sweep)"><use href="#{id}-trail" fill="black" stroke="none" opacity={groove} /></g>{/if}
  </mask>
</defs>
<g transform="translate(146 120) scale({1+.115*pink}) translate(-146 -120)">
  {@render burner(146,177,1)}<Skillet metalHandle />
  {#if oily>0}<g opacity={1-.95*absorbed}>{@render oil(oily,1,p)}</g>{/if}
  {#if splash>0 && groove>0}<use href="#{id}-trail" fill="#d3a26c" stroke="none" opacity={splash*groove} />{/if}
  <g mask={groove>0?`url(#${id}-furrow)`:undefined}>
    {#if loadingRice>.47}
      {@const fill = ease(loadingRice,.47,.85)}
      <g transform="translate(146 120) scale({Math.sqrt(fill)})">
        <path d="M-91 1 Q-93 -8 -75 -14 Q-56 -24 -34 -23 Q-21 -31 -1 -26 Q18 -30 34 -23 Q58 -26 74 -14 Q91 -11 92 0 Q91 10 76 14 Q64 23 43 23 Q23 30 3 26 Q-18 31 -37 23 Q-57 24 -71 15 Q-89 13 -91 1Z" fill={`color-mix(in srgb,#e3d3a9,#ca824a ${juice*100}%)`} stroke="#b19360" stroke-width="1.3" />
      </g>
    {/if}
    {#if broth>.001}
      {@const spread = Math.sqrt(juice)}
      <ellipse cx={mix(156,146,spread)} cy="120" rx={(89+7*wet)*spread} ry={(24+6.6*wet)*spread} opacity={Math.min(1,broth*2.35)} fill={`color-mix(in srgb,#ab4e34,#cf8352 ${wet*100}%)`} stroke="#ae623d" stroke-width="1.1"/>
    {/if}
  </g>
  {#if step>6 || p>=.18}{@render batch(loadingVeg,fryPlate,veg,80,21,aromatics,true,true,broth)}{/if}
  {#if step>=7}{@render batch(loadingRice,riceBowl,rice,87,24,grain,false,false,broth)}{@render cannedTomatoes()}{/if}
  {#if step>=10}
    {@render batch(loadingPrawns,chilledBowl,prawns,75,18,shrimp,false,false,0)}
  {/if}
  {#if boil>.01}{@render bubbles(p,boil)}{/if}
  {#if step===6}{@render oilBottle(.31*part(p,0,.22))}
  {:else if step===7 && p>=.52 && waterTime<1}{@render addWater(waterTime,false)}
  {:else if step===10 && p>=.39 && splashTime<1}{@render addWater(splashTime,true)}{/if}
  {#if stir>0 && stir<1}
    {@const touch = ease(stir,0,.10)-(step===9?0:ease(stir,.88,1))}
    <g opacity={touch}><WoodenSpoon x={146-50*Math.cos(swing)} y={120+13*Math.sin(swing)-32*(1-touch)} angle={26-16*Math.cos(swing)}/></g>
  {/if}
  {#if step===9 && p>=.67 && p<=.98}
    {@const reach = 1-ease(p,.90,.98)}
    {@const join = ease(p,.67,.70)}
    <g opacity={reach}><WoodenSpoon x={96+17*join+61*scrape} y={120+6*join-17*scrape*(1-scrape)-2*scrape-31*(1-reach)} angle={10+4*join+18*scrape}/></g>
  {/if}
  {#if step===8 || step===9}<g transform="translate(0 {70*lift})">{@render cover(lift,.17+.74*absorbed*(1-lift))}</g>{/if}
  {#if soft>0}<g opacity={.55*soft}>{@render steam(mix(69,102,lift),mix(101,95,lift),p)}</g>{/if}
</g>
{#if step===6 && p>.58}<g opacity={ease(p,.58,.65)}>{@render clock(263,48,'3 min',ease(p,.59,.93))}</g>
{:else if step===8 && p>.22}<g opacity={ease(p,.22,.31)}>{@render clock(259,48,'12 min',absorbed)}</g>
{:else if step===11}{@render clock(263,43,'~1 min',pink)}{/if}
