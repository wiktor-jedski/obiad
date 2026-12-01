<svelte:options namespace="svg" />
<script module lang="ts">
  import { mince } from './CabbageRollFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { shred } from './CarrotPancakesFood.svelte';
  import { onionDie } from './ZucchiniKitchen.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  export { baconBit, aromatic, saucePot, raguBits, portion, ball, wedge, scissors };
  export const red='#a9442c';
  export const ivory='#fcf1d9';
  const specks=sites(39);
</script>

{#snippet baconBit(i:number,brown:number)}
  <g transform="rotate({i%3*8-8})" stroke-width="1.05">
    <path d="M-6.3 -3.2q3 -1.5 6 -.4t6 -.7l-.4 6.4q-3 .8 -6 .1t-5.7 .6Z" fill={`hsl(${9+8*brown} 54% ${71-18*brown}%)`} stroke={`hsl(${10+20*brown} 54% ${42-8*brown}%)`}/>
    <path d="M-5 -1q2.3 -1 4.4 0t5.5 -.3" stroke={`hsl(${28+9*brown} 75% ${87-17*brown}%)`} stroke-width="1.9" fill="none"/>
    {#if brown>0}<path d="M-5.3 2.8q2.5 -.9 5 -.2t5.7 -.4" stroke="#c7893b" stroke-width="1.3" fill="none" opacity={brown}/>{/if}
  </g>
{/snippet}
{#snippet aromatic(i:number,soft:number,garlic=false)}
  <g transform="scale({1-.18*soft} {1-.23*soft})">
    {#if garlic}<path d="m-3.1 -.7 2.4 -2.7 3.9 1.1 .3 3.2 -3.3 1.4 -3.3 -1.2Z" fill="#f2dfab" stroke="#ab9469" stroke-width="1"/>
    {:else if i%3===0}<g opacity={1-.24*soft}>{@render onionDie()}</g>
    {:else if i%3===1}<path d="M-4 -1.8q1 -2 3.3 -.5q1.6 1.7 3.8 -.8l1.3 3Q1 5 -3 2Z" fill={soft>.5?'#a1aa62':'#acc87c'} stroke="#7a9459" stroke-width="1"/>
    {:else}<g transform="scale(.60 .68)">{@render shred(i%40)}</g>{/if}
  </g>
{/snippet}
{#snippet raguBits()}
  {#each specks as s (s.i)}
    <g transform="translate({54*s.x} {12*s.y}) rotate({s.angle}) scale(.59 .43)">
      {#if s.i%3===0}<path d="m-6 -1 2 -4 7 1 2 4 -4 3 -6 -.4Z" fill="#d3673d" stroke="#a24630" stroke-width="1.5"/>
      {:else if s.i%8===1}{@render aromatic(s.i,1)}{:else}{@render mince(1)}{/if}
    </g>
  {/each}
{/snippet}
{#snippet saucePot(id:string)}
  {@render saucepan(id,1,red)}{@render raguBits()}
{/snippet}
{#snippet portion()}
  <g stroke-width="1.15">
    <path d="M-37 -10 L14 -19 40 -9 38 14 -11 25 -37 14Z" fill="#a84e33" stroke="#77422c"/>
    {#each [0,5.3,10.6,15.9] as offset,i (offset)}
      <g transform="translate(0 {offset})">
        <path d="M-36 -9 L-11 1 39 -9 l-.4 2.6 -49.6 10 -25.1 -10Z" fill="#f0c77b" stroke="#be9258" stroke-width=".7"/>
        <path d="M-27 -2.8l3 .8 m6 2 2 .8 m15 1.1 3 -.8 m13 -3.8 2.5 -.7 m8 -1.3 3 -.7" stroke={i%2?'#7b402a':'#d87645'} stroke-width="1.8"/>
      </g>
    {/each}
    <path d="M-37 -10q-.6 -1.5 5 -2.5l45 -8q3 -1 6 1l20 8.3q3 1 -1 3l-47 10q-3 .8 -7.5 -1Z" fill="#f1cd83" stroke="#ba8c4d"/>
    <path d="M-31 -10q4 -3 9 -2.5t9 -.5q4 -4 10 -3t10 -2q9 -1 14 2t8 3q7 2 2 5q-5 2 -9 1q-2 2 -11 2q-5 3 -12 2q-7 4 -13 1q-3 -3 -12 -3Z" fill="#f9dfa6" stroke="none"/>
    <path d="M-24 -9q3 -2 7 -.7m8 5q4 -2 7 -1 m6 -8q4 -2 8 -.4m5 5q3 -1.5 6 -1" stroke="#bd8249" stroke-width="2.5" fill="none"/>
  </g>
{/snippet}
{#snippet ball()}
  <path d="M-33 2C-35 -13 -24 -23 -9 -25q9 -3 14 0C22 -24 33 -13 34 1Q36 23 10 26Q-20 31 -31 14Z" fill="#fff9e6" stroke="#b6b29a" stroke-width="1.75"/>
  <path d="M-29 10Q-15 30 9 23Q24 21 29 11M-25 -5q2 -10 14 -14 M-4 -21q4 4 9 2" fill="none" stroke="#e1dfc8" stroke-width="2.6"/>
{/snippet}
{#snippet wedge()}
  <path d="M0 4 6 -17 54 -4 53 5 7 14Z" fill="#f1d18d" stroke="#ad864b" stroke-width="1.6"/>
  <path d="M0 4 47 -.4 54 -4 6 -17Z" fill="#f8e6ab" stroke="#cfb078" stroke-width="1.2"/>
  <path d="M1 4 6 -17 11 -16 7 6Z" fill="#d6aa59" stroke="#bd924d" stroke-width="1.15"/>
  <path d="M14 8l2.5 -.4m8 -2 1.2 .1m-2 -13 2 1m11 7 3 -.5" stroke="#c2a164" stroke-width="1.6"/>
{/snippet}

{#snippet scissors(shut:number)}
  {#each [-1,1] as side (side)}
    <g transform="rotate({side*(18-17*shut)}) scale({side} 1)">
      <path d="M-2 -3L-2 0 -1 23Q0 28 1 32L4 1 3 -8 9 -21 6 -23Z" fill={side<0?'#c3d1d1':'#9eafb1'} stroke="#57696c" stroke-width="1.3"/>
      <ellipse cx="10" cy="-27" rx="8" ry="10" fill="none" stroke={side<0?'#bb7450':'#df9f65'} stroke-width="5.1"/>
    </g>
  {/each}
  <circle r="2.4" fill="#e2e5d9" stroke="#5d6e71" stroke-width="1.2"/>
{/snippet}
