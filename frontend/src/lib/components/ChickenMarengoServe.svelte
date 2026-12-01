<svelte:options namespace="svg" />
<script lang="ts">
  import Leftovers from './BreadOmeletteLeftovers.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { casserole } from './BeefBourguignonFood.svelte';
  import { mash } from './PierogiFood.svelte';
  import { floret } from './TofuStirFryFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { red, chicken, gravy, cap, kalamata, stew, caps, olives } from './ChickenMarengoFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const herbs=sites(14);
  const scoop=[{m:true,i:2,x:97,y:142},{m:false,i:4,x:151,y:161},{m:true,i:6,x:125,y:162},{m:false,i:5,x:101,y:153}];
</script>

{#if step===11}
  {@const move=ease(p,.08,.28)}
  {@const grip=ease(p,.025,.08)-ease(p,.28,.33)}
  {@const x=mix(80-.54*38,143,move)}
  {@const y=mix(58+.54*10,143,move)-27*Math.sin(move*Math.PI)}
  {@const ladleIn=ease(p,.325,.386)}
  {@const gather=ease(p,.387,.435)}
  {@const carry=ease(p,.44,.574)}
  {@const tipped=ease(p,.574,.60)-ease(p,.69,.74)}
  {@const pour=part(p,.61,.695)}
  {@const out=ease(p,.715,.77)}
  {@const lx=mix(116,126,carry)+48*out}
  {@const ly=mix(58,111,carry)-22*(1-ladleIn)-34*Math.sin(Math.PI*carry)-47*out}
  {@const dishAway=ease(p,.66,.82)}
  {@const sprinkle=part(p,.743,.978)}
  <!-- The two halves and two olives on the right of the pot are the ones the ladle picks up. -->
  <g transform="translate({80-173*dishAway} {58-33*dishAway}) scale(.54)">
    <g transform="translate(-160 -93)">{@render casserole(-1)}</g>
    {@render stew(id,2,true)}
  </g>
  <g transform="translate(176 144) scale(1.47 1.81)">{@render plate()}</g>
  <g transform="translate(220 144) scale(.90 .94)">{@render mash()}</g>
  {#each [[185,124,-29],[202,119,8],[220,124,27]] as g (g[0])}<g transform="translate({g[0]} {g[1]}) rotate({g[2]}) scale(.60)">{@render floret()}</g>{/each}
  {#if pour>0}<g transform="translate(134 {mix(144,148,pour)}) scale({.55*Math.sqrt(pour)} {.75*Math.sqrt(pour)})">{@render gravy()}</g>{/if}
  <g transform="translate({x} {y}) rotate({mix(5,-9,move)}) scale({mix(.54*.67,1.10,move)} {-mix(.54*.48,.86,move)})">{@render chicken(id,1,1)}</g>
  {#if p<.34}<g transform="translate({x-8} {y-2-15*(1-grip)}) rotate(-8) scale({.57+.26*move})" opacity={ease(p,0,.03)-ease(p,.30,.34)}>{@render tongs(1-grip)}</g>{/if}
  {#if p>.32 && out<1}
    {@const head=ease(p,.59,.61)}
    {@const jet=ease(p,.59,.608)-ease(p,.684,.699)}
    {#if jet>0}<path d="M{lx+8} {ly+1} Q{lx+8} {ly+5} 134 {mix(ly+1,144,head)}" stroke={red} stroke-width={5.5*jet} fill="none"/>{/if}
    <g transform="translate({lx+8} {ly}) rotate({27*tipped}) scale(.77)" opacity={ease(p,.32,.35)-ease(p,.74,.77)}><KitchenLadle full={gather*(1-pour)} liquid={red}/></g>
  {/if}
  {#each scoop as item,k (item)}
    {@const pt=item.m?caps[item.i]:olives[item.i]}
    {@const fall=part(p,.59+.015*k,.682+.015*k)}
    {@const sx=mix(80+.54*pt[0],lx+(k%2?2:-4),gather)}
    {@const sy=mix(58+.54*pt[1],ly+(k<2?-2:1),gather)}
    <g transform="translate({mix(sx,item.x,fall)} {mix(sy,item.y,fall*fall)}) scale({mix(.54,1.20,fall)})">
      {#if item.m}{@render cap(item.i)}{:else}{@render kalamata(item.i)}{/if}
    </g>
  {/each}
  {#if p>.67}
    <g transform="translate({-166*(1-ease(p,.67,.743))} 0)">
      {#if sprinkle<1}<g transform={tipPose(sprinkle,146,78,33,86)}>{@render plate()}</g>{/if}
      {#each herbs as h (h.i)}
        <g transform={feedPose(sprinkle,146,78,33,h.x,h.y,h.i/13,137+38*h.x,143+14*h.y)}><g transform="rotate({h.angle}) scale(.72)">{@render chopped()}</g></g>
      {/each}
    </g>
  {/if}
{:else if step===12}
  <clipPath id="{id}-fridge-view"><path d="M0 0H320V200H0V101H138V81H0Z"/></clipPath>
  <g clip-path="url(#{id}-fridge-view)">
    <Leftovers step={6} progress={p}>
      {#snippet leftovers()}
        <g transform="scale(.48 .62)">{@render gravy()}</g>
        <g transform="translate(1 0) rotate(-5) scale(.76 -.57)">{@render chicken(id,1,1)}</g>
        <g transform="translate(-30 4)">{@render cap(6)}</g><g transform="translate(19 -7)">{@render cap(2)}</g>
        <g transform="translate(-23 -7)">{@render kalamata(4)}</g><g transform="translate(24 5)">{@render kalamata(5)}</g>
        <g transform="translate(-11 -2) scale(.69)">{@render chopped()}</g>
      {/snippet}
    </Leftovers>
  </g>
{/if}
