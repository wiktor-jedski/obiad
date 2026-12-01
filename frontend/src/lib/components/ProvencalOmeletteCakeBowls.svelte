<svelte:options namespace="svg" />
<script lang="ts">
  import BalloonWhisk from './BalloonWhisk.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { eggContents, shells } from './CrackedEgg.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { batter, bite, jug, season, sites } from './ProvencalOmeletteCakeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const yolks=[[-23,-3],[17,-5],[38,2],[-39,4],[-1,5]];
</script>

{#snippet raw(time:number,beaten:number)}
  {@render bowl()}
  {#if time>.28}<ellipse rx={63*Math.sqrt(Math.min(1,(time-.28)/3))} ry={13*Math.sqrt(Math.min(1,(time-.28)/3))} fill="#dfd6a0" stroke="none" />{/if}
  {#each yolks as spot,i (spot)}
    {@const phase=part(time-i)}
    {@const drop=ease(phase,.28,.67)}
    {#if phase>.28 && beaten<1}<g transform="translate({spot[0]} {mix(-62,spot[1],drop*drop)}) scale({.75+.07*drop} {.96-.37*drop})" opacity={1-beaten}>{@render eggContents()}</g>{/if}
    {#if time>=i && phase<.94}<g transform="translate({spot[0]} -62) scale(.67) translate(-179 -58)" opacity={i===0?1:ease(phase,0,.09)}>{@render shells(phase)}</g>{/if}
  {/each}
  {#if beaten>0}<g opacity={beaten}><ellipse rx="63" ry="13.4" fill="#edc063" stroke="#c39450" stroke-width="1"/><path d="M-48 -4q11-4 23-5 M24 8q9 0 15-2" stroke="#ffe59e" fill="none"/></g>{/if}
{/snippet}

{#snippet mixing(red:boolean)}
  {@const x=red?236:83}
  {@const side=red?-1:1}
  {@const show=1-ease(p,.50,.65)}
  {@const tilt=ease(p,.035,.18)}
  {@const turn=3.4*Math.PI*ease(p,.64,.97)}
  <g transform="translate({red?83:236} 126) scale(.94)">{@render batter(red?false:null)}</g>
  <g transform="translate({x} 126) scale(.94)">{@render batter(null)}</g>
  {#if show>0}<g transform="translate({x+side*(50+45*(1-show))} {57-24*(1-show)}) rotate({-side*20*tilt}) scale(.65 .75)" opacity={show}>{@render plate()}</g>{/if}
  {#each sites as s (s.i)}
    {@const fall=ease(p,.13+s.i*.006,.27+s.i*.006)}
    {@const sourceX=x+side*50+s.x*38}
    {@const sourceY=56+s.y*7-side*.33*s.x*38*tilt}
    {@const a=s.angle*Math.PI/180}
    <g transform="translate({mix(sourceX,x+53*(s.x*Math.cos(turn)-s.y*Math.sin(turn)),fall)} {mix(sourceY,125+10.5*(s.x*Math.sin(turn)+s.y*Math.cos(turn)),fall*fall)}) rotate({a*52+turn*12}) scale({mix(.92,.66,fall)})">{@render bite(red,s.i)}</g>
  {/each}
  {@render season(part(p,.43,.72),x,125,43)}
  {#if p>.58 && p<.99}
    {@const dip=ease(p,.58,.67)-ease(p,.91,.99)}
    <g opacity={Math.min(1,3*dip)}><WoodenSpoon x={x+22*Math.cos(turn)} y={125+5*Math.sin(turn)-30*(1-dip)} angle={19+12*Math.sin(turn)} /></g>
  {/if}
{/snippet}

{#if step===1 || step===2}
  {#each [83,236] as x,k (x)}
    {@const local=part(p,k*.44,.54+k*.44)}
    {@const beat=ease(local,.24,.93)}
    {@const spin=beat*5*Math.PI}
    <g transform="translate({x} 126) scale(.94)">
      {@render raw(step===1?5*part(p,k*.045,.94+k*.045):5,step===1?0:beat)}
      {#if step===2}
        {@render season(part(local,.01,.46),0,-1,48)}
        {#if local>.16 && local<1}
          {@const lower=ease(local,.16,.29)-ease(local,.91,1)}
          <g opacity={Math.min(1,3*lower)} transform="translate({18*Math.cos(spin)} {-27*(1-lower)+4*Math.sin(spin)}) rotate({26+11*Math.cos(spin)}) scale(.85)"><BalloonWhisk /></g>
        {/if}
      {/if}
    </g>
  {/each}
{:else if step===7 || step===12}
  {@render mixing(step===12)}
{:else if step===14}
  {@const tilt=ease(p,.06,.33)-ease(p,.73,.96)}
  {@const sent=ease(p,.28,.76)}
  {@const scale=.78}
  {@const lipX=132+53*tilt}
  {@const lipY=97-24*tilt}
  {@const surface=132+1.7*(20-38*sent*.96)}
  <g transform="translate(208 132) scale(1.7)">{@render jug(false,sent*.96)}</g>
  <g transform="translate({lipX} {lipY}) rotate({33*tilt}) scale({scale}) translate(-69 0)">{@render batter(false,1-sent)}</g>
  {#if p>.28 && p<.79}
    {@const flow=ease(p,.28,.33)-ease(p,.72,.79)}
    <path d="M{lipX} {lipY} Q196 {lipY+10} 196 {mix(lipY,surface,ease(p,.28,.33))}" fill="none" stroke="#e7b858" stroke-width={5.5*flow}/>
    {#each [0,.33,.67] as offset (offset)}
      {@const f=(part(p,.28,.79)*4+offset)%1}
      <g transform="translate({mix(lipX,196,f)} {mix(lipY,surface,f*f)}) scale(.46)" opacity={flow}>{@render bite(false,3+Math.round(offset*8))}</g>
    {/each}
  {/if}
{/if}
