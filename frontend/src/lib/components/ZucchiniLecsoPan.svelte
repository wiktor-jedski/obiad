<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { mix, ease, part, spoon } from './ZucchiniKitchen.svelte';
  import { fried, site, morsel, vessel } from './ZucchiniLecsoFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const tau=Math.PI*2;
</script>

{#snippet spoonful(t:number)}
  {@const load=ease(t,.06,.29)}
  {@const move=ease(t,.33,.62)}
  {@const pour=ease(t,.62,.85)}
  {@const x=mix(100,145,move)}
  {@const y=mix(76,88,move)-11*Math.sin(move*Math.PI)}
  <g opacity={1-ease(t,.87,.99)}>
    {@render stream(x-7,y,143,118,'#e0be56',3.3,ease(t,.61,.66)-ease(t,.81,.86))}
    <g transform="translate({x} {y}) rotate({-44*pour}) scale(.89)">{@render spoon()}
      {#if load>0 && pour<1}<ellipse rx={11*load*(1-pour)} ry={4.5*load*(1-pour)} fill="#d5b556" stroke="none" />{/if}
    </g>
  </g>
  {#if t<.44}<g transform="translate(100 76) scale(.64) translate(-159 -120)">{@render oilBottle(t*.70)}</g>{/if}
{/snippet}

{#if step===9 || step===10}
  {@const measure=part(p,0,.32)*2}
  {@const n=Math.min(1,Math.floor(measure))}
  {@const oil=step===9?(n+ease(measure-n,.64,.86))/2:1}
  {@const fry=step===9?part(p,.61,.98):1}
  {@const stir=step===10?part(p,.47,.97):0}
  {@const softened=ease(stir,.08,.91)}
  {@const sausageLoad=step===9?part(p,.33,.64):1}
  {@const onionLoad=step===10?part(p,0,.28):0}
  {@const pepperLoad=step===10?part(p,.26,.54):0}
  {@render burner(146,169,step===9?.3+.46*oil:.67)}<Skillet />
  {@render pistoOil(oil*(1-.35*fry))}
  {#if step===9 && sausageLoad>0 && sausageLoad<1}{@render feeder(sausageLoad)}{/if}
  {#if step===10 && onionLoad<1}{@render feeder(onionLoad)}{/if}
  {#if step===10 && pepperLoad>0 && pepperLoad<1}{@render feeder(pepperLoad)}{/if}
  {#each fried as s (s.key)}
    {@const load=s.kind==='sausage'?sausageLoad:s.kind==='pepper'?pepperLoad:onionLoad}
    {@const at=site(s,true,2*stir)}
    {#if (s.kind==='sausage' && (step===10 || p>=.33)) || (step===10 && (s.kind==='onion' || pepperLoad>0))}
      <g transform={transfer(load,s.i,s.n,at.x,at.y,s.angle+20*Math.sin(stir*tau),1)}>
        {@render morsel(s,ease(fry,.04,.96),softened)}
      </g>
    {/if}
  {/each}
  {#if step===9 && measure<2}{@render spoonful(measure-n)}{/if}
  {#if step===10 && stir>0 && stir<1}
    {@const dip=ease(stir,0,.10)-ease(stir,.88,1)}
    <g opacity={dip}><WoodenSpoon x={146+53*Math.cos(stir*2*tau)} y={121+13*Math.sin(stir*2*tau)-31*(1-dip)} angle={33+15*Math.sin(stir*2*tau)} /></g>
  {/if}
  {#if step===10 || fry>0}
    {@const heat=step===10?1:ease(fry,0,.19)}
    <g opacity={.65*heat}>{@render steam(130,92,p)}</g>
    {#each [-47,-27,11,45] as dx,i (dx)}<ellipse cx={146+dx} cy={120+6*Math.cos(i)} rx={1+1.6*(.5+.5*Math.sin(p*29+i))} ry="1.1" stroke="#e8cb86" stroke-width="1" fill="none" opacity={heat} />{/each}
    <g opacity={step===10?ease(stir,0,.12):heat}>{@render clock(57,43,step===9?'3–4 min':'10 min',step===9?fry:stir)}</g>
  {/if}
{:else if step===11}
  {@const lift=ease(p,.025,.40)}
  {@const tip=ease(p,.32,.49)-ease(p,.83,.94)}
  {@const gone=ease(p,.84,.99)}
  {@const rimX=mix(44,162,lift)+168*gone}
  {@const rimY=mix(120,81,lift)-29*gone}
  {@const angle=-24*tip}
  {@const a=angle*Math.PI/180}
  {@const size=mix(1,.53,lift)}
  {@const potIn=ease(p,.06,.38)}
  {@render burner(mix(146,160,potIn),mix(169,182,potIn),.6)}
  <g transform="translate({-330*(1-potIn)} 0)">{@render vessel(0,0)}</g>
  {#if gone<1}<g transform="translate({rimX} {rimY}) rotate({angle}) scale({size}) translate(-44 -120)"><Skillet /></g>{/if}
  {#each fried as s,i (s.key)}
    {@const at=.48+.275*i/(fried.length-1)}
    {@const slide=ease(p,at-.14,at)}
    {@const fall=part(p,at,at+.10)}
    {@const src=site(s,true)}
    {@const dest=site(s,false)}
    {@const dx=(src.x-44)*size*(1-slide)}
    {@const dy=(src.y-120)*size*(1-slide)}
    <g transform="translate({mix(rimX+dx*Math.cos(a)-dy*Math.sin(a),dest.x,fall)} {mix(rimY+dx*Math.sin(a)+dy*Math.cos(a),dest.y,fall*fall)}) rotate({s.angle+angle*(1-fall)}) scale({mix(size,.85,fall)})">
      {@render morsel(s,1,1)}
    </g>
  {/each}
{/if}
