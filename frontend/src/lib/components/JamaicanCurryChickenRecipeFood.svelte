<svelte:options namespace="svg" />
<script module lang="ts">
  import { cube } from './ChickenCouscousFood.svelte';
  import { potatoBite } from './BengaliChickenCurryWithPotatoesFood.svelte';
  import { chopped } from './BrownStewChickenFood.svelte';
  import { thymeLeaf } from './FishStewWithRouilleFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { onionDie } from './ZucchiniKitchen.svelte';
  export { chicken, root, aromatic, sauce, finishedBites };
  export const gravy='#b17b2d';
  export const herbs=sites(46);
  export const meat=[[-49,-10],[-22,-12],[4,-13],[37,-11],[-67,1],[-38,0],[-10,1],[20,-1],[-51,11],[-20,12],[12,12],[48,9]];
  export const spuds=[[-63,-9],[-36,-13],[18,-12],[52,-9],[1,-1],[38,0],[-58,7],[66,5]];
</script>

{#snippet chicken(cooked:number,coat:number)}
  {@render cube(cooked,0)}
  <g opacity={coat*(.52+.48*cooked)} stroke-linejoin="round" stroke-width="1.15">
    <path d="M-9 -4 L-3 -8 Q-1 -9 2 -8 L9 -5 Q11 -3 10 0 L8 6 L-2 8 L-9 4Z" fill={`hsl(${41-10*cooked} 68% ${51-7*cooked}%)`} stroke="#91602e" />
    <path d="M-9 -4 L-3 -8 Q-1 -9 2 -8 L9 -5 L3 0 Q1 1 -2 0Z" fill={`hsl(${47-7*cooked} 76% ${68-8*cooked}%)`} stroke="none" />
    <path d="m-6 -4 3 -1 m6 6 -1 4" fill="none" stroke="#f1cb75" />
    <path d="m2 -5 1 .3 M-6 2 l1 .3 m8 -5 1 -.4" stroke="#776239" />
  </g>
{/snippet}
{#snippet root(cooked:number)}{@render potatoBite(cooked)}{/snippet}
{#snippet aromatic(i:number,soft=0)}
  {@const kind=i%8}
  <g transform="scale({1-.10*soft} {1-.30*soft})" opacity={1-.20*soft}>
    {#if kind===0 || kind===4}<g transform="scale(.8)">{@render onionDie()}</g>
    {:else if kind===1 || kind===6}{@render chopped(1,i)}
    {:else if kind===2}<path d="m-4.9 -1 2.4 -3.1 6.4 1.4 1 4.1 -7 1Z" fill="#69a24f" stroke="#406b3a" stroke-width="1"/><path d="m-1 -2 3.3 .8" stroke="#b3d683" stroke-width="1.1"/>
    {:else if kind===3}{@render chopped(3,i)}
    {:else if kind===5}{@render chopped(0,i)}
    {:else}{@render thymeLeaf(i)}{/if}
  </g>
{/snippet}
{#snippet sauce(water:number,rich:number)}
  <ellipse rx={83+8*water} ry={17+5*water} fill={`hsl(${40-5*rich} 65% ${40+10*water-5*rich}%)`} stroke="#ae7730" stroke-width="1.1"/>
  <path d="M-71 -4 q8 -5 22 -6 M14 13 q14 .2 29 -3 m14 -16 8 2" fill="none" stroke="#e9b64e" stroke-width="1.5" opacity=".8"/>
{/snippet}
{#snippet finishedBites(rx:number,ry:number)}
  {#each meat as v,i (v)}<g transform="translate({v[0]*rx} {v[1]*ry}) rotate({(i%4-1.5)*9}) scale({.90*rx})">{@render chicken(1,1)}</g>{/each}
  {#each spuds as v,i (v)}<g transform="translate({v[0]*rx} {v[1]*ry}) rotate({(i%3-1)*13}) scale({.81*rx})">{@render root(1)}</g>{/each}
  {#each herbs as s (s.i)}{#if s.i%3===0}<g transform="translate({76*rx*s.x} {15*ry*s.y}) rotate({s.angle}) scale({.6*rx})">{@render aromatic(s.i,1)}</g>{/if}{/each}
{/snippet}
