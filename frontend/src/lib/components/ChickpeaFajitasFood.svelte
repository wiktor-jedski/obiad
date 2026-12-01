<svelte:options namespace="svg" />
<script module lang="ts">
  import { pea } from './ChickenCouscousFood.svelte';
  import { tortilla } from './ChickenTortillaFood.svelte';
  import { crescent } from './TunaNicoiseFood.svelte';
  import { bite } from './MangoTropicalSalsaBowl.svelte';
  import { sites } from './MejadraKitchen.svelte';
  export { chickpea, bread, salsaBit, flesh, skin, stone, guacamole, cream };
  export const beans=sites(39);
  export const salad=sites(23);
  const char=[[-40,-9,-31,13],[-24,-18,-9,21],[-7,-23,10,23],[10,-20,26,18],[28,-15,38,10]];
</script>

{#snippet chickpea(oil:number,spice:number,brown:number)}
  <g style:filter={`sepia(${.20*spice+.33*brown}) saturate(${1+.67*spice+.6*brown}) brightness(${1-.12*spice-.22*brown})`}>{@render pea()}</g>
  <path d="M-3.1 -2.2q.8-1 2.2-1" fill="none" stroke="#fff1aa" stroke-width="1" opacity={oil*(1-.82*brown)}/>
  <g fill="#aa482a" stroke="none" opacity={spice}><circle cx="1.7" cy="1.2" r=".92"/><circle cx="-2.6" cy=".1" r=".7"/><circle cx="1.3" cy="-2.1" r=".55"/></g>
  <path d="m-3.3 .8 1.4 1.4 1.7 .3 m2.3-5-.8.6" fill="none" stroke="#794323" stroke-width="1.3" opacity={brown}/>
{/snippet}
{#snippet bread(i:number,browned:number)}
  {@render tortilla(i)}
  <g fill="none" stroke-linecap="round" opacity={browned}>
    {#each char as c,j (c)}<path d="M{c[0]} {c[1]} Q{(c[0]+c[2])/2-1} {i%2-1} {c[2]} {c[3]}" stroke="#88502f" stroke-width={2.2+j%2*.6} stroke-dasharray={j%2?'9 1.5 15 1 11':'17 1 7 1.3 14'}/>{/each}
  </g>
{/snippet}
{#snippet salsaBit(i:number)}
  {#if i%3===0}<g transform="scale(.60 .57)">{@render crescent()}</g>{:else}{@render bite('tomato',i)}{/if}
{/snippet}
{#snippet skin()}
  <path d="M-6 -25 Q2 -34 11 -23 Q15 -17 14 -11 C16 -1 28 8 21 22 C17 34 -5 37 -17 28 C-28 20 -25 6 -19 -4 Q-14 -14 -6 -25Z" fill="#526842" stroke="#394d39" stroke-width="2"/>
  <path d="M-4 -23 Q2 -30 8 -23 Q12 -18 12 -9 C15 3 24 11 18 21 Q10 34 -9 28 Q-23 23 -20 11 Q-19 1 -12 -9Z" fill="#a6b75f" stroke="#7c9255" stroke-width="1.6"/>
  <path d="M-14 16 Q-7 25 4 25 Q10 25 14 20 M-8 -14 l4 -6" fill="none" stroke="#d5d69a" stroke-width="1.7"/>
{/snippet}
{#snippet flesh()}
  <path d="M-4 -23 Q2 -30 8 -23 Q12 -18 12 -9 C15 3 24 11 18 21 Q10 34 -9 28 Q-23 23 -20 11 Q-19 1 -12 -9Z" fill="#cedc7c" stroke="#88a052" stroke-width="1.3"/>
  <path d="M-13 9 C-14 2 -7 -4 1 -4 Q15 -4 15 10 Q16 22 4 23 Q-10 24 -13 14Z" fill="#b2be64" stroke="#99a858" stroke-width="1.3"/>
  <path d="M-10 15 Q-6 21 1 20 M-6 -14 l5 -7" fill="none" stroke="#ecedae" stroke-width="1.7"/>
{/snippet}
{#snippet stone()}
  <path d="M-13 14 Q-16 5 -10 -3 Q-4 -10 3 -8 Q13 -6 15 6 Q17 17 7 21 Q-5 25 -13 14Z" fill="#946039" stroke="#65402b" stroke-width="1.6"/>
  <path d="M-9 5 Q-8 -1 -3 -3 M-9 9 l.6 2" fill="none" stroke="#c89059" stroke-width="2.2"/>
{/snippet}
{#snippet guacamole()}
  <path d="M-27 4 Q-31 -.5 -25 -5 Q-25 -9 -17 -8 Q-14 -15 -8 -11 Q-2 -18 3 -12 Q13 -15 15 -8 Q23 -9 23 -4 Q33 -2 27 5 Q19 12 9 10 Q1 14 -8 10 Q-22 12 -27 4Z" fill="#aac668" stroke="#798e48" stroke-width="1.3"/>
  <path d="m-21 -.5 5 -6 6 2 -3 5Z m20 -6 4 -4 7 2 -3 4Z m9 11 4 -6 6 2 -4 5Z" fill="#d5de89" stroke="#9db75d" stroke-width=".9"/>
  <path d="M-10 3 q5 -2 8 -1 m-3 5 7 -2" fill="none" stroke="#829e51" stroke-width="1.3"/>
{/snippet}
{#snippet cream(amount:number)}
  <ellipse rx="63" ry="13" fill={`hsl(${42-26*amount} ${57+12*amount}% ${93-21*amount}%)`} stroke={amount>.6?'#bd7861':'#c6bca2'} stroke-width="1.2"/>
  <path d="M-47 0 Q-38 -8 -10 -7 Q15 -8 23 -2 Q27 3 6 4 M-27 6q14 3 22 2" fill="none" stroke={amount>.6?'#f3c1a6':'#fffdf4'} stroke-width="2.8"/>
{/snippet}
