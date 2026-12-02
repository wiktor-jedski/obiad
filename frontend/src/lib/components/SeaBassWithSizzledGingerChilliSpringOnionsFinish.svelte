<svelte:options namespace="svg" />
<script lang="ts">
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bubbles, stream } from './OssobucoFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { heatOil } from './SeaBassWithSizzledGingerChilliSpringOnionsFry.svelte';
  import { fish, pan, hob, shimmer, platter, aromatic, soyTrace, onPlate, plateSize } from './SeaBassWithSizzledGingerChilliSpringOnionsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const clusters=[[-47,-10],[0,-13],[45,-9],[-46,9],[0,11],[46,9]];
  const bits=[[-12,-2,0],[6,-4,2],[-7,4,1],[9,4,0],[0,0,2],[15,0,1],[-13,3,2],[4,2,3],[-4,-3,3]];
  const items=clusters.flatMap(([cx,cy],g)=>bits.map(([x,y,kind],j)=>({g,j,kind,x,y,px:cx+x,py:cy+y,a:(g*17+j*31)%82-41})));
  const red=items.filter(s=>s.kind!==3);
  type Bit=typeof items[number];
  function feedSpot(s:Bit,onion:boolean){return [onion?(s.g-2.5)*7+s.x*.65:(s.kind-1)*32+s.x*.76+(s.g%3-1)*2,(s.g-2.5)*2+s.y*.72]}
  // Plate pivot is its right lip. The food slides along the dish before it falls.
  function fromPlate(x:number,y:number,angle:number,leave:number,s:Bit,onion:boolean,slide:number){
    const [dx,dy]=feedSpot(s,onion), a=angle*Math.PI/180;
    const u=(dx-63)*(1-slide),v=dy*(1-slide);
    return [x+u*Math.cos(a)-v*Math.sin(a)-25*leave,y+u*Math.sin(a)+v*Math.cos(a)-35*leave];
  }
  function landing(g:number,q:number){return [onPlate[g][0]+plateSize*mix(-33,32,q),onPlate[g][1]+plateSize*.69*(-5+5*q+2.6*Math.sin(q*3.1*Math.PI))]}
</script>

{#snippet feeder(x:number,y:number,angle:number,leave:number)}
  {#if leave<1}<g transform="translate({x-25*leave} {y-35*leave}) rotate({angle}) translate(-63 0) scale(.80 .86)" opacity={1-leave}>{@render plate()}</g>{/if}
{/snippet}
{#snippet sizzle()}
  {@const tilt=ease(p,.04,.18)-ease(p,.41,.50)}
  {@const leave=ease(p,.42,.53)}
  {@const stir=ease(p,.47,.89)*4*Math.PI}
  {@const toast=ease(p,.44,.92)}
  {@render hob(true)}{@render pan(1)}{@render shimmer(p,1)}
  {@render feeder(183,61,29*tilt,leave)}
  {#each red as s (s)}
    {@const start=.11+.06*s.kind+.01*s.g+.007*(s.j%3)}
    {@const slide=ease(p,start,start+.072)}
    {@const drop=part(p,start+.072,start+.17)}
    {@const a=fromPlate(183,61,tilt*29,leave,s,false,slide)}
    {@const vx=s.px*Math.cos(stir)-s.py*3.4*Math.sin(stir)}
    {@const vy=s.py*Math.cos(stir)+s.px*Math.sin(stir)/3.4}
    <g transform="translate({mix(a[0],146+vx,drop)} {mix(a[1],120+vy,drop*drop)}) rotate({s.a+29*tilt*(1-drop)+14*Math.sin(stir)}) scale(.69)">{@render aromatic(s.kind,s.j,toast)}</g>
  {/each}
  {@render bubbles(p,146,120,75,22,ease(p,.24,.50)*.78)}
  {#if p>.42 && p<.96}
    {@const work=ease(p,.42,.47)-ease(p,.89,.96)}
    <g opacity={work}><WoodenSpoon x={146+53*Math.cos(stir)} y={122+14*Math.sin(stir)-29*(1-work)} angle={27-16*Math.sin(stir)}/></g>
  {/if}
  {#if p>.46}<g opacity={ease(p,.46,.54)}>{@render clock(59,50,'2 min',toast)}</g>{/if}
{/snippet}

{#snippet offHeat()}
  {@const view=ease(p,.015,.19)}
  {@const off=ease(p,.19,.40)}
  {@const ps=mix(1,.70,view)}
  {@const burnerX=mix(146,72,view)}
  {@const baseY=mix(120,124,view)}
  {@const toss=2*part(p,.61,.92)}
  {@const lift=Math.sin(Math.PI*(toss%1))**2}
  {@const tilt=ease(p,.397,.47)-ease(p,.57,.64)}
  {@const leave=ease(p,.59,.67)}
  {@const angle=11*Math.sin(2*Math.PI*toss)}
  {@const cx=burnerX+126*off+7*lift}
  {@const cy=baseY-18*Math.sin(Math.PI*off)-8*lift}
  <g transform="translate({burnerX} {baseY}) scale({ps}) translate(-146 -120)">{@render hob(p<.19)}</g>
  <g transform="translate({cx} {cy}) rotate({angle}) scale({ps}) translate(-146 -120)">{@render pan(1)}</g>
  {#if p>.31}<g opacity={ease(p,.31,.397)}>{@render feeder(238,71,29*tilt,leave)}</g>{/if}
  {#each items as s (s)}
    {@const onion=s.kind===3}
    {@const start=.433+.014*s.g+.006*(s.j-7)}
    {@const slide=onion?ease(p,start,start+.052):1}
    {@const fall=onion?part(p,start+.052,start+.11):1}
    {@const source=onion?fromPlate(238,71,29*tilt,leave,s,true,slide):[0,0]}
    {@const dx=s.px*ps+(s.g%2?7:-6)*lift}
    {@const dy=s.py*ps-(26+.75*s.j)*lift}
    {@const r=angle*Math.PI/180}
    {#if !onion || p>.31}<g transform="translate({mix(source[0],cx+dx*Math.cos(r)-dy*Math.sin(r),fall)} {mix(source[1],cy+dx*Math.sin(r)+dy*Math.cos(r),fall*fall)}) rotate({s.a+angle+25*lift+29*tilt*(1-fall)}) scale({.69*mix(.95,ps,fall)})" opacity={onion?ease(p,.31,.397):1}>{@render aromatic(s.kind,s.j,1)}</g>{/if}
  {/each}
{/snippet}

{#snippet cookedPlatter(x:number,y:number,scale:number,soy:number)}
  <g transform="translate({x} {y}) scale({scale})">
    {@render platter()}
    {#each onPlate as pt,i (pt)}
      <g transform="translate({pt[0]} {pt[1]}) scale({plateSize} {plateSize*.69})">{@render fish(true,1,1,3,1,1)}{@render soyTrace(part(soy-i))}</g>
    {/each}
  </g>
{/snippet}
{#snippet soy()}
  {@const time=6*part(p,.07,.91)}
  {@const g=Math.min(5,Math.floor(time))}
  {@const f=time-g}
  {@const line=part(f,.10,.75)}
  {@const travel=ease(f,.79,1)}
  {@const a=landing(g,line)}
  {@const b=landing(Math.min(5,g+1),0)}
  {@const x=160+mix(a[0],b[0],travel)}
  {@const y=119+mix(a[1],b[1],travel)}
  {@const tilt=ease(f,.02,.14)-ease(f,.72,.81)}
  {@const exit=ease(p,.90,.98)}
  {@const startY=y-38-11*Math.sin(Math.PI*travel)-24*exit}
  {@render cookedPlatter(160,119,1,g+line)}
  {@render stream(x,startY,x,y,'#754227',2.4,ease(f,.08,.14)-ease(f,.73,.77))}
  {#if exit<1}<g transform="translate({x+18*exit} {startY}) rotate({-43*tilt}) scale(.77) translate(12 -3)" opacity={1-exit}>
    {@render spoon()}<ellipse rx={10.7*(1-(g+line)/6)} ry={4.6*(1-(g+line)/6)} transform="rotate(-20)" fill="#663c22" stroke="none"/>
  </g>{/if}
{/snippet}

{#snippet dress()}
  {@const enter=ease(p,.005,.12)}
  {@const exit=ease(p,.91,.995)}
  {@const panX=mix(-104,67,enter)-170*exit}
  {@const panY=52}
  {@const ps=.47}
  {@const ds=mix(1,.89,enter)+.15*exit}
  {@const plateX=mix(160,179,enter)-19*exit}
  {@const plateY=mix(119,139,enter)-19*exit}
  {@const time=6*part(p,.12,.91)}
  {@const g=Math.min(5,Math.floor(time))}
  {@const f=time-g}
  {@const fill=ease(f,.10,.24)}
  {@const carry=ease(f,.26,.61)}
  {@const fly=ease(f,.81,1)}
  {@const pour=ease(f,.62,.75)}
  {@const next=Math.min(5,g+1)}
  {@const targetX=plateX+ds*onPlate[g][0]}
  {@const targetY=plateY+ds*onPlate[g][1]}
  {@const spoonX=mix(mix(panX+ps*clusters[g][0],targetX,carry),panX+ps*clusters[next][0],fly)}
  {@const spoonY=mix(mix(panY+ps*clusters[g][1]-22*(1-ease(f,0,.10)),targetY-29,carry)-17*Math.sin(Math.PI*carry),panY+ps*clusters[next][1]-22,fly)-16*Math.sin(Math.PI*fly)}
  {@const oilLeft=1-(g+fill)/6}
  {@render cookedPlatter(plateX,plateY,ds,6)}
  <g transform="translate({panX} {panY}) scale({ps}) translate(-146 -120)">{@render pan(.07+.93*oilLeft)}</g>
  {#if p>=.095 && p<.93}<g transform="translate({spoonX} {spoonY}) rotate({-38*pour*(1-fly)}) scale(.77)" opacity={ease(p,.095,.12)-ease(p,.91,.93)}>
    {@render spoon()}<ellipse rx={10*fill*(1-pour)} ry={4.4*fill*(1-pour)} transform="rotate(-20)" fill="#e2b34f" stroke="none"/>
  </g>{/if}
  {#each onPlate as pt,i (pt)}
    {@const oil=ease(time-i,.67,.81)}
    {#if oil>0}<g transform="translate({plateX+ds*pt[0]} {plateY+ds*pt[1]}) scale({ds*oil})"><path d="M-23 0Q-16 -5 -4 -2Q4 -6 15 -2Q23 -2 23 0Q19 2 12 2Q5 3 -5 1Q-15 4 -23 2Z" fill="#edb651" fill-opacity=".65" stroke="none"/><path d="M-16 0q5 -2 9 -1m18 1 5 -1" stroke="#ffe0a2" fill="none" stroke-width="1.25"/></g>{/if}
  {/each}
  {@render stream(spoonX-7,spoonY+3,targetX,targetY,'#d7a140',2.5,ease(f,.62,.68)-ease(f,.75,.80))}
  {#each items as s (s)}
    {@const plated=s.g<g}
    {@const active=s.g===g}
    {@const scooped=active?fill:0}
    {@const fall=plated?1:active?part(f,.635+.009*s.j,.735+.009*s.j):0}
    {@const x0=mix(panX+ps*s.px,spoonX+s.x*.43,scooped)}
    {@const y0=mix(panY+ps*s.py,spoonY+s.y*.54-2,scooped)}
    {@const x=mix(x0,plateX+ds*(onPlate[s.g][0]+s.x*1.52),fall)}
    {@const y=mix(y0,plateY+ds*(onPlate[s.g][1]+s.y*1.15),fall*fall)}
    <g transform="translate({x} {y}) rotate({s.a-22*scooped*(1-fall)}) scale({mix(.69*ps+.08*scooped,.67*ds,fall)})">{@render aromatic(s.kind,s.j,1)}</g>
  {/each}
  {#if time>1}<g opacity={.55*ease(time,1,4)}>{@render steam(plateX-23,plateY-17,p)}</g>{/if}
{/snippet}

{#if step===12}{@render heatOil(p,2)}
{:else if step===13}{@render sizzle()}
{:else if step===14}{@render offHeat()}
{:else if step===15}{@render soy()}
{:else if step===16}{@render dress()}{/if}
