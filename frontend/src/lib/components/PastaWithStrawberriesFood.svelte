<svelte:options namespace="svg" />

<script module lang="ts">
  import { jug } from './AjiFood.svelte';
  export { definitions, berry, cap, flesh, piece, sauceJug };
  export const pink = '#ed99ad';
  export const centers = [-7.5, 2, 15];
  export const onSaucer = [[-25,-8], [0,-9], [24,-7], [-22,9], [1,9], [24,10]];
  const seeds = [[-12,-9,-18],[-6,-11,-13],[1,-9,-23],[8,-6,-32],[-15,-4,8],[-8,-4,0],[0,-3,-12],[14,-2,-32],[-14,3,14],[-7,3,14],[1,4,10],[9,3,-4],[-10,9,24],[-3,10,26],[4,8,19]];
</script>

{#snippet definitions(id:string)}
  <defs>
    <g id="{id}-fruit" stroke="#9b393e" stroke-width="1.45">
      <path d="M-11 -13 C-3 -17 9 -10 19 -3 Q26 1 17 6 C7 12 -2 17 -11 13 Q-20 11 -19 2 Q-20 -10 -11 -13Z" fill="#d84b51" />
      <path d="M-17 5 Q-11 13 0 10 Q10 8 20 1 Q21 4 15 7 Q0 18 -11 12 Q-17 10 -17 5Z" fill="#bc3947" stroke="none" />
      <path d="M-13 -8 Q-9 -13 -3 -12" fill="none" stroke="#f69783" stroke-width="2.6" />
      {#each seeds as s (s)}<ellipse cx={s[0]} cy={s[1]} rx="1.5" ry=".8" transform="rotate({s[2]} {s[0]} {s[1]})" fill="#ffe3a2" stroke="#a74b43" stroke-width=".46" />{/each}
    </g>
    <g id="{id}-leaves" stroke="#425e3a" stroke-width="1.25">
      <path d="M-17 0 Q-25 -5 -25 -11 Q-19 -8 -17 -5 Q-19 -14 -15 -17 Q-13 -10 -14 -6 L-9 -12 Q-9 -6 -14 -1 Q-9 2 -10 8 L-16 4 Q-14 10 -19 14 L-20 4 Q-25 7 -29 5 Q-26 1 -17 0Z" fill="#629449" />
      <path d="M-17 1 q-6 -1 -10 -5" fill="none" stroke="#466b3b" stroke-width="2.7" />
    </g>
    {#each [[-25,-12],[-12,24],[-12,7],[-12,-3],[-3,7],[7,24]] as range,i (range)}
      <clipPath id="{id}-slice-{i}"><rect x={range[0]} y="-22" width={range[1]-range[0]} height="44" /></clipPath>
    {/each}
    <clipPath id="{id}-inside"><path d="M-37 -43 L27 -42 L20 31 Q5 37 -17 33 L-28 -32Z" /></clipPath>
  </defs>
{/snippet}

{#snippet face(x:number, radius:number, open=1)}
  {#if open>0}
    <g transform="translate({x} 0) scale({open} 1)">
      <ellipse rx="3.6" ry={radius} fill="#f58382" stroke="#b94c55" stroke-width=".9" />
      <path d="M.6 {-radius+.9} Q-2 {-radius*.41} -1.7 0 Q-2 {radius*.38} .5 {radius-1} Q2 {radius*.36} 1.8 0 Q2 {-radius*.29} .6 {-radius+.9}Z" fill="#ffd2b8" stroke="none" />
      <path d="m-1.6 -2 1.5 2.5 2.2 -1.5 m-3.5 5.2 1.1 -1.2" fill="none" stroke="#e7877c" stroke-width=".72" />
    </g>
  {/if}
{/snippet}

{#snippet berry(id:string)}<use href="#{id}-fruit" /><use href="#{id}-leaves" />{/snippet}
{#snippet cap(id:string)}<use href="#{id}-fruit" clip-path="url(#{id}-slice-0)" /><use href="#{id}-leaves" />{/snippet}
{#snippet flesh(id:string, shortened=false, open=1)}
  <use href="#{id}-fruit" clip-path="url(#{id}-slice-{shortened?2:1})" />{@render face(-12,12.7,open)}
  {#if shortened}{@render face(7,9.7,.64)}{/if}
{/snippet}
{#snippet piece(id:string, index:number, open=1)}
  <g transform="translate({-centers[index]} 0)">
    <use href="#{id}-fruit" clip-path="url(#{id}-slice-{3+index})" />
    {@render face([-12,-3,7][index],[12.7,13.2,9.7][index],index===0 ? 1 : open)}
    {#if index===0}{@render face(-3,13.2,open*.63)}{/if}
  </g>
{/snippet}

<!-- The liquid surface stays level in world space while the jug rotates around its spout. -->
{#snippet sauceJug(id:string, height:number, slope:number, color:string)}
  {@render jug(0,0,0)}
  {#if height<32.99}<g clip-path="url(#{id}-inside)">
    <path d="M-50 {height-50*slope} L42 {height+42*slope} V600 H-50Z" fill={color} stroke="none" />
    <path d="M-50 {height-50*slope} L42 {height+42*slope}" stroke="#fad3d8" stroke-width="2.6" />
  </g>{/if}
  <path d="M-25 -28l4 26m36 -19h7m-8 9h6m-7 9h6m-7 9h6" fill="none" stroke="#fff7e8" stroke-width="1.35" opacity=".77" />
{/snippet}
