<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  export { strand, ragout, ball, coatingDish, linedPlate };
  import { bowl } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  const crumbs = sites(31), flecks = sites(43), specks = sites(15);
  export const four = [[-18,-7],[12,-9],[-8,10],[22,9]];
  const crust = 'M-13 1 Q-14 -3 -12 -6 L-11 -8 -9 -9 Q-7 -13 -3 -12 L-1 -13 2 -12 Q6 -13 9 -9 L11 -8 11 -6 Q15 -3 13 1 L13 4 11 6 Q10 9 7 10 L5 12 3 12 Q0 14 -3 12 L-6 12 -8 10 Q-12 9 -12 5 L-14 3Z';
</script>

{#snippet strand(i:number)}
  <path d="M-12 2 Q-6 1 -2 -1 Q4 -4 11 -3 L14 -4 Q12 -2 9 -1 Q2 -1 -2 2 Q-8 4 -14 3Z" fill={['#906447','#af7a54','#a16e50'][i%3]} stroke="#71503d" stroke-width=".65"/>
  <path d="M-8 2 Q-3 1 1 -1 T10 -2" fill="none" stroke="#d7ac81" stroke-width=".85"/>
{/snippet}

<!-- Normalized batch, centred under the spoon. The furrows persist in the finished ragout. -->
{#snippet ragout(blend:number, thick:number, angle=0)}
  <path d="M-76 2 Q-80 -5 -64 -10 Q-51 -17 -33 -14 Q-11 -22 5 -16 Q23 -20 40 -14 Q60 -17 70 -8 Q82 -4 79 2 Q77 11 55 12 Q31 20 9 15 Q-9 22 -32 15 Q-51 17 -61 11 Q-76 10 -76 2Z" fill={`hsl(${34-5*blend} ${48-11*blend}% ${73-13*blend-5*thick}%)`} stroke="#9c744e" stroke-width="1.3"/>
  {#if blend>0}<g opacity={blend}>
    {#each flecks as s (s.i)}
      {@const x=69*(s.x*Math.cos(angle)-s.y*Math.sin(angle))}
      {@const y=13*(s.x*Math.sin(angle)+s.y*Math.cos(angle))}
      <g transform="translate({x} {y}) rotate({s.angle})">
        {#if s.i%5<3}<g transform="scale(.59)">{@render strand(s.i)}</g>
        {:else if s.i%5===3}<path d="M-3 -1 l3 -1.6 2 2.5 -4 1.4Z" fill="#5d7846" stroke="none"/>
        {:else}<path d="M-2 -2 l3 -.4 1 2.6 -3.2 1Z" fill="#e6d5aa" stroke="none"/>{/if}
      </g>
    {/each}
  </g>{/if}
  <path d="M-63 2 q13 -9 33 -8 m17 15 q14 2 30 -2 m7 -12 q15 -4 27 1" fill="none" stroke="#efd29d" stroke-width={1+1.6*thick}/>
{/snippet}

<!-- The same ball goes from ragout to flour, egg, crumb and finally browned crumb. -->
{#snippet ball(stage:number, gold=0, seed=0)}
  {#if stage===3}
    <path d={crust} fill={`hsl(${38-9*gold} ${55+13*gold}% ${68-20*gold}%)`} stroke={`hsl(${33-6*gold} 49% ${44-12*gold}%)`} stroke-width="1.35"/>
    {#each crumbs as s (s.i)}
      <path d="M-1.6 -.4 l1 -1.2 2.1 .7 -.6 1.5 -2 .1Z" transform="translate({11.7*s.x} {11.6*s.y}) rotate({s.angle+seed*23})" fill={`hsl(${(s.i%3?43:32)-8*gold} ${55+12*gold}% ${(s.i%3?82:54)-18*gold}%)`} stroke="none"/>
    {/each}
  {:else}
    <path d="M-12 3 Q-15 -4 -9 -9 Q-5 -14 2 -12 Q10 -12 13 -4 Q16 3 10 9 Q5 14 -3 12 Q-10 12 -12 3Z" fill={['#b28b64','#e8dec7','#e7b553'][stage]} stroke={['#79583e','#b3a68a','#b28b40'][stage]} stroke-width="1.35"/>
    <path d="M-9 5 Q-3 12 5 9 Q9 8 11 4" fill="none" stroke={['#95704f','#d3c7ac','#d1a044'][stage]} stroke-width="2"/>
    {#if stage===0}
      {#each specks as s (s.i)}<g transform="translate({10.3*s.x} {10*s.y}) rotate({s.angle+seed*17})">{#if s.i%4<2}<g transform="scale(.30)">{@render strand(s.i)}</g>{:else}<path d="M-1.6 -.6 l2.6 -.6 -.4 2 -2.1 .1Z" fill={s.i%4===2?'#587549':'#e9d7af'} stroke="none"/>{/if}</g>{/each}
    {:else if stage===1}
      <path d="M-9 -4q1 -3 4 -4m3 2 1 -1m6 11 2 -2m-11 0 2 1" stroke="#fff8e4" stroke-width="2.1" fill="none"/>
    {:else}<path d="M-9 -3q2 -5 7 -5m-8 8 .1 1" fill="none" stroke="#ffeb9a" stroke-width="2.5"/>{/if}
  {/if}
{/snippet}

{#snippet coatingDish(stage:number)}
  <g transform="scale(.91 .64)">{@render bowl()}</g>
  <ellipse rx="57" ry="10" fill={['','#f0e5c9','#e9bb55','#cfa475'][stage]} stroke={['','#d0bea1','#c29843','#b18959'][stage]} stroke-width="1.1"/>
  {#if stage===3}
    {#each flecks as s (s.i)}<path d="M-2 -1 l2.7 -.6 1.2 1.4 -2.7 .6Z" transform="translate({53*s.x} {8.4*s.y}) rotate({s.angle})" fill={s.i%3?'#ebc48d':'#ac8555'} stroke="none"/>{/each}
  {:else}<path d={stage===1?'M-42 0q9 -5 18 -4m7 -1 9 -1m21 10q8 0 15 -2':'M-43 0 q10 6 22 5 M17 -6 q12 0 21 3'} fill="none" stroke={stage===1?'#fff8e6':'#fff0aa'} stroke-width="2.2"/>{/if}
{/snippet}

{#snippet linedPlate()}
  {@render plate()}
  <path d="M-75 0 L-53 -17 56 -16 74 9 47 17 -61 13Z" fill="#f7edda" stroke="#bdb19a" stroke-width="1.1"/>
  <path d="M-60 9 l4 -4 m-2 6 5 -4 M50 -13l6 5" fill="none" stroke="#d6c6ab" stroke-width="1.4"/>
{/snippet}
