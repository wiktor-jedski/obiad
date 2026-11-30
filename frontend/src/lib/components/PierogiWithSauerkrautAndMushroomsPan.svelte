<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { kraut } from './LazankiWithSauerkrautAndSausageFood.svelte';
  export { filling };
  const onions=sites(19), mushrooms=sites(28), cabbage=sites(44);
  const plated=[[-24,-1,-13],[21,-3,15],[0,9,0]];
</script>
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { plate, pierog, steam } from './PierogiFood.svelte';
  import { ease, part, mix, onionDie } from './ZucchiniKitchen.svelte';
  import { fat, burner } from './CarbonaraFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { timer } from './PadThai.svelte';
  let { step, progress:p }: { step:number; progress:number }=$props();
</script>

{#snippet crumble(i:number)}
  <path d="M-3.8 -.8 l1.6 -2.6 3.9 -.4 2.2 2.6 -1.6 3.2 -4.5 .4Z" fill={['#775036','#936747','#a18356','#775a40'][i%4]} stroke="#62472f" stroke-width=".8" />
  <path d="m-1.6 -1.6 2.7 -.4" stroke="#c6a47b" stroke-width=".9" />
{/snippet}
{#snippet filling()}
  <path d="M-15 2 Q-15 -4 -10 -5 Q-9 -10 -4 -8 Q1 -13 7 -8 Q13 -9 14 -3 Q19 .5 15 5 Q6 10 -6 8 Q-14 8 -15 2Z" fill="#ac9360" stroke="#8d7850" stroke-width="1.3" />
  {#each cabbage.slice(0,12) as s (s.i)}<g transform="translate({19*s.x} {9*s.y-1}) rotate({s.angle}) scale(.46)">{@render kraut(s.i,true,1)}</g>{/each}
  {#each mushrooms.slice(0,8) as s (s.i)}<g transform="translate({25*s.x} {11*s.y-2}) rotate({s.angle}) scale(.58)">{@render crumble(s.i)}</g>{/each}
{/snippet}
{#snippet finishPlate()}
  {@const center=ease(p,.02,.28)}
  {@const t=part(p,.19,.95)}
  <g transform="translate({mix(230,161,center)} {mix(141,136,center)}) scale({mix(1,1.53,center)})">
    {@render plate()}
    {#each plated as [x,y,a] (x)}<g transform="translate({x} {y-2}) rotate({a}) scale(.61)">{@render pierog(1,1,0)}</g>{/each}
  </g>
  {#if p>.12}
    <g opacity={ease(p,.12,.19)}>
      {#if t<1}<g transform="{tipPose(t,132,62,47,100)} translate(-146 -120)"><Skillet />{@render fat(1-ease(t,.22,.71),.58)}</g>{/if}
      {#each onions as s (s.i)}
        <g transform="{feedPose(t,132,62,47,s.x,s.y,s.i/18,160+55*s.x,125+12*s.y)} rotate({s.angle})">
          <path d="M-3.7 -1.8 l3.6 -1.7 4 1.4 .3 3.5 -4.5 2 -3.2 -1.5Z" fill={['#bb813f','#c69853','#a46c3d'][s.i%3]} stroke="#926636" stroke-width="1" />
          <path d="m-2 -1 2.4 -.8" stroke="#eed091" stroke-width="1" />
        </g>
      {/each}
    </g>
  {/if}
{/snippet}

{#if step===28}{@render finishPlate()}
{:else}
  {@const first=step===12}
  {@const adding=step!==14}
  {@const t=adding?part(p,0,first?.61:.40):1}
  {@const off=step===14?ease(p,.035,.43):0}
  {@const cool=step===14?ease(p,.43,.98):0}
  {@const stir=adding?(first?part(p,.33,.93):part(p,.3,.96)):0}
  {@const swing=Math.sin(stir*Math.PI)}
  {@const a=stir*Math.PI*4}
  <g transform="translate({mix(146,245,off)} {mix(170,153,off)}) scale({mix(1,.72,off)})">{@render burner(0,0,(1-off)*.83)}</g>
  <g transform="translate({mix(146,90,off)} {mix(120,126,off)-12*Math.sin(off*Math.PI)}) scale({mix(1,.74,off)}) translate(-146 -120)">
    <Skillet />{@render fat(1,.25)}
    {#each onions as s (s.i)}
      <g transform="translate({146+73*s.x+5*swing*Math.cos(a+s.i)} {120+18*s.y+2*swing*Math.sin(a+s.i)}) rotate({s.angle+27}) scale(.65)" opacity=".76">{@render onionDie()}</g>
    {/each}
    {#if adding && t<1}<g transform={tipPose(t,127,66,45,67)}>{@render plate()}</g>{/if}
    {#each mushrooms as s (s.i)}
      {@const x=146+69*s.x+6*swing*Math.sin(a+s.i)}
      {@const y=119+19*s.y+2.4*swing*Math.cos(a+s.i)}
      <g transform="{first?feedPose(t,127,66,45,s.x,s.y,s.i/27,x,y):`translate(${x} ${y})`} rotate({s.angle})">{@render crumble(s.i)}</g>
    {/each}
    {#if !first}
      {#each cabbage as s (s.i)}
        <g transform="{feedPose(t,127,66,45,s.x,s.y,s.i/43,146+71*s.y+7*swing*Math.cos(a+s.i),119-20*s.x+3*swing*Math.sin(a+s.i))} rotate({s.angle+23}) scale(.91)">{@render kraut(s.i,true,1)}</g>
      {/each}
      {#if step===13 && p>.31}{@render seasoning(part(p,.31,.52),'salt',129,117,41)}{/if}
      {#if step===14 || p>.5}{@render seasoning(step===14?1:part(p,.5,.71),'pepper',168,119,38)}{/if}
    {/if}
    <g transform="translate(144 95)" opacity={1-cool}>{@render steam(p,first?ease(p,.28,.8)*.72:.72)}</g>
    {#if swing>.01}<g opacity={Math.min(1,swing*5)}><WoodenSpoon x={146+46*Math.sin(a)} y={119+11*Math.cos(a)} angle={19+11*Math.sin(a)} /></g>{/if}
  </g>
  {#if step===13 && p>.69}<g opacity={ease(p,.69,.79)}>{@render timer('≈2 min',part(p,.71,.98))}</g>{/if}
{/if}
