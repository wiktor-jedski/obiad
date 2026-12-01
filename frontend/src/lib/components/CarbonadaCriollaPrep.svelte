<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import PumpkinPrep from './RoastedPumpkinWithFetaPrep.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import BeefPrep from './BeefStewPrep.svelte';
  import { pumpkin, half, pulp, cube } from './RoastedPumpkinWithFetaFood.svelte';
  import { potato } from './PierogiFood.svelte';
  import { potatoCube } from './PaprikaCreamPorkStewFood.svelte';
  import { board, bowl, onionDie, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const sides = [-1,1];
  const centers = [94,226];
  const edges = [-38,-12,12,38];
  const dice = sites(36);
  const onionCuts = [119,132,146,159,173,184];
  const stations = [[80,50],[240,50],[80,150],[240,150]];
</script>

{#snippet halve(t:number)}
  {@const down = ease(t,.09,.49)}
  {@const open = ease(t,.49,.93)}
  {@const lift = ease(t,.51,.76)}
  {@render board()}
  {#each sides as sign,i (sign)}
    <clipPath id="{id}-shell{i}"><rect x={i===0?-54:0} y="-65" width="54" height="109" /></clipPath>
    <g transform="translate({mix(160,centers[i],open)} 114)">
      {#if open<1}<g transform="scale({1-.85*open} 1)" opacity={1-ease(open,.5,1)} clip-path="url(#{id}-shell{i})">{@render pumpkin()}</g>{/if}
      {#if open>0}<g transform="scale({.94*open} .94)">{@render half()}{@render pulp()}</g>{/if}
    </g>
  {/each}
  <g opacity={1-lift}><ChefKnife transform="translate(160 {48+104*down-67*lift}) rotate({-20-83*down*(1-lift)}) scale(.65) translate(48 22)" /></g>
{/snippet}

{#snippet chopPotatoes(t:number)}
  {@const sweep = ease(t,.04,.24)}
  {@const cross = 4*part(t,.31,.94)}
  {@const k = Math.min(3,Math.floor(cross))}
  {@const f = cross-k}
  {@render board()}
  <defs><g id="{id}-root">{@render potato()}</g></defs>
  {#each centers as x,h (x)}
    {#each sides as sign,r (sign)}
      {@const split = ease(sweep,h===0?.34:.95,h===0?.43:1)}
      {#each [0,1,2] as c (c)}
        {@const at = h*2+Math.min(c,1)+(r===0?.38:.59)}
        {@const free = ease(cross,at,at+.28)}
        {@const cx = (edges[c]+edges[c+1])/2}
        <clipPath id="{id}-root{h}{r}{c}"><rect x={edges[c]} y={r===0?-26:0} width={edges[c+1]-edges[c]} height="26" /></clipPath>
        <g transform="translate({x+(c-1)*7*free} {117+sign*(4*split+2*free)}) scale(1.23)">
          {#if free<1}<g opacity={1-free}><use href="#{id}-root" clip-path="url(#{id}-root{h}{r}{c})" /></g>{/if}
          {#if free>0}<g transform="translate({cx} {sign*10.8}) rotate({(h*4+c*3-r*8)*free}) scale(.89 .84)" opacity={free}>{@render potatoCube()}</g>{/if}
        </g>
      {/each}
    {/each}
  {/each}
  {#if t<.31}
    <g opacity={1-ease(t,.24,.31)}><ChefKnife transform="translate({49+221*sweep} {117-19*(1-ease(t,0,.04))-29*ease(t,.24,.31)}) rotate({65*(1-ease(sweep,0,.22))}) scale(-.60 .60) translate(48 22)" /></g>
  {:else if t<.99}
    {@const next = Math.min(k+1,3)}
    {@const x = centers[Math.floor(k/2)]+1.23*edges[1+k%2]}
    {@const nx = centers[Math.floor(next/2)]+1.23*edges[1+next%2]}
    <g opacity={ease(t,.31,.33)-ease(t,.94,.99)}><ChefKnife transform="translate({mix(x,nx,ease(f,.81,1))} {81+69*(ease(f,.05,.6)-ease(f,.64,.81))}) rotate(-104) scale(.57) translate(48 22)" /></g>
  {/if}
{/snippet}

{#snippet onionAside(t:number)}
  {@const aside = ease(t,.74,.85)}
  <g display={t<.74 ? undefined : 'none'}><OnionPrep action="dice" progress={part(t,0,.74)} /></g>
  {#if t>=.74}
    {@const tilt = 26*aside}
    {@const rad = tilt*Math.PI/180}
    {@const size = 1-.44*aside}
    {@const right = 280-130*aside}
    {@const height = 145-56*aside}
    <g transform="translate({right} {height}) rotate({tilt}) scale({size}) translate(-280 -145)" opacity={1-ease(t,.94,1)}>{@render board()}</g>
    <g transform="translate({387-196*aside} 131) scale(.88)">{@render bowl()}</g>
    {#each dice as d (d.i)}
      {@const bit = d.i%6}
      {@const slide = ease(t,.82+d.i*.0014,.887+d.i*.0014)}
      {@const fall = ease(t,.887+d.i*.0014,.946+d.i*.0014)}
      {@const dx = (onionCuts[Math.floor(d.i/6)]-15+(bit%2)*3-280)*size*(1-slide)}
      {@const dy = (123+Math.floor(bit/2)*8+(bit%2?7:-2)-145)*size*(1-slide)}
      <g transform="translate({mix(right+dx*Math.cos(rad)-dy*Math.sin(rad),191+42*d.x,fall)} {mix(height+dx*Math.sin(rad)+dy*Math.cos(rad),131+8*d.y,fall*fall)}) rotate({mix(bit%2?21:-14,d.angle,fall)}) scale({mix(size,.76,fall)})">{@render onionDie()}</g>
    {/each}
  {/if}
{/snippet}

{#snippet vegetableStations()}
  <!-- Cut between boards at the end of each action; pull back for the separate onion bowl. -->
  {@const active = p<.25?0:p<.48?1:p<.71?2:3}
  {@const start = ease(p,0,.045)}
  {@const finish = ease(p,.94,1)}
  {@const zoom = 1+start-finish}
  {@const cx = mix(160,stations[active][0],zoom-1)}
  {@const cy = mix(100,stations[active][1],zoom-1)}
  <defs><clipPath id="{id}-station"><rect width="320" height="200" /></clipPath></defs>
  <g transform="translate(160 100) scale({zoom}) translate({-cx} {-cy})">
    {#each stations as s,i (s)}
      <g transform="translate({s[0]-80} {s[1]-50}) scale(.5)" clip-path="url(#{id}-station)" display={zoom===2 && i!==active ? 'none' : undefined}>
        {#if i===0}
          <g display={p<.25 ? undefined : 'none'}><PumpkinPrep step={6} progress={part(p,.035,.24)} /></g>
          {#if p>=.25}
            {@render board()}
            {#each centers as x,h (x)}
              {#each [-1,0,1] as col (col)}
                {#each [-1,0,1] as row (row)}
                  <g transform="translate({x+35*col} {114+30*row}) rotate({h*7+(col+1)*5-(row+1)*8}) scale(1.28)">{@render cube()}</g>
                {/each}
              {/each}
            {/each}
          {/if}
        {:else if i===1}{@render onionAside(part(p,.25,.47))}
        {:else if i===2}<BeefPrep step={6} progress={part(p,.48,.70)} />
        {:else}{@render chopPotatoes(part(p,.71,.935))}{/if}
      </g>
    {/each}
  </g>
{/snippet}

{#if step===1}
  {#if p<.43}{@render halve(part(p,0,.43))}{:else}<PumpkinPrep step={5} progress={part(p,.43,1)} />{/if}
{:else if step===2}{@render vegetableStations()}
{:else if step===3}<BeefPrep step={2} progress={p} />{/if}
