<svelte:options namespace="svg" />
<script module lang="ts">
  import { bay, lid } from './OssobucoFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { eggBit } from './MushroomCroquetteFood.svelte';
  import { herbs } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  export { pod, spice, riceLid, skin, flesh, flake, morsel, portion };
  // Relative to the centre of the rice pan. Kept in place between the boil and uncovering.
  export const spices = [[-46,-6,-12],[49,3,16],[2,-9,-8],[-41,10,9],[26,10,-10],[61,-7,14]];
  export const bits = sites(28), parsley = sites(26);
  export const fleshOutline = 'M-72 -2 Q-56 -4 -39 -12 Q-31 -16 -24 -16 Q1 -26 24 -19 Q41 -22 60 -15 Q77 -10 73 0 Q72 10 54 13 Q40 17 24 15 Q-2 17 -24 11 Q-43 9 -58 5 Q-72 5 -72 -2Z';
</script>

{#snippet pod(open:number)}
  <!-- Two ridged valves meet along one seam; the dry seeds live inside it. -->
  <g transform="translate(0 {-3.8*open}) rotate({-5*open})">
    <path d="M-15 0 Q-10 -7 -1 -7 Q7 -7 13 -2 l3 2 -4 1 Q-2 -1 -14 1Z" fill="#9da45d" stroke="#656a3f" stroke-width="1.15"/>
    <path d="M-11 -1 Q-1 -8 10 -2 M-9 -1 Q0 -5 8 -2" fill="none" stroke="#cccb8c" stroke-width="1.05"/>
  </g>
  <g transform="translate(0 {3.8*open}) rotate({3.5*open})">
    <path d="M-15 .5 Q-4 -1 13 -.2 L15 1 Q5 8 -4 6 Q-9 5 -15 .5Z" fill="#aeb46e" stroke="#656a3f" stroke-width="1.15"/>
    <path d="M-10 2 Q-1 6 9 2" fill="none" stroke="#d7d59b" stroke-width="1.25"/>
    {#if open>0}<g opacity={open}><path d="M-11 0 Q-4 -3 9 -.5 Q5 4 -4 3Z" fill="#ded2a0" stroke="#8c8456" stroke-width=".8"/>
      {#each [-6,-2,2,6] as x,i (x)}<ellipse cx={x} cy={i%2?.2:1} rx="1.75" ry="1.28" fill="#503c2f" stroke="none"/>{/each}</g>{/if}
  </g>
{/snippet}
{#snippet spice(i:number)}
  {#if i<2}{@render bay()}
  {:else if i===2}
    <path d="M-18 -3.1 Q-17 -5 -14 -5 L18 -1.6 Q20 0 18 3.8 L-15 1.4Z" fill="#a16a43" stroke="#71472e" stroke-width="1.1"/>
    <path d="M-15 -2.7 L14 .4" fill="none" stroke="#d09a67" stroke-width="1.3"/><ellipse cx="17.4" cy="1.2" rx="2" ry="2.9" fill="#75492f" stroke="#d09666" stroke-width=".85"/>
  {:else}<g transform="scale(.57)">{@render pod(1)}</g>{/if}
{/snippet}
{#snippet riceLid(seat:number)}
  <g transform="translate({105+55*seat} {52+41*seat}) rotate({-5*(1-seat)}) scale({.72+.30*seat} {.95+.46*seat})">{@render lid()}</g>
{/snippet}
{#snippet skin()}
  <g transform="translate(0 3.2)"><path d={fleshOutline} fill="#90958a" stroke="#626c68" stroke-width="1.5"/>
    <path d="M-68 0Q-26 -9 5 -9T69 -6" stroke="#515b56" stroke-width="2.2" fill="none"/>
    <path d="m-45 -3 3 -2m9 6 3 -2m13 -10 3 -1m7 17 3 -2m10 -14 3 -2m6 11 3 -2m6 -17 3 -2m8 17 3 -2m5 -8 3 -2" stroke="#bac0af" stroke-width="1.7" fill="none"/>
  </g>
{/snippet}
{#snippet flesh(cooked:number)}
  <path d={fleshOutline} fill="#cbbb9e" stroke="#95866f" stroke-width="1.5"/>
  <path d={fleshOutline} fill="#fff8e6" stroke="#b1a38b" stroke-width="1.5" opacity={cooked}/>
  {#each [-48,-30,-12,7,26,45,61] as x,i (x)}
    <path d="M{x+3} {i===0?-4:-11} q-3 4 -8 7 q4 1 8 5" fill="none" stroke="#b4a58c" stroke-width="1.25" opacity={.45+.50*cooked}/>
  {/each}
{/snippet}
{#snippet flake(i:number)}
  <g transform="rotate({(i%3-1)*9})"><path d="M-9 1Q-6 -2 -5 -5L-1 -4l5 -3 4 2Q6 -1 3 2L8 3 4 6 -1 5 -4 6Z" fill={i%2?'#f6edd6':'#fff6df'} stroke="#b6a58d" stroke-width="1"/>
  <path d="M-6 2Q-2 2 3 -3m-4 7 4 -2" stroke="#d6c6ab" stroke-width="1.1" fill="none"/></g>
{/snippet}
{#snippet morsel(i:number)}{#if i%3===1}<g transform="scale(1.1)">{@render eggBit(i%5)}</g>{:else}{@render flake(i)}{/if}{/snippet}
{#snippet portion(green:number, wave=0)}
  {@render riceMound(81,25,1,1,wave)}
  {#each bits as b (b.i)}<g transform="translate({74*b.x+2*wave*Math.sin(b.i)} {18*b.y-3+wave*Math.cos(b.i)}) rotate({b.angle}) scale(.83)">{@render morsel(b.i)}</g>{/each}
  {#each parsley as s (s.i)}{#if s.i<green*parsley.length}<g transform="translate({70*s.y} {17*s.x-4}) scale(.68)">{@render herbs(s.i)}</g>{/if}{/each}
{/snippet}
