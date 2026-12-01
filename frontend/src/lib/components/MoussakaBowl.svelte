<svelte:options namespace="svg" />
<script lang="ts">
  import BalloonWhisk from './BalloonWhisk.svelte';
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { crumb } from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  import { eggBowl } from './MoussakaFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const cheese=sites(35);
  const tip=$derived(ease(p,.025,.17));
  const slide=$derived(ease(p,.12,.19));
  const drop=$derived(ease(p,.19,.30));
  const leave=$derived(ease(p,.26,.38));
  const grated=$derived(part(p,.31,.565));
  const blend=$derived(ease(p,.557,.856));
  const whirl=$derived(6*Math.PI*blend);
</script>

<g transform="translate(154 125) scale(2.35)">{@render eggBowl(1,blend)}</g>
{#if leave<1}
  <g transform="translate({126-40*leave} {71-17*leave}) rotate({36*tip}) scale(.53) translate(-71 0)" opacity={1-leave}>{@render bowl()}</g>
{/if}
{#if blend<1}
  {@const a=.6283*tip}
  {@const x=126-37*(1-slide)*Math.cos(a)}
  {@const y=71-37*(1-slide)*Math.sin(a)-3*(1-slide)}
  <g transform="translate({mix(x,146+8*Math.sin(whirl),drop)} {mix(y,124,drop*drop)}) rotate({31*tip*(1-drop)}) scale({mix(.86,1.19,drop)+.62*blend} {mix(.87,1.4-.73*drop,drop)-.38*blend})" opacity={1-blend}>
    <path d="M-23 0Q-25 -5 -17 -7Q-12 -14 -6 -11Q-2 -18 3 -18Q2 -13 9 -12Q18 -13 19 -6Q30 0 20 4Q8 10 -11 7Q-24 6 -23 0Z" fill="#fff9e8" stroke="#cabb99" stroke-width="1.5"/><path d="M-17 1q8 -5 16 -4t12 -3 M-9 4q8 -1 13 -2" fill="none" stroke="#e1d7bc" stroke-width="1.8"/>
  </g>
{/if}
{#if p<.29}
  {@const lift=ease(p,.017,.106)-ease(p,.195,.28)}
  <g transform="translate({82+43*slide} {43+19*lift+7*slide}) rotate({14+26*tip}) scale(.75)" opacity={lift}>{@render spoon()}</g>
{/if}
{#if p>=.31}
  {#if grated<1}<g transform={tipPose(grated,175,63,40,71)} opacity={ease(grated,0,.08)}>{@render bowl()}</g>{/if}
  {#if blend<1}
    {#each cheese as s (s.i)}
      <g transform={feedPose(grated,175,63,40,s.x,s.y,s.i/34,165+16*s.x+10*blend*Math.cos(whirl+s.i),124+5*s.y)} opacity={ease(grated,0,.08)*(1-blend)}><g transform="rotate({s.angle+40*blend}) scale(.73)">{@render crumb('cheese',s.i)}</g></g>
    {/each}
  {/if}
{/if}
{#if p>.516 && p<.89}
  {@const dip=ease(p,.516,.56)-ease(p,.847,.89)}
  <path d="M112 125q8 -6 22 -6 M172 132q17 -.8 23 -4 M134 126q8 4 22 2t6 -4" stroke="#fff0c8" stroke-width="2.5" fill="none" opacity={dip*Math.sin(Math.PI*blend)}/>
  <g transform="translate({154-24*Math.cos(whirl)} {122+4.8*Math.sin(whirl)-31*(1-dip)}) rotate({15+10*Math.cos(whirl)})" opacity={dip}><BalloonWhisk/></g>
{/if}
{#if p>.857}<g opacity={ease(p,.857,.87)}>{@render seasoning(part(p,.857,.99),'pepper',154,125,35)}</g>{/if}
