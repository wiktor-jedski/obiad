<svelte:options namespace="svg" />

<script module lang="ts">
  import { floret } from './TofuStirFryFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  import { ring } from './PorkGyozaFood.svelte';
  export { crown, head, riced, dough, patty };
  export const stems = [-1,0,1];
  export const potSites = [[-32,-3,8],[0,-7,-6],[32,-2,-12],[-22,6,-14],[4,4,12],[29,7,18]];
  export const florets = [[-38,-1,-31],[3,-12,8],[35,0,27],[-15,5,-12],[21,8,19],[-5,12,16]];
  const threads = sites(84);
  const flecks = sites(20);
  const crust = sites(19);
</script>

{#snippet crown(green:boolean)}
  {#if green}{@render floret()}
  {:else}
    <path d="M-5 14 Q-4 5 -11 0 L-11 -7 L-5 -7 L-2 -2 L-2 -10 H4 V-3 L10 -9 L13 -5 Q6 3 4 9 L4 14Z" fill="#d5d9a1" stroke="#959c71" stroke-width="1.4"/>
    <path d="M-17 -5 Q-21 -10 -16 -14 Q-16 -20 -10 -20 Q-7 -26 -1 -22 Q4 -27 9 -21 Q15 -22 15 -17 Q22 -14 18 -9 Q20 -4 13 -4 Q9 1 4 -3 Q-2 2 -6 -2 Q-13 1 -13 -4Z" fill="#f2e7c7" stroke="#a99c77" stroke-width="1.6"/>
    <path d="M-15 -11 q2 -5 6 -3 q4 -4 7 0 m-4 -5 q3 -4 6 -1 m4 5 q4 -4 7 0 M-5 -6 q3 -3 6 -1" fill="none" stroke="#cfbe99" stroke-width="2"/>
    <path d="M-12 -16 q2 -3 5 -2 m7 -2 q3 -2 5 0" fill="none" stroke="#fff8e4" stroke-width="2.3"/>
  {/if}
{/snippet}

{#snippet head(green:boolean, left=0, right=0)}
  <!-- The outer florets meet the central stalk at their stem ends, not through their crowns. -->
  <g transform="translate(0 {15*right})">
    <path d="M-6 17 Q-6 12 -12 9 L-10 4 Q-6 6 -4 6 L-4 -3 H4 V6 Q6 6 10 4 L12 9 Q6 12 6 17 Q0 20 -6 17Z" fill={green?'#aac682':'#d6d9aa'} stroke={green?'#648552':'#969e73'} stroke-width="1.5"/>
    <g transform="translate(0 -5) scale(.96)">{@render crown(green)}</g>
  </g>
  {#each [-1,1] as side (side)}
    {@const split=side<0?left:right}
    <g transform="translate({side*(18+19*split)} {-2-5*split}) rotate({side*(39-48*split)}) scale(.87)">{@render crown(green)}</g>
  {/each}
{/snippet}

{#snippet riced(amount=1)}
  {#if amount>0}
    <g transform="scale({Math.sqrt(amount)} {Math.sqrt(amount)})">
      <path d="M-57 4 Q-60 -3 -46 -7 Q-36 -16 -18 -14 Q0 -27 22 -16 Q44 -15 48 -7 Q65 1 55 7 Q19 21 -34 13 Q-51 13 -57 4Z" fill="#ebcc8e" stroke="#ad915e" stroke-width="1.5"/>
      {#each threads as s (s.i)}
        <path d="M-4 1 q2 -4 5 -2 t4 -.8" transform="translate({53*s.x} {15*s.y-4*(1-s.x*s.x)}) rotate({s.angle})" fill="none" stroke={s.i%3===0?'#d7b87b':s.i%3===1?'#fff0bd':'#f5df9f'} stroke-width="2.3"/>
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet dough(blend:number, kneaded=0, greens=0)}
  {#if blend<1}<g opacity={1-blend}>{@render riced()}</g>{/if}
  {#if blend>0}
    <g opacity={blend}>
      <path d="M-57 4 Q-60 -4 -49 -8 Q-40 -17 -28 -14 Q-13 -23 2 -20 Q21 -24 34 -15 Q48 -15 52 -7 Q65 -1 56 7 Q33 20 1 15 Q-29 20 -48 12 Q-59 13 -57 4Z" fill={`hsl(${44+2*kneaded} 66% ${72+6*kneaded}%)`} stroke="#ab905e" stroke-width="1.6"/>
      <path d="M-46 2 q8 -8 19 -8 m8 -5 q12 -6 23 -4 m9 19 q12 -5 26 -6" stroke="#f9e9b6" stroke-width="2.8" fill="none"/>
      {#each flecks as s (s.i)}
        <g transform="translate({50*s.x} {14*s.y-2}) rotate({s.angle}) scale({.55-.18*kneaded})">{@render ring(s.i)}</g>
        {#if kneaded>0}<path d="M{45*s.x+1} {12*s.y+1} l1 -.5" stroke={s.i%2?'#a47946':'#675636'} stroke-width="1.1" opacity={kneaded}/>{/if}
      {/each}
      {#if greens>0}{#each florets as f,i (f)}<g transform="translate({f[0]} {f[1]-3}) rotate({f[2]}) scale(.39 .33)" opacity={greens}>{@render crown(i>2)}</g>{/each}{/if}
    </g>
  {/if}
{/snippet}

{#snippet patty(shape:number, gold=0, side=0)}
  <g transform="scale({mix(.62,1,shape)} {mix(1.37,1,shape)})">
    <path d="M-23 -1 Q-24 -8 -15 -10 Q-7 -14 0 -12 Q13 -15 21 -8 Q27 -6 26 1 L25 5 Q20 13 3 14 Q-16 15 -23 7Z" fill={`hsl(${46-15*gold} 49% ${60-19*gold}%)`} stroke="#927645" stroke-width="1.5"/>
    <path d="M-24 -2 Q-24 -9 -15 -11 Q-7 -15 1 -13 Q14 -15 21 -9 Q28 -5 25 1 Q25 8 12 9 Q0 14 -14 9 Q-24 8 -24 -2Z" fill={`hsl(${47-10*gold} ${60+12*gold}% ${79-25*gold}%)`} stroke={gold>.45?'#a27138':'#a98e60'} stroke-width="1.3"/>
    <g transform="scale({side?-1:1} 1)">
      {#each crust as s (s.i)}
        <path d={s.i%3===0?'M-3 .8 q-1 -3 1 -3 q2 -2 3 .3 l1 1.8Z':'M-2 .4 q.1 -2 2 -2 l2 1 -1 1.5Z'} transform="translate({20*s.x} {9*s.y-1}) rotate({s.angle})" fill={s.i%3===0?'#709350':s.i%3===1?'#f2e4b7':'#9eac6a'} stroke="none"/>
        {#if gold>0}<path d="M-3 1 q-1 -2 2 -2.7 l3 .8 -.7 1.8Z" transform="translate({-21*s.x} {8*s.y-1}) rotate({s.angle})" fill={s.i%2?'#ae6f2c':'#bd7f32'} stroke="none" opacity={gold}/>{/if}
      {/each}
    </g>
    <path d="M-18 0 q2 -4 8 -5 m15 11 8 -2" fill="none" stroke={gold>.5?'#f0c77b':'#fdf0c6'} stroke-width="1.8"/>
  </g>
{/snippet}
