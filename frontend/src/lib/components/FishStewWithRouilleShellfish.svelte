<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import PaellaCatch from './PaellaCatch.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { head, shell, peeledPrawn } from './FishStewWithRouilleFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const prawns=[[155,98],[205,141]], valves=[[95,125],[155,132],[207,124]];
  const spine=(u:number)=>-6-39*u+48*u*u;
</script>

{#snippet grip(x:number,y:number,angle:number,t:number,scale:number)}
  <g transform="translate({x} {y-16*(1-t)}) rotate({angle}) scale({scale})" opacity={Math.min(1,4*t)}>{@render tongs(.09+.65*(1-t))}</g>
{/snippet}
{#if step===1 || step===2}
  {@render board()}
  {#if step===1}<g transform="translate(66 62) scale(.71 .63)">{@render bowl()}</g>{/if}
  {#each prawns as at,i (at)}
    {@const t=part(p,.015+i*.48,.49+i*.48)}
    {@const twist=ease(t,.08,.23)}
    {@const detach=ease(t,.22,.46)}
    {@const peel=ease(t,.54,.88)}
    {@const hx=mix(at[0]-43,53+i*12,detach)}
    {@const hy=mix(at[1]-3,61+i*2,detach)-24*Math.sin(Math.PI*detach)}
    {@const sx=mix(at[0],76+i*12,peel)}
    {@const sy=mix(at[1],58+i*3,peel)-34*Math.sin(Math.PI*peel)}
    <g transform="translate({at[0]} {at[1]}) scale(1.17)">{@render peeledPrawn(0)}
      {#if step===2}
        {@const pulled=ease(t,.27,.76)}
        {@const taken=ease(t,.75,.93)}
        {@const x0=mix(-22,-47,taken)-16*pulled}
        {@const y0=spine(0)-29*pulled-11*taken}
        {@const x1=-22+41*pulled}
        {@const y1=spine(pulled)}
        <g opacity={1-ease(t,.89,.98)}>
          {#if pulled<1}<path d="M{x1} {y1} Q{(x1+19)/2} {y1+(.5-.5*pulled)*(-39+96*pulled)} 19 3" fill="none" stroke="#484941" stroke-width="1.7"/>{/if}
          {#if pulled>0}<path d="M{x0} {y0} Q{mix(x0,x1,.5)} {mix(y0,y1,.5)+20*pulled} {x1-25*taken} {y1-33*taken}" fill="none" stroke="#484941" stroke-width="1.7"/>{/if}
        </g>
        {#if (i===0 || t>0) && t<.98}<g opacity={1-ease(t,.89,.98)}><ChefKnife transform="translate({x0} {y0-23*(1-ease(t,.025,.25))}) rotate(-26) scale(.58) translate(48 22)"/></g>{/if}
      {/if}
    </g>
    {#if step===1}
      <g transform="translate({sx} {sy}) rotate({-43*peel}) scale({1.17-.56*peel})">{@render shell(0)}</g>
      <g transform="translate({hx} {hy}) rotate({-36*twist+56*detach}) scale({1.17-.5*detach})">{@render head(0)}</g>
      {#if (i===0 || t>0) && t<.52}{@render grip(hx+3,hy,-78-34*twist,ease(t,0,.08)-ease(t,.46,.52),.61)}
      {:else if t>.5 && t<.95}{@render grip(sx-8,sy-7,-65,ease(t,.50,.55)-ease(t,.88,.95),.60)}{/if}
    {/if}
  {/each}
{:else if step===18}
  {@render basin()}
  <g transform="translate(153 130) scale(1.20 .95)">{@render colander()}</g>
  {#each valves as at,i (at)}
    {@const t=part(p,.01+i*.32,.33+i*.32)}
    {@const lift=ease(t,.02,.15)-ease(t,.80,.99)}
    {@const x=mix(at[0],159,lift)}
    {@const y=mix(at[1],100,lift)}
    {@const clean=ease(t,.17,.50)}
    {@const pull=ease(t,.59,.78)}
    <g transform="translate({x} {y}) scale({.94+.40*lift})">
      <PaellaCatch kind="mussel"/>
      <path d="M-6 0l3 -1m5 -4 3 -1m.5 9 2 -.8" stroke="#967b54" stroke-width="2.3" opacity={1-clean}/>
      {#if t<.89}<g transform="translate({-21*pull} {13*pull})" fill="none" stroke="#827046" stroke-width="1.5" opacity={1-ease(t,.78,.89)}><path d="M-10 7q-8 9 -15 5m15 -5q-5 12 -11 15m11 -14q-1 6 -5 12"/></g>{/if}
    </g>
    {#if t>.08 && t<.55}
      {@const reach=ease(t,.08,.17)-ease(t,.48,.55)}
      {@render shower(x-2,41,44,reach)}
      <g transform="translate({x+7*Math.sin(clean*6*Math.PI)} {y-8-19*(1-reach)}) rotate(38) scale(.81)" opacity={reach}>{@render brushHead()}</g>
    {:else if t>=.52 && t<.86}{@render grip(x-1.34*(16+21*pull),y+1.34*(11+13*pull),143,ease(t,.52,.59)-ease(t,.78,.86),.56)}{/if}
  {/each}
{:else if step===19}
  {@render board()}<g transform="translate(258 83) scale(.56 .62)">{@render bowl()}</g>
  {#each [104,184] as start,i (start)}
    {@const t=part(p,.01+.49*i,.49+.49*i)}
    {@const up=ease(t,.06,.24)-ease(t,.24,.31)+.75*(ease(t,.33,.41)-ease(t,.41,.47))}
    {@const discard=i?ease(t,.68,.91):0}
    {@const x=mix(start,256,discard)}
    {@const y=mix(133,82,discard)-35*up-42*Math.sin(Math.PI*discard)}
    <g transform="translate({x} {y}) rotate({-17+7*up}) scale({1.45-.53*discard})"><PaellaCatch kind="mussel" open={.94*(i?1:1-ease(t,.50,.66))}/></g>
    {#if t>.02 && t<(i?.96:.61)}{@render grip(x+3,y-9,-22,ease(t,.02,.06)-ease(t,i?.91:.50,i?.96:.61),.65)}{/if}
    {#if (t>.30 && t<.36)||(t>.46 && t<.52)}<path d="M{start-25} 145l-7 3m9 -9 -6 -2m48 9 7 3" fill="none" stroke="#bd8660" stroke-width="2"/>{/if}
  {/each}
{/if}
