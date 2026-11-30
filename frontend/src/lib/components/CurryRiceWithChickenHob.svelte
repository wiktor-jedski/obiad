<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import OilScene from './RiceWithMincedMeatAndBroccoli.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { ease, part, mix, bowl } from './ZucchiniKitchen.svelte';
  import { poultry, vegetables, peas, powder, morsel, fond, snowflake } from './CurryRiceWithChickenFood.svelte';
  let {step, progress:p}: {step:number;progress:number} = $props();
  const seasoning=['#fff2cd','#cb933a','#52453c'];
  const onions=poultry.filter(s=>s.kind==='onion');
  const chicken=poultry.filter(s=>s.kind==='chicken');
</script>

{#snippet toss()}
  {@const load=part(p,0,.26)}
  {@const tumble=part(p,.61,.97)*2}
  {@const f=tumble%1}
  {@const lift=Math.sin(f*Math.PI)}
  {@const turn=lift*(tumble<1?1:-1)}
  {@const coat=ease(p,.58,.93)}
  {#if load<1}{@render feeder(load)}{/if}
  <g transform="translate(161 {127-9*lift}) rotate({-8*turn})">
    <g transform="scale(1.31 1.15)">{@render bowl()}</g>
    {#each chicken as s (s.key)}
      <g transform="translate({74*s.x+12*turn*Math.cos(s.i)} {-3+14*s.y-lift*(23+10*Math.cos(s.i))}) rotate({s.angle+54*turn}) scale(.98)">{@render morsel(s.kind,s.i,0,coat)}</g>
    {/each}
  </g>
  {#each onions as s (s.key)}
    {@const dx=75*s.x+12*turn*Math.cos(s.i)}
    {@const dy=-3+13*s.y-lift*(19+8*Math.cos(s.i))}
    {@const a=-8*turn*Math.PI/180}
    <g transform={transfer(load,s.i,onions.length,161+dx*Math.cos(a)-dy*Math.sin(a),127-9*lift+dx*Math.sin(a)+dy*Math.cos(a),s.angle+51*turn,.83)}>{@render morsel(s.kind,s.i,0,coat)}</g>
  {/each}
  {#each seasoning as color,i (color)}
    {@const t=(p-(.19+i*.116))/.20}
    {#if t>=0 && coat<1}<g opacity={1-coat}>{@render powder(t,122+38*i,124,color,i===2)}</g>{/if}
  {/each}
{/snippet}

{#snippet frozenBag(t:number)}
  {@const gone=ease(t,.79,1)}
  {#if gone<1}
    <g transform="translate({127-75*gone} {65-29*gone}) rotate({66*ease(t,.035,.28)})" opacity={1-gone}>
      <path d="M0 0 L-4 12 Q-2 24 -5 43 L-9 49 Q-35 47 -57 41 L-54 31 Q-56 12 -51 -9 L-41 -8 L-36 -10 L-30 -7Z" fill="#638e9b" stroke="#465e64" stroke-width="1.7" />
      <path d="M-50 -7 l46 8 -6 3 -39 -6Z" fill="#cfe0d8" stroke="#657d80" stroke-width="1.1" />
      <path d="M-54 31 q23 -7 48 3 l-2 10 q-27 -3 -48 -7Z" fill="#91af76" stroke="none" />
      <g transform="translate(-18 13)">{@render snowflake()}</g>
      {#each [[-37,17],[-31,24],[-41,27]] as xy (xy)}<g transform="translate({xy[0]} {xy[1]}) scale(1.3)">{@render morsel('pea',0,0,0,.25)}</g>{/each}
      <path d="m-52 37 41 8 M-47 4 l-3 15 m40 4 -1 8" fill="none" stroke="#aec7c9" stroke-width="1.25" />
    </g>
  {/if}
{/snippet}

{#snippet frying()}
  {@const meat=step===7}
  {@const frozen=step===16}
  {@const load=part(p,.015,.35)}
  {@const clock=part(p,.31,.94)}
  {@const turn=meat ? .55*Math.sin(part(clock,0,.33)*Math.PI*2)+.62*Math.sin(part(clock,.6,.98)*Math.PI*2) : .59*Math.sin(clock*Math.PI*4)}
  {@const cooked=ease(p,.29,.93)}
  {@const stir=meat ? (clock<.48?part(clock,0,.39):part(clock,.55,.98)) : clock}
  {@const active=ease(stir,.015,.12)-ease(stir,.89,.995)}
  {@const phase=stir*Math.PI*(meat?2:4)}
  {@render burner(146,169,.72)}<Skillet />
  {@render oil(.9,1,p)}
  {#if !meat}{@render fond()}{/if}
  {#if frozen}{@render frozenBag(load)}{:else if load<1}{@render feeder(load)}{/if}
  {#each (meat?poultry:vegetables) as s,j (s.key)}
    {@const w=turn*(1-.18*(s.i%3))}
    {@const x=146+80*(s.x*Math.cos(w)-s.y*Math.sin(w))}
    {@const y=120+23*(s.x*Math.sin(w)+s.y*Math.cos(w))}
    {@const size=meat?.95:.90}
    <g transform={transfer(frozen?1:load,(17*j)%(meat?poultry.length:vegetables.length),meat?poultry.length:vegetables.length,x,y,s.angle+20*turn,size)}>
      {@render morsel(s.kind,s.i,frozen?1:cooked)}
    </g>
  {/each}
  {#if frozen}
    {#each peas as s (s.key)}
      {@const start=.22+(s.i/peas.length)*.40}
      {@const fall=part(load,start,start+.24)}
      {@const x=146+79*(s.x*Math.cos(turn)-s.y*Math.sin(turn))}
      {@const y=120+23*(s.x*Math.sin(turn)+s.y*Math.cos(turn))}
      {#if load>=start}<g transform="translate({mix(126,x,fall)} {mix(65,y,fall*fall)-6*Math.sin(fall*Math.PI)}) scale(.98)">{@render morsel('pea',s.i,cooked,0,1-cooked)}</g>{/if}
    {/each}
  {/if}
  {@render bubbles(p,146,119,82,21,(frozen?.32:.5)*ease(p,.12,.4))}
  <g opacity={.55*cooked}>{@render steam(141,92,p)}</g>
  {#if active>0}<g opacity={active}><WoodenSpoon x={146+53*Math.cos(phase)} y={118+13*Math.sin(phase)-21*(1-active)} angle={22+14*Math.cos(phase)} /></g>{/if}
  {#if load>.78}<g transform="translate(211 0)" opacity={ease(load,.78,1)}>{@render timer(meat?'8–10 min':frozen?'5 min':'2 min',clock)}</g>{/if}
{/snippet}

{#if step===5}{@render toss()}
{:else if step===6 || step===14}
  <OilScene step={11} progress={p} />
  {#if step===14}{@render fond()}{/if}
{:else if step===7 || step===15 || step===16}{@render frying()}
{/if}
