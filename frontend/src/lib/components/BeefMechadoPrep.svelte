<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import PorkStewPrep from './PaprikaCreamPorkStewPrep.svelte';
  import BeefPrep from './BeefStewPrep.svelte';
  import Peel from './PierogiFilling.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { plate, potato } from './PierogiFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { rind, potatoRound, braise, seasonings, ripple, vapour } from './BeefMechadoFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[142,160,176,191,206,222,238,254];
  const slices=edges.slice(1);
  const count=slices.length-1;
  const sectors=Array.from({length:9},(_,i)=>i*40);
  function sector(start:number,end:number) {
    // Slightly less than a full turn; a full circle has coincident SVG arc endpoints.
    const a=2*Math.PI*start-Math.PI/2, b=2*Math.PI*Math.min(start+.999999,end)-Math.PI/2;
    return `M0 0 L${42*Math.cos(a)} ${42*Math.sin(a)} A42 42 0 ${end-start>.5?1:0} 1 ${42*Math.cos(b)} ${42*Math.sin(b)} Z`;
  }
</script>

{#if step===1}
  {@const time=3*part(p,.035,.92)}
  {@const n=Math.min(2,Math.floor(time))}
  {@const phase=time-n}
  <g transform="translate(47 108) scale(.43 .57)">{@render plate()}</g>
  <g transform="translate(145 140) scale(.97 .88)">{@render bowl()}</g>
  {#each [0,1,2] as i (i)}
    {@const load=ease(time,i-.19,i)}
    {#if i>0 && time<i}<g transform="translate({mix(i===1?33:57,91,load)} {mix(104,55,load)-12*Math.sin(load*Math.PI)}) rotate({-14+i*18*(1-load)}) scale(.52)">{@render garlic()}</g>{/if}
    {@const crush=ease(time-i,.57,.76)}
    {#if crush>0}<g transform="translate({140+(i-1)*11} {137+i%2*4}) scale({.78*crush})">{@render garlicMash()}</g>{/if}
  {/each}
  <clipPath id="{id}-press"><rect x="76" y="0" width="224" height="125"/></clipPath>
  <g opacity={1-ease(p,.92,.99)} transform="translate({26*ease(p,.92,.99)} {-13*ease(p,.92,.99)})"><g clip-path="url(#{id}-press)"><PorkStewPrep step={8} progress={.5*Math.min(.999,phase)}/></g></g>
{:else if step===2}
  <PorkStewPrep step={12} progress={.34+.66*p}/>
{:else if step===3}
  <BeefPrep step={2} progress={p}/>
{:else if step===10}
  {@const cut=part(p,.13,.71)}
  {@const angle=2*Math.PI*cut-Math.PI/2}
  {@const free=ease(p,.72,.92)}
  {@const withdraw=ease(p,.71,.86)}
  {@render board()}
  <g transform="translate(137 110)">
    <circle r="31.2" fill="#fff0ad" stroke="#b69b4c" stroke-width="1.3"/>
    {#each sectors as a (a)}
      <g transform="rotate({a})"><path d="M1 -5Q0 -13 1 -25Q1 -29 4 -28Q12 -27 17 -22Q19 -20 16 -18L5 -5Q2 -2 1 -5Z" fill="#f2cf65" stroke="#dcc069" stroke-width=".8"/><path d="m4 -22 .8 6m5 -6 -2 7" fill="none" stroke="#ffe89a" stroke-width="1.5"/></g>
    {/each}
    <clipPath id="{id}-attached"><path d={sector(cut,1)}/></clipPath>
    <clipPath id="{id}-released"><path d={sector(0,cut)}/></clipPath>
    {#if cut<1}<g clip-path="url(#{id}-attached)">{@render rind()}</g>{/if}
    {#if cut>0}<g transform="translate({2*cut+80*free} {2*cut+3*free})"><g clip-path="url(#{id}-released)">{@render rind()}</g></g>{/if}
  </g>
  {#if withdraw<1}<g opacity={1-withdraw}><ChefKnife transform="translate({137+30.9*Math.cos(angle)+24*withdraw} {110+30.9*Math.sin(angle)-14*(1-ease(p,.015,.13))-14*withdraw}) rotate({-90+360*cut}) scale(.41) translate(48 22)"/></g>{/if}
{:else if step===13}
  <g transform="translate(236 39) scale(.44) translate(-160 -94)">
    {@render burner(160,181,.35)}{@render braise(1,.51,1,1)}{@render seasonings(1)}{@render ripple(p,.51,.55)}{@render vapour(p,.85)}
  </g>
  <g transform="translate(-5 12) scale(.94)"><Peel step={1} progress={p}/></g>
{:else if step===14}
  {@const t=count*part(p,.04,.94)}
  {@const k=Math.min(count-1,Math.floor(t))}
  {@const f=t-k}
  {@const done=k+Number(f>=.56)}
  {@render board()}
  <defs><g id="{id}-tuber" transform="translate(198 113) scale(1.55 1.28)">{@render potato()}</g></defs>
  {#if done<count}
    <clipPath id="{id}-rest"><rect x={edges[done]} y="79" width="115" height="67"/></clipPath>
    <use href="#{id}-tuber" clip-path="url(#{id}-rest)"/>
  {/if}
  {#each slices as right,i (right)}
    {#if i<done || done===count}
      {@const release=ease(t,Math.min(i,count-1)+.56,Math.min(i,count-1)+.96)}
      {@const center=(edges[i]+right)/2}
      {@const x=mix(center,52+i*33,release)}
      {@const y=mix(113,143+i%2*4,release)}
      {@const size=.48+.42*Math.sin(Math.PI*(i+.5)/slices.length)}
      {#if release<1}
        <clipPath id="{id}-slice{i}"><rect x={edges[i]} y="79" width={right-edges[i]} height="67"/></clipPath>
        <g transform="translate({x-center} {y-113})" opacity={1-release}><use href="#{id}-tuber" clip-path="url(#{id}-slice{i})"/></g>
      {/if}
      <g transform="translate({x} {y}) rotate({mix(-88,-19+i%3*3,release)}) scale({size})" opacity={release}>{@render potatoRound(0)}</g>
    {/if}
  {/each}
  <g opacity={1-ease(p,.94,.995)}><ChefKnife transform="translate({mix(edges[k+1],edges[Math.min(k+2,count)],ease(f,.83,1))} {77+66*(part(f,.08,.56)-ease(f,.62,.83))}) rotate(-94) scale(.53) translate(48 22)"/></g>
{/if}
