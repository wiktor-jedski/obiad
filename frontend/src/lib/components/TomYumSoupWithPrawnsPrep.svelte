<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { aromatic, stalk } from './BeefRendangFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import MushroomSlices from './OysterMushroomSoupPrep.svelte';
  import { plate } from './PierogiFood.svelte';
  import { board, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import Cut from './TomYumSoupWithPrawnsCut.svelte';
  import { root } from './TomYumSoupWithPrawnsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const kinds=['onion','tomato','herb'] as const;
  const zones=[76,165,251];
  const peelBands=[-14,-4,3,14];
  const bruises=[[103,102],[158,102],[213,102],[103,139],[158,139],[213,139]];
</script>

{#if step===1}
  {@const set=ease(p,.85,.98)}
    {@render board()}
    <g transform="translate(249 56) scale(.57 .63)">{@render plate()}</g>
    {#each kinds as k,i (k)}
      {@const t=part(p,i*.28,.27+i*.28)}
      <g transform="translate({zones[i]} {117+(i===2?-61*set:0)}) scale({i===2?1-.34*set:1})"><Cut kind={k} progress={t} active={p>=i*.28 && t<1}/></g>
    {/each}
    {#if p>.82 && set<1}<g transform="translate(246 {122-61*set}) rotate(-7) scale(.74)" opacity={ease(p,.82,.86)*(1-ease(set,.73,1))}>{@render spoon()}</g>{/if}
{:else if step===2}
  {@const run=3*part(p,.035,.94)}
  {@const n=Math.min(2,Math.floor(run))}
  {@const f=run-n}
  {@const push=ease(f,.10,.65)}
  {@const back=ease(f,.74,1)}
  {@render board()}
  <g transform="translate(150 114) scale(1.94)">
    {@render root()}
    {#each peelBands.slice(0,-1) as top,i (top)}
      {@const q=part(run-i)}
      {@const scrape=ease(q,.10,.65)}
      {@const release=ease(q,.65,.95)}
      {@const edge=mix(-36,36,scrape)}
      {@const h=peelBands[i+1]-top}
      {#if scrape<1}<clipPath id="{id}-skin-{i}"><rect x={edge} y={top} width={37-edge} height={h}/></clipPath><g clip-path="url(#{id}-skin-{i})">{@render aromatic('galangal')}</g>{/if}
      {#if scrape>0}<g transform="translate({mix(edge,27+i%2*4,release)} {mix(top+3,14+i*6,release)}) scale({scrape})"><path d="M0 0q-4 3 -8 2t-10 -1q-6 2 -9 -1l-5 -3 1 -2q6 4 11 2 5 -2 9 .3t9 -2Z" fill="#d2a590" stroke="#9f7763" stroke-width=".8"/></g>{/if}
    {/each}
    {#if p<.99}<g transform="translate({mix(-35,35,push)-70*back} {peelBands[n]+2-12*Math.sin(Math.PI*back)-18*ease(p,.94,.99)}) rotate(78) scale(.65)" opacity={1-ease(p,.94,.99)}>{@render peeler()}</g>{/if}
  </g>
{:else if step===3}
  {@const aside=ease(p,.56,.67)}
  <g transform="translate({mix(160,66,aside)} 125) scale({mix(1,.43,aside)}) translate(-160 -125)">
    {@render board()}
    <g transform="translate(104 116)"><Cut kind="galangal" progress={part(p,0,.27)} active={p<.27}/></g>
    <g transform="translate(205 128)"><Cut kind="chilli" progress={part(p,.28,.56)} active={p>=.28 && p<.56}/></g>
  </g>
  {#if p>.62}
    <g transform="translate(220 123) scale(.70) translate(-160 -121)" opacity={ease(p,.62,.68)}><MushroomSlices step={3} progress={part(p,.68,.96)}/></g>
  {/if}
{:else if step===4}
  {@const run=6*part(p,.04,.94)}
  {@const n=Math.min(5,Math.floor(run))}
  {@const f=run-n}
  {@const hit=ease(f,.02,.46)-ease(f,.55,.81)}
  {@const travel=ease(f,.74,1)}
  {@render board()}
  {#each [102,139] as y,j (y)}
    <g transform="translate(159 {y})">
      {@render stalk(0)}
      {#each [-91,-29,30] as left,i (left)}
        {@const crush=ease(run,3*j+i+.40,3*j+i+.52)}
        <clipPath id="{id}-bruised-{j}-{i}"><rect x={left} y="-15" width={i===2?66: i===1?59:62} height="30"/></clipPath>
        <g clip-path="url(#{id}-bruised-{j}-{i})" transform="scale(1 {1+.26*crush})">{@render stalk(crush)}</g>
      {/each}
    </g>
  {/each}
  <g transform="translate({mix(bruises[n][0],bruises[Math.min(n+1,5)][0],travel)} {mix(bruises[n][1],bruises[Math.min(n+1,5)][1],travel)-41+41*hit})" opacity={1-ease(p,.94,.995)}><ChefKnife transform="rotate(-8) scale(.96) translate(5 11)"/></g>
{/if}
