<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { part,mix,ease } from './ZucchiniKitchen.svelte';
  import { season } from './LiegeoiseSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { potato, bean, coin, garlic, herb, quarter, potatoes, beans, coins, cloves, herbs } from './ChorizoSoftBoiledEggSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const plateY=133;
  const places=sites(potatoes.length+beans.length+coins.length);
  const dishes=[...potatoes.map(v=>({kind:'potato' as const,i:v.i,x:-48+39*v.x,y:3+12*v.y})),...beans.map(v=>({kind:'bean' as const,i:v.i,x:20+35*v.x,y:-10+8*v.y})),...coins.map(v=>({kind:'coin' as const,i:v.i,x:38+v.x*.53,y:9+v.y*.57}))]
    .map((v,i)=>({...v,key:v.kind+v.i,place:places[i*13%places.length]})).sort((a,b)=>a.place.y-b.place.y);
  const wedges=[[-76,-17,-61],[-40,-22,27],[-3,-24,-48],[40,-20,35],[74,-14,-30],[-99,-1,-50],[-56,-2,43],[-17,-4,69],[17,-2,-44],[58,0,-55],[93,1,39],[-74,13,-56],[-38,16,60],[1,19,-61],[38,16,58],[71,13,-44]];
  const source=sites(wedges.length);
  const garlicAndHerbs=[...cloves.map(v=>({...v,isGarlic:true,key:'g'+v.i})),...herbs.map(v=>({...v,isGarlic:false,key:'p'+v.i}))];
</script>

{#snippet ingredient(kind:'potato'|'bean'|'coin',i:number,coat:number)}
  {#if kind==='potato'}{@render potato(i,coat)}
  {:else if kind==='bean'}<g transform="scale(.60 .89)">{@render bean(1)}{#if coat>0}<path d="M-24 -.2 q7 1 13 -.2" opacity={coat} stroke="#cac680" stroke-width="1.55" fill="none"/>{/if}</g>
  {:else}<g transform="scale(1.13)">{@render coin(i,1)}</g>{/if}
{/snippet}
{#snippet platter(toss:number, liquid:number, seasonLevel:number)}
  <g transform="translate(160 {plateY}) scale(1.50 1.57)">{@render plate()}</g>
  {#if liquid>0}<g transform="translate({mix(138,160,toss)} {plateY-1}) scale({Math.sqrt(liquid)} {Math.sqrt(liquid)})"><ellipse rx={40+57*toss} ry={10+12*toss} fill="#c58344" fill-opacity=".67" stroke="#b67840" stroke-width=".8"/><path d="M-28 4 q7 2 15 1" stroke="#f6ca83" stroke-width="1.5" fill="none"/></g>{/if}
  {#each dishes as v (v.key)}
    {@const h=Math.max(0,Math.sin(toss*4*Math.PI+v.place.i*.62))*Math.sin(Math.PI*toss)}
    {@const x=160+mix(v.x,98*v.place.x,toss)+8*h*Math.sign(v.x)}
    {@const y=plateY+mix(v.y,23*v.place.y,toss)-20*h}
    {@const shine=liquid*Math.max(toss,Math.max(0,1-Math.hypot((x-138)/37,(y-plateY)/17)))}
    <g transform="translate({x} {y}) rotate({mix(v.kind==='bean'?-12+v.i*3:v.i*16%52-26,v.place.angle,toss)+32*h})">
      {@render ingredient(v.kind,v.i,shine)}
      {#if seasonLevel>0 && v.i%2===0}<g opacity={seasonLevel} fill="#5b4b38" stroke="none"><ellipse cx="-2" cy="1" rx="1" ry=".85"/><path d="m2 -2 1.3 -.5 .6 .8 -1.5 .4Z" fill="#fff7de"/></g>{/if}
    </g>
  {/each}
{/snippet}
{#snippet dressingSolids(t:number,toss:number)}
  {@const tilt=ease(t,.06,.27)}
  {@const rad=-34*tilt*Math.PI/180}
  {#each garlicAndHerbs as v (v.key)}
    {@const order=v.isGarlic?(v.i+.3)/6:(v.i+.4)/26}
    {@const at=.31+.40*order}
    {@const slide=ease(t,at-.145,at)}
    {@const drop=part(t,at,at+.115)}
    {@const dx=(47+32*v.x)*(1-slide)}
    {@const dy=7*v.y*(1-slide)}
    {@const x=mix(138+dx*Math.cos(rad)-dy*Math.sin(rad),138+v.x*(17+69*toss)+22*toss,drop)}
    {@const y=mix(68+dx*Math.sin(rad)+dy*Math.cos(rad),plateY-1+v.y*(6+13*toss),drop*drop)}
    <g transform="translate({x} {y-5*Math.sin(Math.PI*toss)}) rotate({v.angle+tilt*24}) scale({mix(.49,v.isGarlic?.77:.95,drop)})">
      {#if v.isGarlic}{@render garlic(v.i,1)}{:else}{@render herb(v.i)}{/if}
    </g>
  {/each}
{/snippet}
{#if step===14}
  {@const t=part(p,.035,.43)}
  {@const toss=ease(p,.42,.80)}
  {@const leave=ease(t,.84,1)}
  {@const tilt=ease(t,.06,.27)}
  {@const remaining=1-ease(t,.29,.80)}
  {@render platter(toss,1-remaining,ease(p,.81,.97))}
  {#if leave<1}
    {@render stream(138,68,138,plateY-1,'#b57639',5.1,ease(t,.27,.34)-ease(t,.76,.83))}
    <g transform="translate({138+136*leave} {68-82*leave}) rotate({-34*tilt}) scale(.47) translate(-44 -118)">
      <Skillet/>
      {#if remaining>0}<ellipse cx={mix(146,49+62*remaining,tilt)} cy="119" rx={79*remaining} ry={18*remaining} fill="#b46c37" stroke="none"/>{/if}
    </g>
  {/if}
  {@render dressingSolids(t,toss)}
  {#if p>.40 && p<.85}
    {@const reach=ease(p,.40,.48)-ease(p,.79,.85)}
    {@const fold=(1-Math.cos(4*Math.PI*toss))*.5}
    <g opacity={reach}><WoodenSpoon x={86+55*fold} y={128-19*fold-40*(1-reach)} angle={-31+14*fold}/><WoodenSpoon x={235-53*fold} y={135-17*fold-40*(1-reach)} angle={32-15*fold}/></g>
  {/if}
  {@render season(part(p,.77,.91),134,plateY)}{@render season(part(p,.86,1),182,plateY,true)}
{:else if step===17}
  {@const add=part(p,.04,.94)}
  {@render platter(1,1,1)}{@render dressingSolids(1,1)}
  <g transform={tipPose(add,132,66,52,86)}>{@render plate()}</g>
  {#each wedges as w,i (w)}
    {@const order=i/(wedges.length-1)}
    {@const drop=ease(add,.24+.36*order,.43+.36*order)}
    <g transform={feedPose(add,132,66,52,source[i].x,source[i].y,order,160+w[0],plateY+w[1])}>
      <g transform="rotate({mix(55+source[i].angle,w[2],drop)}) scale({mix(.39,.60,drop)})">{@render quarter(i%2?-1:1)}</g>
    </g>
  {/each}
{/if}
