<svelte:options namespace="svg" />
<script lang="ts">
  import Wok from './YakiUdonWok.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { greens, vegetable } from './YakiUdonFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const sweep=$derived(part(p,.14,.77));
  const clear=$derived(ease(p,.82,.97));
  const tip=$derived(-.72*(ease(p,.045,.20)-clear));
  const bx=$derived(221.5-138*sweep-20*clear);
  const by=$derived(66-16*Math.sin(Math.PI*sweep)-20*clear);
</script>

<Wok step={12} progress={p}/>
{#if clear<1}
  <g transform="translate({bx} {by}) rotate({tip*180/Math.PI}) translate(25.5 0) scale(.85)" opacity={1-clear}>{@render bowl()}</g>
{/if}
{#each greens.slice(7) as g,i (g.i)}
  {@const release=.18+.092*i}
  {@const slide=ease(p,release-.09,release)}
  {@const fall=part(p,release,release+.16)}
  {@const dx=(25.5+g.x*17.85)*(1-slide)}
  {@const dy=g.y*3.4*(1-slide)}
  {@const airborne=Math.min(sweep,part(release,.14,.77))}
  {@const lipX=fall>0?221.5-138*airborne:bx}
  {@const lipY=fall>0?66-16*Math.sin(Math.PI*airborne):by}
  <g transform="translate({mix(lipX+dx*Math.cos(tip)-dy*Math.sin(tip),206-20*i,fall)} {mix(lipY+dx*Math.sin(tip)+dy*Math.cos(tip),115+12*g.y,fall*fall)}) rotate({g.angle+28*fall}) scale({mix(.72,1.30,fall)})">{@render vegetable('green',g.i)}</g>
{/each}
