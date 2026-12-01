<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './PierogiFood.svelte';
  import { meat } from './PrawnFennelBisqueFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { head, jacket } from './TomYumSoupWithPrawnsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const batch=[[107,122,8],[182,110,-12],[210,134,-13]];
  const run=$derived(3*part(p,.035,step===7?.74:.96));
  const cover=$derived(step===7?ease(p,.74,.83):0);
  const chill=$derived(step===7?ease(p,.84,.99):0);
  const sx=(t:number)=>-24+45*t;
  const sy=(t:number)=>-6*(1-t)**2-52*t*(1-t)+5*t*t;
  const seam=`M-24 -6 Q-1.5 -26 21 5`;
</script>

{#if chill>0}<g opacity={chill}>{@render fridge()}</g>{/if}
<g transform="translate({mix(158,217,chill)} {mix(125,124,chill)-12*Math.sin(Math.PI*chill)}) scale({mix(1,.44,chill)}) translate(-158 -125)">
  <g transform="translate(158 125) scale(1.81 1.57)">{@render plate()}</g>
  {#each batch as s,i (s)}
    {@const f=part(run-i)}
    {@const cut=step===7?ease(f,.12,.43):0}
    {@const pull=step===7?ease(f,.49,.81):0}
    {@const q=1-pull}
    <g transform="translate({s[0]} {s[1]}) rotate({s[2]})">
      {@render meat(0)}
      {#if step>=6}
        <path d={seam} fill="none" stroke="#e8ebe1" stroke-width="3" pathLength="1" stroke-dasharray="{cut} 2"/>
        {#if q>0}<path d="M-24 -6 Q{mix(-24,-1.5,q)} {mix(-6,-26,q)} {sx(q)} {sy(q)}" fill="none" stroke="#554b43" stroke-width={step===7?1.55:1.15}/>{/if}
      {/if}
      {#if step===5}{@render jacket()}{/if}
      {#if step===7 && f>0 && f<1}
        {@const grabY=5-37*pull}
        {@const grabX=21-9*pull}
        {@const retire=ease(f,.81,.99)}
        {#if pull>0}<path d="M{grabX+21*retire} {grabY-19*retire} Q{grabX-12+21*retire} {grabY+17-19*retire} {sx(q)+21*retire} {sy(q)-19*retire}" fill="none" stroke="#51473e" stroke-width="1.7" opacity={1-retire}/>{/if}
        <g opacity={Math.min(1,f*12)*(1-retire)}><ChefKnife transform="translate({sx(cut)-9*pull+21*retire} {sy(cut)-37*pull-19*(1-ease(f,0,.12))-19*retire}) rotate(-11) scale(.43) translate(48 22)"/></g>
      {/if}
    </g>
  {/each}
  {#if cover>0}
    <g transform="translate(158 {125-28*(1-cover)})" opacity={cover}>
      <path d="M-120 0Q-112 -22 -86 -28Q0 -48 88 -26Q112 -19 120 0Q114 25 48 32Q-75 41 -112 14Z" fill="#c6e2e4" fill-opacity=".26" stroke="#8fa9ac"/>
      <path d="M-89 -13Q-68 -23 -40 -23M40 -24l21 3" fill="none" stroke="#ecf7f5" stroke-width="2.5"/>
    </g>
  {/if}
</g>
{#if step===5 || step===6}
  {@const bx=step===5?72:236}
  <g transform="translate({bx} 57) scale(.71 .63)">{@render bowl()}</g>
  {#each batch as s,i (s)}
    {@const f=part(run-i)}
    {@const grip=ease(f,.01,.18)-ease(f,.78,.99)}
    {@const move=ease(f,.21,.76)}
    {@const rad=s[2]*Math.PI/180}
    {@const ox=step===5?-39:0}
    {@const oy=step===5?-2:0}
    {@const x=mix(s[0]+ox*Math.cos(rad)-oy*Math.sin(rad),bx+(i-1)*17,move)}
    {@const y=mix(s[1]+ox*Math.sin(rad)+oy*Math.cos(rad),57+(i%2)*4,move)-31*Math.sin(Math.PI*move)}
    {@const scale=mix(1,.58,move)}
    {@const angle=mix(s[2],i*15-16,move)}
    <g transform="translate({x} {y}) rotate({angle}) scale({scale})">
      {#if step===5}{@render head(0)}{:else}{@render jacket()}{/if}
      {#if f>0 && f<1}<g transform="translate({step===5?0:-6} {-5-30*(1-grip)}) rotate({-angle}) scale(.64)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>{/if}
    </g>
  {/each}
{/if}
