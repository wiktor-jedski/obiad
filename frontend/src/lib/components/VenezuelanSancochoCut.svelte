<svelte:options namespace="svg" />
<script lang="ts">
  import type { Snippet } from 'svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  let {t, edges, height, whole, face, result, score=false, gap=5, size=.62}: {
    t:number; edges:number[]; height:number; whole:Snippet; face?:Snippet<[number]>;
    result?:Snippet<[number]>; score?:boolean; gap?:number; size?:number;
  }=$props();
  const id=$props.id();
  const n=$derived(edges.length-2);
  const start=$derived(score?.32:.035);
  const travel=$derived(part(t,start,.94)*n);
  const stroke=$derived(Math.min(n-1,Math.floor(travel)));
  const f=$derived(travel-stroke);
  const done=$derived(stroke+Number(f>=.5));
</script>
<defs><g id="{id}-whole">{@render whole()}</g></defs>
{#if done<n}
  <clipPath id="{id}-rest"><rect x={edges[done]} y={-height-4} width={edges[n+1]-edges[done]} height={2*height+8}/></clipPath>
  <use href="#{id}-whole" clip-path="url(#{id}-rest)"/>
{/if}
{#each edges.slice(0,-1) as left,i (left)}
  {#if i<done || done===n}
    {@const open=ease(travel,Math.min(i,n-1)+.5,Math.min(i,n-1)+.83)}
    <g transform="translate({(i===n?1:i-n)*gap*open} 0)">
      {#if result}
        <g transform="translate({(left+edges[i+1])/2} 0)">{@render result(i)}</g>
      {:else}
        <clipPath id="{id}-piece{i}"><rect x={left} y={-height-4} width={edges[i+1]-left} height={height*2+8}/></clipPath>
        <use href="#{id}-whole" clip-path="url(#{id}-piece{i})"/>
        {#if face}<g opacity={open}>{@render face(i)}</g>{/if}
      {/if}
    </g>
  {/if}
{/each}
{#if score && t>0 && t<start}
  {@const pass=part(t,.015,.29)*2}
  {@const row=Math.min(1,Math.floor(pass))}
  {@const s=pass-row}
  {@const x=mix(edges[0],edges[n+1],ease(s,.05,.68)-ease(s,.72,.99))}
  <ChefKnife transform="translate({x} {(row-.5)*height*.7-9*(1-ease(s,.01,.12)+ease(s,.7,.84))}) rotate(-162) scale({size}) translate(48 22)"/>
{:else if t>0 && t<1}
  {@const x=mix(edges[stroke+1],edges[Math.min(stroke+2,n)],ease(f,.81,1))}
  {@const y=-height-9+(height*2+9)*(ease(f,.04,.5)-ease(f,.55,.81))}
  <g opacity={ease(t,0,.033)-ease(t,.94,1)}><ChefKnife transform="translate({x} {y}) rotate(-105) scale({size}) translate(48 22)"/></g>
{/if}
