<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { bubbles,cupPour,stream } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { tap,drips } from './KoshariFood.svelte';
  import { paper } from './ExtraCrispyChickenWingsFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { jar,lid } from './TarbesSaladFood.svelte';
  import { fish,fishSites,nut,nutSites,oil } from './NasiLemakFood.svelte';
  import { bowl,sieve,mix,ease,part } from './ZucchiniKitchen.svelte';
  import { feedPose,tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const washed=fishSites.concat(fishSites.map(f=>({...f,i:f.i+12,x:-f.y*.89,y:f.x*.95,angle:f.angle+12})));
  const scoops=[-1,0,1];
  const group=(x:number)=>x<-.29?0:x>.29?2:1;
</script>

{#snippet morsel(nuts:boolean,gold:number)}
  {#if nuts}{@render nut(gold)}{:else}<g transform="scale(.86)">{@render fish(gold)}</g>{/if}
{/snippet}
{#snippet rinseDry()}
  {@const flow=ease(p,.025,.10)-ease(p,.31,.40)}
  {@const move=ease(p,.39,.52)}
  {@const pour=part(p,.51,.73)}
  {@const sx=146+move*3}
  {@const sy=107-32*move}
  {@const lipX=sx+55}
  {@const pat=ease(p,.73,.80)-ease(p,.92,.99)}
  {@const dry=ease(p,.80,.91)}
  <g opacity={1-move}>{@render basin()}{@render tap(145,43,54,flow)}{@render drips(sx,143,p,ease(p,.055,.12)-ease(p,.39,.53))}</g>
  <g transform="translate(208 132) scale(1.48 1.22)" opacity={move}>{@render paper(dry*.54)}</g>
  {#if pour<1}<g transform={tipPose(pour,lipX,sy,55,61)}><g transform="scale(-1 1)">{@render sieve()}</g></g>{/if}
  {#each washed as s (s.i)}
    <g transform={feedPose(pour,lipX,sy,55,s.x,s.y,s.i/23,208+s.x*63,130+s.y*14)}>
      <g transform="rotate({s.angle*.31}) scale(.57)">{@render fish(0)}</g>
      <ellipse cx="2" cy="1" rx="2.4" ry="1.2" fill="#d5ebe7" stroke="#9dbfbe" stroke-width=".55" opacity={ease(p,.1,.26)*(1-dry)}/>
    </g>
  {/each}
  {#if pat>0}<g transform="translate({208+32*(1-pat)} {128-52*(1-pat)-5*Math.sin(part(p,.80,.92)*2*Math.PI)**2}) rotate(-6) scale(1.17 .87)" opacity={pat}>{@render paper(dry)}</g>{/if}
{/snippet}
{#snippet pan(x:number,y:number,s:number,level:number,used:boolean)}
  <g transform="translate({x} {y}) scale({s}) translate(-146 -120)"><Skillet/>{@render oil(level,used)}</g>
{/snippet}
{#snippet fry(nuts:boolean)}
  {@const ret=nuts?1:ease(p,.01,.22)}
  {@const x=mix(87,146,ret)}
  {@const y=mix(115,120,ret)}
  {@const s=mix(.70,1,ret)}
  {@const load=part(p,nuts?.30:.23,nuts?.57:.49)}
  {@const fry=part(p,nuts?.54:.49,.95)}
  {@const angle=ease(fry,.08,.91)*4*Math.PI}
  {@const swirl=Math.sin(angle)}
  {@const contact=ease(fry,0,.10)-ease(fry,.88,1)}
  {@const start=nuts?.27:.20}
  {@const sites=nuts?nutSites:fishSites}
  <g transform="translate({mix(215,146,ret)} {mix(178,175,ret)}) scale({s})">{@render burner(0,0,.81*(nuts?ease(p,.04,.27):ret))}</g>
  {@render pan(x,y,s,nuts?ease(p,.073,.223):1,!nuts)}
  {#if nuts && p<.30}<g opacity={1-ease(p,.25,.30)}>{@render cupPour(part(p,0,.29),170,53,150,119,'#d7b651',1,.9)}</g>{/if}
  {#if p>=start}
    <g opacity={ease(p,start,start+.025)}>
      {#if load<1}<g transform={tipPose(load,121,74,40,71)}>{@render bowl()}</g>{/if}
      {#each sites as a (a.i)}
        <g transform={feedPose(load,121,74,40,a.x,a.y,a.i/(sites.length-1),146+a.x*77+7*Math.sin(a.i+angle)*swirl,120+a.y*19+3*Math.cos(a.i+angle)*swirl)}>
          <g transform="rotate({a.angle+swirl*13}) scale(1 {nuts?1:1-.74*Math.sin(angle+a.i)*swirl})">{@render morsel(nuts,ease(fry,.13,.9))}</g>
        </g>
      {/each}
    </g>
  {/if}
  {@render bubbles(p,146,120,77,18,.84*ease(load,.23,.70))}
  {#if contact>0}<g opacity={contact}><WoodenSpoon x={146+53*swirl} y={119+11*Math.cos(angle)-29*(1-contact)} angle={24-23*swirl}/></g>{/if}
{/snippet}
{#snippet drain(nuts:boolean)}
  {@const zoom=ease(p,.01,.18)}
  {@const x=mix(146,87,zoom)}
  {@const y=mix(120,115,zoom)}
  {@const s=mix(1,.70,zoom)}
  {@const towelX=234+178*(1-zoom)}
  {@const t=3*part(p,.18,.94)}
  {@const n=Math.min(2,Math.floor(t))}
  {@const f=t-n}
  {@const lift=ease(f,.23,.63)}
  {@const reset=ease(f,.76,.98)}
  {@const lipX=x+scoops[n]*37*s}
  {@const dest=towelX+scoops[n]*24}
  {@const spoonX=mix(mix(lipX,dest,lift),x+scoops[Math.min(n+1,2)]*37*s,reset)}
  {@const spoonY=mix(mix(y+3,117,lift)-40*Math.sin(Math.PI*lift),y+3,reset)-29*Math.sin(Math.PI*reset)}
  {@const sites=nuts?nutSites:fishSites}
  <g transform="translate({nuts?mix(146,215,zoom):x} {nuts?mix(175,178,zoom):y+55*s}) scale({s})">{@render burner(0,0,nuts?.78*(1-zoom):.78)}</g>
  {@render pan(x,y,s,1,true)}
  <g transform="translate({towelX} 132) scale(.99 1.13)">{@render paper(ease(t,.59,2.77))}</g>
  {#if zoom>.3 && p<.98}<g opacity={zoom*(1-ease(p,.94,.98))} transform="translate({spoonX} {spoonY-24*(1-ease(p,.14,.21))}) rotate({-27*ease(f,.63,.74)*(1-reset)}) scale(.90)">{@render slotted()}</g>{/if}
  {#each sites as a (a.i)}
    {@const b=group(a.x)}
    {@const beat=t-b}
    {@const gather=ease(beat,.035,.23)}
    {@const carry=ease(beat,.23,.63)}
    {@const drop=ease(beat,.63,.76)}
    {@const dx=(a.x-scoops[b]*.5)*22}
    {@const cx=mix(x+a.x*77*s,x+scoops[b]*37*s+dx,gather)}
    {@const cy=mix(y+a.y*19*s,y+a.y*4-1,gather)}
    <g transform="translate({mix(mix(cx,towelX+scoops[b]*24+dx,carry),towelX+a.x*41,drop)} {mix(mix(cy,114+a.y*4,carry)-40*Math.sin(carry*Math.PI),130+a.y*12,drop)}) rotate({a.angle}) scale({mix(s,.89,gather)})">{@render morsel(nuts,1)}</g>
  {/each}
  {@render drips(spoonX,spoonY+5,p,(ease(f,.25,.34)-ease(f,.45,.53))*.82)}
{/snippet}
{#snippet clean()}
  {@const off=ease(p,.015,.19)}
  {@const cool=1-ease(p,.20,.42)}
  {@const ready=ease(p,.40,.52)}
  {@const tip=ease(p,.50,.61)-ease(p,.72,.81)}
  {@const drained=ease(p,.60,.735)}
  {@const seal=ease(p,.75,.83)}
  {@const wipe=part(p,.81,.975)}
  {@const sx=mix(87,181,off)}
  {@const sy=115-8*Math.sin(off*Math.PI)}
  {@const lipX=sx-69-27*ready}
  {@const lipY=sy-11*ready}
  <g transform="translate({87-29*off} 153.5) scale(.70)" opacity={1-ease(p,.24,.40)}>{@render burner(0,0,.78*(1-ease(p,0,.13)))}</g>
  <g transform="translate(82 184) scale(.71)" opacity={ready*(1-ease(p,.83,.94))}>{@render jar(drained*1.45,0,.25,0,0)}
    {#if seal>0}<g transform="translate(0 {-78-34*(1-seal)})" opacity={seal}>{@render lid()}</g>{/if}
  </g>
  <g transform="translate({lipX+27*ease(p,.74,.84)} {lipY+11*ease(p,.74,.84)}) rotate({-22*tip}) scale(.70) translate(-47 -120)">
    <Skillet/>
    {#if drained<1}<g transform="translate({-88*drained} 0) translate(146 120) scale({1-drained} {1-.78*drained}) translate(-146 -120)">{@render oil(1,true)}</g>{/if}
    <clipPath id="{id}-film"><rect x={51+191*wipe} y="84" width="194" height="72"/></clipPath>
    <g opacity={drained*.65} clip-path="url(#{id}-film)"><path d="M63 118 Q89 102 121 103 M106 137q40 8 68 -1 M161 106 q25 1 43 9" stroke="#b09856" stroke-width="3.6" fill="none"/></g>
    {#if wipe>0 && wipe<1}<g transform="translate({69+151*wipe} {119+6*Math.sin(wipe*Math.PI*4)}) scale(.42 .68) rotate(-17)">{@render paper(wipe)}</g>{/if}
  </g>
  {@render stream(lipX,lipY,82,129,'#b8984b',4.4,ease(p,.595,.625)-ease(p,.709,.74))}
  <g opacity={cool*.48}>{@render steam(sx,sy-7,p)}</g>
{/snippet}
{#if step===12}{@render rinseDry()}{:else if step===13 || step===15}{@render fry(step===13)}{:else if step===14 || step===16}{@render drain(step===14)}{:else if step===17}{@render clean()}{/if}
