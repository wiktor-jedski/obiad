<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { steam, plate } from './PierogiFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { bay, lid, bubbles, stream } from './OssobucoFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import { chunks, leavesAt, morsel, vessel, surface, vegetables, leaves, stirrer, litreKettle, tomato, water } from './CreamyTomatoSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const saucerSites=[[29,56,-17],[61,54,10],[40,66,-8],[74,65,21]];
</script>

{#snippet fry()}
  {@const oil=ease(p,.025,.129)}
  {@const lift=ease(p,.13,.23)}
  {@const tip=ease(p,.18,.29)}
  {@const out=ease(p,.48,.56)}
  {@const stir=part(p,.54,.97)}
  {@const soft=ease(p,.56,.94)}
  {@const move=4*Math.PI*part(stir,.10,.86)}
  {@const lipX=mix(87,137,lift)-29*out}
  {@const lipY=mix(46,66,lift)-29*out}
  {@const angle=33*tip}
  {@render vessel(.36)}
  {#if oil>0}<g opacity={oil}>{@render surface(id+'-oil','#ceab50',.39*oil)}</g>{/if}
  {#if p<.18}<g transform="translate(0 -3)">{@render oilBottle(p/.59)}</g>{/if}
  {#if out<1}<g transform="translate({lipX} {lipY}) rotate({angle}) scale(.57 .52) translate(-65 0)" opacity={1-out}>{@render bowl()}</g>{/if}
  {#each chunks as s (s.i)}
    {@const at=.247+.148*((s.i*17)%39)/39}
    {@const slide=ease(p,at-.075,at)}
    {@const fall=part(p,at,at+.08)}
    {@const u=.57*(s.x*50-65)*(1-slide)}
    {@const v=.52*7*s.y*(1-slide)}
    {@const a=angle*Math.PI/180}
    {@const tx=160+69*s.x+5*Math.sin(move)*Math.cos(s.i)}
    {@const ty=112.4+14*s.y+2*Math.cos(s.i)*Math.sin(move)}
    <g transform="translate({mix(lipX+u*Math.cos(a)-v*Math.sin(a),tx,fall)} {mix(lipY+u*Math.sin(a)+v*Math.cos(a),ty,fall*fall)}) rotate({s.angle+angle*(1-fall)+12*Math.sin(move)}) scale({mix(.62,.88,fall)})">{@render morsel(s.kind,s.i,soft,0)}</g>
  {/each}
  {#each leavesAt as b,i (b)}
    {@const at=.385+.019*i}
    {@const slide=ease(p,at-.09,at)}
    {@const drop=part(p,at,at+.08)}
    {@const u=(-55+13*i)*(1-slide)}
    {@const v=(-6+2*i)*(1-slide)}
    {@const a=angle*Math.PI/180}
    <g transform="translate({mix(lipX+u*Math.cos(a)-v*Math.sin(a),160+b[0],drop)} {mix(lipY+u*Math.sin(a)+v*Math.cos(a),112.15+b[1],drop*drop)}) rotate({b[2]+angle*(1-drop)}) scale({mix(.62,.94,drop)})">{@render bay()}</g>
  {/each}
  <g transform="translate(154 92)">{@render steam(p,.48*soft)}</g>
  {@render stirrer(stir)}
  {#if soft>0}<g opacity={ease(soft,0,.18)}>{@render timer('10–15 min',soft)}</g>{/if}
{/snippet}

{#snippet boil()}
  {@const heat=ease(p,.10,.88)}
  <g transform="translate(73 118) scale(.60) translate(-160 -110)">
    {@render vessel(.36)}{@render surface(id+'-fry','#ceab50',.39)}{@render vegetables(1,0,0,0,0)}{@render leaves(.39)}
    <g transform="translate(160 93)">{@render steam(p,.59)}</g>
  </g>
  <g transform="translate(225 114) scale(1.11)">
    <path d="M-50 41q44 -7 99 0v12q-51 9 -100 0Z" fill="#465153"/>
    <path d="M48 51q16 12 35 3" fill="none" stroke="#738080" stroke-width="3"/>
    <circle cx="33" cy="50" r="2.6" fill={heat>.04?'#e98d43':'#777c78'} stroke-width=".8"/>
    {@render litreKettle(1,heat,p,id+'-kettle')}
  </g>
{/snippet}

{#snippet dilute()}
  {@const tip=ease(p,.03,.20)-ease(p,.61,.77)}
  {@const used=ease(p,.20,.63)}
  {@const flow=ease(p,.18,.24)-ease(p,.59,.65)}
  {@const leave=ease(p,.64,.80)}
  {@const x=204-12*tip+15*leave}
  {@const y=65+5*tip-3*leave}
  {@const heat=ease(p,.65,.95)}
  {@const level=.60+.40*used}
  {@render vessel(.43+.12*heat)}
  {@render surface(id+'-soup',`rgb(${185+11*used} ${61+10*used} ${38+6*used})`,level)}
  {@render vegetables(1,level,0,0)}{@render leaves(level)}
  {@render stream(x,y,180,112,water,5.6,flow)}
  {#if leave<1}<g transform="translate({x} {y}) rotate({-43*tip}) scale(.68) translate(66 42)" opacity={1-leave}>{@render litreKettle(1-used,1,p,id+'-pour',tip)}</g>{/if}
  {@render bubbles(p,160,110,66,14,.62*heat)}
  <g transform="translate(153 89)">{@render steam(p,.27+.38*heat)}</g>
{/snippet}

{#snippet simmer()}
  {@const close=ease(p,.035,.23)}
  {@const test=ease(p,.71,.83)}
  {@const covered=close-test}
  {@const elapsed=part(p,.23,.70)}
  {@const insert=ease(p,.81,.91)}
  {@const lift=ease(p,.916,.97)}
  {@const potato=chunks[0]}
  {@const x=160+69*potato.x}
  {@const y=110+14*potato.y}
  {@render vessel(.39)}{@render surface(id+'-soup','#c4472c',1)}
  {@render vegetables(1,1,0,0,1,0)}
  <g transform="translate({x} {y-16*lift}) rotate({potato.angle}) scale(.70)">{@render morsel('potato',0,1,1)}</g>
  {@render leaves(1)}{@render bubbles(p,160,110,67,13,.44)}
  <g transform="translate(157 {87-20*covered})">{@render steam(p,.65)}</g>
  {#if test<1}<g transform="translate({160+38*(1-covered)} {109-52*(1-covered)}) rotate({-15*(1-covered)}) scale(.846)" opacity={1-test}>{@render lid()}</g>{/if}
  {#if close>.8}<g opacity={ease(close,.8,1)}>{@render timer('15 min',elapsed)}</g>{/if}
  {#if p>.80}<g transform="translate({x+8*(1-insert)} {y+1-39*(1-insert)-16*lift}) scale(.77)" opacity={ease(p,.80,.83)}>{@render fork()}</g>{/if}
{/snippet}

{#snippet removeLeaves()}
  {@const work=4*part(p,.015,.965)}
  {@const k=Math.min(3,Math.floor(work))}
  {@const f=work-k}
  {@const from=leavesAt[k]}
  {@const to=saucerSites[k]}
  {@const next=leavesAt[Math.min(3,k+1)]}
  {@const reach=ease(f,0,.16)}
  {@const carry=ease(f,.23,.67)}
  {@const reset=ease(f,.76,1)}
  {@const tx=mix(mix(160+from[0],to[0],carry),160+next[0],reset)}
  {@const ty=mix(mix(110+from[1],to[1],carry)-23*Math.sin(Math.PI*carry),91+next[1],reset)-19*(1-reach)}
  {@render vessel(0)}{@render surface(id+'-soup','#c4472c',1)}{@render vegetables(1,1)}
  <g transform="translate(51 60) scale(.66 .86)">{@render plate()}</g>
  {#each leavesAt as b,i (b)}
    {@const c=ease(work-i,.23,.67)}
    <g transform="translate({mix(160+b[0],saucerSites[i][0],c)} {mix(110+b[1],saucerSites[i][1],c)-23*Math.sin(Math.PI*c)}) rotate({mix(b[2],saucerSites[i][2],c)}) scale(.94)">{@render bay()}</g>
  {/each}
  <g transform="translate({tx} {ty}) scale(.66)" opacity={1-ease(p,.921,.965)}>{@render tongs(1-ease(f,.12,.23)+ease(f,.67,.75))}</g>
{/snippet}

{#if step===3}{@render fry()}{:else if step===4}{@render boil()}{:else if step===7}{@render dilute()}{:else if step===8}{@render simmer()}{:else if step===9}{@render removeLeaves()}{/if}
