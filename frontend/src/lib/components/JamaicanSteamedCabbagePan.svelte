<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, counterBase } from './CarbonaraFood.svelte';
  import { board, part, mix, ease, onionDie } from './ZucchiniKitchen.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { cupPour, bubbles } from './OssobucoFood.svelte';
  import { feeder, transfer, ring } from './PotatoSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { ribbon } from './CabbageAndMincedMeatCasseroleFood.svelte';
  import { carrotRibbon } from './JamaicanSteamedCabbageFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { butter } from './BeefStroganoffFood.svelte';
  import { sprig } from './BeefPumpkinStewFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { timer } from './PadThai.svelte';

  let {step,progress:p}: {step:number;progress:number}=$props();
  const veg=sites(105).sort((a,b)=>a.y-b.y);
  const sprigs=[[-45,-7,-13],[24,-9,16],[-16,9,13],[53,6,-24]];
  const pats=[[-26,-10],[34,-8],[-46,7],[13,9]];
  const groups=[-46,0,45];
  const load=$derived(step===7 ? part(p,0,.37) : 1);
  const herbs=$derived(step===7 ? part(p,.36,.52) : 1);
  const water=$derived(step===7 ? part(p,.495,.645) : 1);
  const oil=$derived(step===7 ? part(p,.64,.794) : 1);
  const fat=$derived(step===7 ? part(p,.78,.99) : 1);
  const soft=$derived(step===9 ? .72*ease(p,.12,.98) : step===10 ? .72+.28*ease(p,.15,.96) : Number(step===11));
  const stir=$derived(step===9 ? part(p,.377,.565)+part(p,.725,.876) : 0);
  const beat=$derived(stir%1);
  const sweep=$derived(Math.sin(beat*Math.PI)*Math.sin(beat*2*Math.PI));
  const lid=$derived(step===9 ? 1-ease(p,.02,.15)+ease(p,.295,.375)-ease(p,.57,.642)+ease(p,.657,.724)-ease(p,.879,.96) : step===11 ? ease(p,.16,.253) : step===10 ? 0 : 1);
  const heat=$derived(step===10 ? mix(.80,.28,ease(p,.025,.225)) : step===11 ? .28 : .8);
  const off=$derived(step===11 ? ease(p,.015,.166) : 0);
  const setup=$derived(step===11 ? ease(p,.55,.666) : 0);
  const finish=$derived(step===11 ? ease(p,.944,.995) : 0);
  const panScale=$derived(1-.23*off);
  const panX=$derived(146-75*off+146*off*panScale-103*setup-203*finish);
  const panY=$derived(120-12*Math.sin(Math.PI*off)*(1-off));
  const frame=$derived(`translate(${panX} ${panY}) scale(${panScale}) translate(-146 -120)`);
  const plateX=$derived(318-100*setup-58*finish);
  const plateY=$derived(150-19*finish);
  const plateZoom=$derived(1+finish*.39);
  const remove=$derived(step===11 ? 4*part(p,.248,.548) : 0);
  const serve=$derived(step===11 ? 3*part(p,.66,.944) : 0);
  const sx=(x:number)=>panX+(x-146)*panScale;
  const sy=(y:number)=>panY+(y-120)*panScale;
  function utensil(g:number,t:number) {
    const lift=ease(t,.25,.66);
    const down=ease(t,.04,.22)-ease(t,.81,.975);
    const fromX=sx(146+groups[g]);
    const fromY=sy(122);
    return {x:mix(fromX,plateX+groups[g]*.55,lift), y:mix(fromY,plateY-6,lift)-29*Math.sin(Math.PI*lift)-24*(1-down)};
  }
</script>

{#snippet morsel(i:number)}
  {@const kind=i%20}
  {#if kind<11 || kind===19}{@render ribbon(i,soft)}
  {:else if kind<15}{@render carrotRibbon(i,soft)}
  {:else if kind===15}<g transform="scale(.73)">{@render chunk('tomato',0,soft)}</g>
  {:else if kind===16}<g transform="scale(.85)">{@render onionDie()}</g>
  {:else if kind===17}<g transform="scale(.76)">{@render ring(i%3)}</g>
  {:else if i%40===18}<path d="M-3 -2 L0 -3 3.8 -.8 2.4 2.5 -2 2Z" fill="#ebdbb3" stroke="#ad9568" stroke-width=".8"/>
  {:else}<path d="M-3 1 l1 -3 2 -1 3 2 -2 3Z" fill="#e96133" stroke="#9e452c" stroke-width=".8"/>{/if}
{/snippet}
{#snippet wetSurface()}
  {@const liquid=ease(water,.22,.78)}
  {@const slick=ease(oil,.22,.78)}
  {#if liquid>0}<ellipse cx="146" cy="121" rx={90*Math.sqrt(liquid)} ry={27*Math.sqrt(liquid)} fill="#8eb8b3" fill-opacity={.42-.26*soft} stroke="none"/>{/if}
  {#if slick>0}<g opacity={slick*(.82-.23*soft)}>
    <path d="M69 127 Q61 120 79 116 Q91 113 105 115 Q86 117 79 123 Q85 128 105 129 Q82 133 69 127Z M180 101 Q208 101 219 113 Q221 118 211 119 Q215 113 203 109Z M146 140 q23 0 42 -6 q-10 8 -34 9Z" fill="#d5b853" stroke="#c5ac59" stroke-width=".8"/>
  </g>{/if}
{/snippet}
{#snippet stove()}
  {#if step===11}<g transform="translate({-103*setup-203*finish} 0)">{@render counterBase(off,heat*(1-off))}</g>
  {:else}{@render burner(146,177,heat)}{/if}
  <g transform={frame}><Skillet/>{@render wetSurface()}</g>
{/snippet}

{@render stove()}
{#if step===11 && setup>0}<g transform="translate({plateX} {plateY}) scale({1.21*plateZoom} {1.56*plateZoom})" opacity={ease(setup,0,.7)}>{@render plate()}</g>{/if}
{#if step===11 && p>.235}
  <g transform="translate({49-165*setup} 89) scale(.57 .70)" opacity={ease(p,.235,.28)}>{@render plate()}</g>
{/if}
{#if step===7 && load<1}{@render feeder(load)}{/if}
{#if step===11 && serve>0 && serve<3}
  {@const g=Math.min(2,Math.floor(serve))}
  {@const f=serve-g}
  {@const u=utensil(g,f)}
  <g transform="translate({u.x} {u.y}) rotate({-14+22*ease(f,.63,.82)}) scale(.83)" opacity={ease(f,.005,.12)-ease(f,.86,.99)}>{@render slotted()}</g>
{/if}

{#each veg as v (v.i)}
  {@const r2=v.x*v.x+v.y*v.y}
  {@const ang=.42*sweep}
  {@const xx=v.x*Math.cos(ang)-v.y*Math.sin(ang)}
  {@const yy=v.x*Math.sin(ang)+v.y*Math.cos(ang)}
  {@const x=146+xx*(83-8*soft)}
  {@const y=120+yy*(25-6*soft)-(1-r2)*(12-10*soft)+1.2*soft}
  {@const angle=v.angle+15*sweep}
  {#if step!==11}
    <g transform={transfer(load,v.i,veg.length,x,y,angle,1)}>{@render morsel(v.i)}</g>
  {:else}
    {@const group=v.x<-.27?0:v.x>.27?2:1}
    {@const t=part(serve,group,group+1)}
    {@const gather=ease(t,.13,.25)}
    {@const drop=ease(t,.67,.81)}
    {@const u=utensil(group,t)}
    {@const px=mix(sx(x),u.x+12*(v.x-groups[group]/83),gather)}
    {@const py=mix(sy(y),u.y-2+4*v.y,gather)}
    <g transform="translate({mix(px,plateX+61*v.x*plateZoom,drop)} {mix(py,plateY+(14*v.y-8*(1-r2))*plateZoom,drop)}) rotate({angle+16*(gather-drop)}) scale({mix(panScale,.89*plateZoom,drop)})">{@render morsel(v.i)}</g>
  {/if}
{/each}

{#if herbs>0 || (step===7 && p>=.36)}
  {#if step===7 && herbs<1}<g opacity={ease(p,.356,.368)}>{@render feeder(herbs)}</g>{/if}
  {#each sprigs as s,i (s)}
    {@const x=146+s[0]+sweep*8}
    {@const y=115+s[1]+4*soft}
    {#if step!==11}
      <g transform={transfer(herbs,i,4,x,y,s[2],.97)}>{@render sprig(soft)}</g>
    {:else}
      {@const f=part(remove,i,i+1)}
      {@const pull=ease(f,.22,.78)}
      {@const px=mix(sx(x),35+i*8-165*setup,pull)}
      {@const py=mix(sy(y),89+(i%2)*2,pull)-29*Math.sin(Math.PI*pull)}
      <g transform="translate({px} {py}) rotate({s[2]+pull*12}) scale({.97*panScale})">{@render sprig(1)}</g>
      {#if remove>=i && remove<i+1}
        {@const grasp=ease(f,.018,.22)-ease(f,.79,.99)}
        <g transform="translate({px-7} {py-27*(1-grasp)}) scale(.63)" opacity={Math.min(1,grasp*4)}>{@render tongs(1-grasp)}</g>
      {/if}
    {/if}
  {/each}
{/if}
{#if step===7}
  {#if p>=.495 && water<1}<g opacity={ease(water,0,.08)-ease(water,.91,1)}>{@render cupPour(water,171,58,143,119,'#a8cfd4',.6,.72)}</g>{/if}
  {#if p>=.64 && oil<1}<g opacity={ease(oil,0,.08)-ease(oil,.91,1)}>{@render cupPour(oil,196,63,181,119,'#d7b645',.6,.72)}</g>{/if}
{/if}
{#if (step===7 && p>=.78) || (step>7 && soft<.6)}
  {@const melt=step===7 ? .1*ease(fat,.65,1) : step===8 ? .1+.26*ease(p,.03,.98) : .36+.64*ease(p,.015,.49)}
  {#if step===7 && fat<1}<g opacity={ease(fat,0,.1)}>{@render feeder(fat)}</g>{/if}
  {#if melt<1}{#each pats as s,i (s)}<g transform={transfer(fat,i,4,146+s[0],115+s[1],i*13-14,.82)}><ellipse cy="4" rx={15*melt} ry={5*melt} fill="#ecb94c" stroke="none"/><g transform="scale({1-melt} {1-melt})">{@render butter()}</g></g>{/each}{/if}
{/if}
{#if step===8}
  {@render seasoning(part(p,0,.53),'salt',133,118,52)}
  {#if p>.5}{@render seasoning(part(p,.50,.99),'pepper',161,119,51)}{/if}
{:else if step>=9}
  <g transform={frame} opacity={Math.max(0,1-soft/.7)}>{@render seasoning(1,'salt',133,118,52)}{@render seasoning(1,'pepper',161,119,51)}</g>
{/if}
{#if step===9 && beat>0}
  {@const reach=ease(beat,0,.12)-ease(beat,.82,1)}
  <g opacity={Math.min(1,reach*4)}><WoodenSpoon x={146+46*Math.sin(beat*2*Math.PI)} y={117+13*Math.cos(beat*2*Math.PI)-42*(1-reach)} angle={4+23*Math.sin(beat*2*Math.PI)}/></g>
{/if}
{#if step>=9}
  <g transform={frame}>
    {#if step<11}{@render bubbles(p,146,121,84,21,step===9 ? .55*soft : .26)}{/if}
    <g opacity={step===11 ? .4*(1-setup) : (.19+.25*soft)*(.62+.38*lid)}>{@render steam(141,90,p)}</g>
    {@render cover(lid,soft)}
  </g>
  {#if step===9}<g opacity={ease(p,.08,.19)}>{@render timer('10 min',part(p,.14,.97))}</g>
  {:else if step===10}{@render timer('5 min',part(p,.20,.975))}
  {:else if serve>1}<g opacity={.35*ease(serve,1,3)}>{@render steam(plateX,plateY-18,p)}</g>{/if}
{/if}
