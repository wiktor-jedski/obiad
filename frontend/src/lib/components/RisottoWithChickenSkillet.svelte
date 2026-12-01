<svelte:options namespace="svg" />

<script lang="ts">
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { cube } from './ChickenCouscousFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { clusters, pieces, fatPan, seasonedCube, season } from './RisottoWithChickenFood.svelte';
  let {step, progress:p}: {step:number; progress:number} = $props();
  const bowlSites=pieces.map(s=>({x:159+(s.x-146)*1.03,y:125+(s.y-120)*.68}));
  const onPlate=[[198,147],[251,147],[225,151]];
</script>

{#if step===2}
  <g transform="translate(158 129) scale(1.38 1.03)">{@render bowl()}</g>
  {#each pieces as s (s.i)}
    <g transform="translate({bowlSites[s.i].x} {bowlSites[s.i].y}) rotate({s.angle}) scale({s.size*1.10})">{@render cube(0,0)}</g>
  {/each}
  {@render season(p,bowlSites)}
{:else if step===3}
  {@const load=part(p,0,.29)}
  {@const browning=ease(p,.29,.74)}
  {@const flips=part(p,.29,.765)*3}
  {@const k=Math.min(2,Math.floor(flips))}
  {@const f=flips-k}
  {@const reach=ease(f,.04,.32)}
  {@const lift=Math.sin(part(f,.32,.76)*Math.PI)}
  {@const tool=ease(p,.272,.31)-ease(p,.75,.80)}
  {@render fatPan(p,browning,.92)}
  {#if load<1}{@render feeder(load)}{/if}
  {#if tool>0}
    {@const next=Math.min(2,k+1)}
    <g transform="translate({mix(clusters[k][0]-8+10*reach,clusters[next][0]-8,ease(f,.77,1))} {clusters[k][1]+11-10*reach-21*lift-22*(1-tool)}) rotate({-17+24*reach-60*lift}) scale(.94)" opacity={tool}>{@render spatula()}</g>
  {/if}
  {#each pieces as s (s.i)}
    {@const turn=part(flips,s.batch+.30+s.j*.022,s.batch+.72+s.j*.022)}
    {@const arc=Math.sin(turn*Math.PI)}
    <g transform={transfer(load,s.i,pieces.length,s.x+3*arc,s.y-18*arc,s.angle+180*turn,s.size)}>
      {@render seasonedCube(Math.min(1,.26*browning+.74*ease(turn,.2,.77)))}
    </g>
  {/each}
  {@render bubbles(p,146,119,84,21,.58*ease(p,.12,.31))}
  <g opacity={browning*.60}>{@render steam(141,90,p)}</g>
  {@render thermometer(part(p,.36,.993))}
{:else if step===4}
  {@const camera=ease(p,0,.15)}
  {@const scale=mix(1,.66,camera)}
  {@const panX=mix(146,99,camera)}
  {@const panY=mix(120,104,camera)}
  {@const laps=part(p,.155,.96)*3}
  {@const k=Math.min(2,Math.floor(laps))}
  {@const f=laps-k}
  {@const load=ease(f,.10,.27)}
  {@const carry=ease(f,.27,.68)}
  {@const ret=ease(f,.77,.99)}
  {@const next=Math.min(2,k+1)}
  {@const pickupX=panX+scale*(clusters[k][0]-146)}
  {@const pickupY=panY+scale*(clusters[k][1]-120)}
  {@const lx=mix(mix(pickupX,onPlate[k][0],carry),panX+scale*(clusters[next][0]-146),ret)}
  {@const ly=mix(mix(pickupY+2,onPlate[k][1]-4,carry)-32*Math.sin(Math.PI*carry),panY+scale*(clusters[next][1]-120),ret)-17*Math.sin(Math.PI*ret)}
  <g transform="translate({panX} {panY}) scale({scale}) translate(-146 -120)">{@render fatPan(p,1,.6)}</g>
  <g transform="translate(227 151) scale(1.20 .96)" opacity={camera}>{@render plate()}</g>
  {#if p>=.14 && p<.98}
    {@const appear=ease(p,.14,.18)-ease(p,.948,.98)}
    <g transform="translate({lx} {ly-20*(1-appear)}) rotate({-8+14*carry-21*ease(f,.64,.76)}) scale(.90)" opacity={appear}>{@render slotted()}</g>
  {/if}
  {#each pieces as s (s.i)}
    {@const t=part(laps-s.batch)}
    {@const gather=ease(t,.10,.27)-ease(t,.66,.80)}
    {@const flight=ease(t,.27,.68)}
    {@const cx=clusters[s.batch][0]}
    {@const cy=clusters[s.batch][1]}
    {@const dx=s.x-cx}
    {@const dy=s.y-cy}
    {@const x=mix(panX+scale*(s.x-146),onPlate[s.batch][0]+dx*.64,flight)-dx*.22*gather}
    {@const y=mix(panY+scale*(s.y-120),onPlate[s.batch][1]+dy*.42,flight)-32*Math.sin(Math.PI*flight)-dy*.26*gather-4*gather}
    <g transform="translate({x} {y}) rotate({s.angle+180-12*gather}) scale({s.size*mix(scale,.77,flight)})">{@render seasonedCube(1)}</g>
  {/each}
{/if}
