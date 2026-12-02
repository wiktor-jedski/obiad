<svelte:options namespace="svg" />
<script module lang="ts">
  import PadThaiBite from './PadThaiBite.svelte';
  import { mint } from './PotatoSaladFood.svelte';
  import { ease, bowl } from './ZucchiniKitchen.svelte';
  import { chilliSlice } from './SteakVietnameseNoodleSaladFood.svelte';
  export { ingredient, load, parcel, sprig, dip };
  export const kinds=[0,1,2,3,4,5,6];
  export const chillies=Array.from({length:11},(_,i)=>({i,x:.85*Math.sqrt((i+.5)/11)*Math.cos(i*2.4),y:.85*Math.sqrt((i+.5)/11)*Math.sin(i*2.4)}));
  const lengths=[-25,-8,9,24];
</script>

<!-- Each group is also the portion placed on the fresh wrapper. -->
{#snippet ingredient(k:number)}
  {#if k===0}
    {#each [-4,0,4] as dy,row (dy)}{#each lengths as x,i (x)}
      <g transform="translate({x+(row%2?2:-2)} {dy+(i%2?1:-1)}) rotate({(row+i)%3*8-7})" fill="none"><path d="M-7 0q3 -4 6 -1t8 -1" stroke="#bba889" stroke-width="3.4"/><path d="M-7 0q3 -4 6 -1t8 -1" stroke="#fff4d8" stroke-width="1.9"/></g>
    {/each}{/each}
  {:else if k===1}
    {#each [-20,0,21,-12,13] as x,i (x)}<g transform="translate({x} {(i%3-1)*3.1}) rotate({(i%3-1)*14})">
      <path d="M-15 2l6 -3 2 -2 6 1 5 -2 11 .2 -6 3 -6 .6 -5 3 -6 -.4Z" fill="#e9c9a5" stroke="#af8f72" stroke-width=".95"/><path d="m-9 1 11 -2 7 -2" fill="none" stroke="#fff0cc" stroke-width="1"/>
    </g>{/each}
  {:else if k===2 || k===4}
    {#each [-3,1,4] as y,i (y)}<g transform="translate({(i-1)*4} {y}) rotate({(i-1)*5})"><path d={k===2?'M-28 1Q-9 -2 26 -2l1 2Q2 1 -28 3Z':'M-29 -2Q-10 3 6 1q14 -1 23 -6l-2 4Q6 10 -16 3l-13 -2Z'} fill={k===2?'#f0a750':'#db6245'} stroke={k===2?'#c88038':'#a24636'} stroke-width=".9"/></g>{/each}
  {:else if k===3}
    {#each lengths as x,i (x)}{#each [-2,2] as dy (dy)}<path d="M-10 1q4 -4 9 -1t10 -1" transform="translate({x+dy} {dy+i%2}) rotate({(i-2)*6})" stroke={dy<0?'#87a766':'#b8cd8e'} stroke-width="2.3" fill="none"/>{/each}{/each}
  {:else}
    {#each [-20,0,21] as x,i (x)}<g transform="translate({x} {(i%2-0.5)*3}) rotate({(i-1)*15}) scale({k===5?.96:.44})">{#if k===5}<PadThaiBite kind="coriander"/>{:else}{@render mint()}{/if}</g>{/each}
  {/if}
{/snippet}
{#snippet load()}
  {#each kinds as k (k)}<g transform="translate(0 {[-1,3,-4,-1,1,4,-4][k]})">{@render ingredient(k)}</g>{/each}
{/snippet}
{#snippet parcel(weave:string)}
  <path d="M-42 -5Q-42 -11 -35 -12Q-15 -15 7 -13L33 -12Q41 -12 43 -5L43 5Q42 11 35 12Q10 14 -14 12L-34 11Q-41 10 -42 5Z" fill="#f1efd5" stroke="#94a183" stroke-width="1.6"/>
  <g opacity=".77" transform="scale(1.02 .95)">{@render load()}</g>
  <path d="M-42 -5Q-42 -11 -35 -12Q-15 -15 7 -13L33 -12Q41 -12 43 -5L43 5Q42 11 35 12Q10 14 -14 12L-34 11Q-41 10 -42 5Z" fill="url(#{weave}-weave)" fill-opacity=".8" stroke="none"/>
  <path d="M-40 -5Q-38 -4 -36 -1Q-34 4 -37 8M35 -10Q30 -5 33 0T34 10M-34 -8q15 -3 29 -2m5 .2 10 -.2M-36 8q18 4 41 2l28 -2" fill="none" stroke="#f9f8e5" stroke-width="2"/>
  <path d="M-36 -10q17 7 28 8q17 2 38 -7" fill="none" stroke="#a5b39a" stroke-width="1.1" opacity=".85"/>
{/snippet}
{#snippet sprig(isMint:boolean)}
  <path d="M-24 8q14 -3 28 -12l10 -5" stroke={isMint?'#518058':'#668449'} stroke-width="1.65" fill="none"/>
  {#each [-11,0,11] as x,i (x)}{#each [-1,1] as side (side)}<g transform="translate({x+3} {2-i*3.1+side*3}) rotate({side*39-19}) scale({isMint?.42:.90})">{#if isMint}{@render mint()}{:else}<PadThaiBite kind="coriander"/>{/if}</g>{/each}{/each}
{/snippet}
{#snippet dip(level=1,chilli=1,spin=0)}
  {@render bowl()}
  {#if level>0}
    <g transform="translate(0 {4*(1-level)}) scale({Math.sqrt(level)})"><ellipse rx="63" ry="13.5" fill="#b7804d" stroke="#94633d" stroke-width="1.1"/><path d="M-48 -3q11 -5 23 -4m39 16q15 -1 23 -4" stroke="#e4b780" fill="none" stroke-width="1.7"/></g>
  {/if}
  {#each chillies as c (c.i)}
    {@const arrived=ease(chilli,c.i*.043,.30+c.i*.043)}
    {#if arrived>0}<g transform="translate({(c.x*Math.cos(spin)-c.y*Math.sin(spin))*52} {(c.x*Math.sin(spin)+c.y*Math.cos(spin))*10}) rotate({c.i*31+spin*24}) scale({.75*arrived})">{@render chilliSlice(c.i)}</g>{/if}
  {/each}
{/snippet}
