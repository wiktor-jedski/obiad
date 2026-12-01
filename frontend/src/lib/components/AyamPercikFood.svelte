<svelte:options namespace="svg" />
<script module lang="ts">
  import { thigh } from './PolloEnSalsaFood.svelte';
  import { tin } from './CheeseBurekFood.svelte';
  import { bowl, ease, mix } from './ZucchiniKitchen.svelte';
  import { spice } from './LambRoganJoshFood.svelte';
  export { cayenne, paste, sauce, chicken, sheet, pad, drippings, marinatingDish, wholeSpices };
  export const portions = [
    {x:91,y:87,a:-10,k:1.04},{x:158,y:84,a:6,k:1.1},{x:221,y:87,a:-12,k:1.02},
    {x:85,y:131,a:5,k:1.10},{x:158,y:130,a:-7,k:1.31},{x:226,y:132,a:11,k:1.13},
  ];
  export const inBowl=[[-47,-15,-9],[-3,-20,11],[43,-13,-5],[-50,5,8],[-1,6,-6],[49,6,9]];
  export const spicePositions=[[-57,-1,22],[-13,-11,-35],[37,9,-5],[53,-8,17],[-31,12,-16]];
  const coating='M-19 1 Q-17 -4 -12 -5 Q-8 -10 -4 -9 Q0 -13 8 -10 Q13 -11 14 -7 Q22 -8 21 -3 Q22 1 17 2 Q17 7 11 7 Q5 11 0 8 Q-6 10 -10 6 Q-15 7 -15 4 Q-21 6 -19 1Z';
</script>

{#snippet cayenne(soft=0, open=0)}
  <g transform="scale({1-.04*soft} {1+.32*soft})" stroke-width="1.25">
    <path d="M-34 -4 Q-34 -9 -24 -8 Q-12 -7 -1 -1 Q14 7 30 1 L36 -4 Q30 8 15 10 Q0 13 -15 6 Q-27 4 -33 0Z" fill={`hsl(${6+3*soft} 60% ${32+8*soft}%)`} stroke="#753b30"/>
    <path d="M-34 -3 Q-40 -3 -42 -10 L-40 -12 Q-36 -6 -32 -7 L-29 -8 L-26 -5 -30 -5 -31 -1Z" fill="#827044" stroke="#645b37"/>
    <path d="M-29 -5 q3 -1 5 1 l3 2 3 -.5 M-12 1 q3 4 6 2 l5 4 M7 6 q3 -2 6 1 l4 -1 M23 6 l3 -2" fill="none" stroke="#d17b54" opacity={1-.75*soft}/>
    {#if open>0}<path d="M-29 -4 Q-23 -8 -9 -1 Q12 11 29 4 Q17 11 4 8 Q-9 5 -19 0 Q-25 -1 -29 -4Z" fill="#df8053" stroke="#ba6040" opacity={open}/>{/if}
  </g>
{/snippet}

{#snippet paste(cooked=0)}
  <path d="M-42 2 Q-43 -4 -36 -5 Q-34 -10 -27 -8 Q-24 -14 -16 -12 Q-10 -18 -3 -13 Q6 -17 13 -12 Q23 -14 27 -8 Q40 -10 39 -4 Q47 0 39 5 Q35 10 23 9 Q14 13 3 11 Q-6 14 -19 10 Q-34 11 -39 7Z" fill={`hsl(${22-5*cooked} 67% ${47-6*cooked}%)`} stroke="#91482e" stroke-width="1.4"/>
  <path d="M-35 -2 q7 -5 16 -4 m5 -4 q8 0 11 -2 M13 -6 q8 -1 12 3 M32 2 l3 -1 M-22 5 q12 3 19 1 m5 -5 9 2" stroke="#eb9b5b" fill="none" stroke-width="1.9"/>
  <path d="m-23 -3 2 -1 m6 7 3 1 m8 -12 3 1 m9 0 2 -1 m12 6 2 1 m-14 3 3 -1" stroke="#91472c" fill="none" stroke-width="1.55"/>
{/snippet}

{#snippet wholeSpices(turn=0)}
  {#each spicePositions as s,i (s)}
    <g transform="translate({s[0]*Math.cos(turn)-s[1]*2*Math.sin(turn)} {s[1]*Math.cos(turn)+s[0]*.22*Math.sin(turn)}) rotate({s[2]+turn*27}) scale(.78)">{@render spice(i<3?'clove':'cardamom')}</g>
  {/each}
{/snippet}
{#snippet sauce(reduced=0, withSpices=true,turn=0)}
  <g transform="translate(0 {2.1*reduced}) scale({1-.065*reduced} {1-.12*reduced})">
    <ellipse rx="94" ry="29" fill={`hsl(${24-2*reduced} 67% ${61-6*reduced}%)`} stroke="#ab6742" stroke-width="1.4"/>
    <path d="M-81 -4q11 -8 25 -10 M-60 13q12 4 26 5 M35 18q18 -1 26 -6 M60 -13l12 4" fill="none" stroke="#f3bd82" stroke-width="2.15"/>
    {#if withSpices}{@render wholeSpices(turn)}{/if}
  </g>
{/snippet}

{#snippet chicken(marinated:number,spread=0,roast=0,oil=0)}
  {@render thigh(roast,0,roast)}
  <path d={coating} fill={`hsl(${mix(22,18,roast)} 69% ${mix(54,34,roast)}%)`} stroke="#994d2d" stroke-width=".8" opacity={marinated*(.54+.43*spread)}/>
  <g opacity={marinated} fill="none" stroke-linecap="round">
    <path d="M-15 -1 q3 -3 6 -3 m8 -3 q4 -2 7 0 m3 4 6 -1 m-23 7 q4 2 7 1" stroke={roast>.65?'#e98d47':'#e8975e'} stroke-width={1+spread}/>
    <path d="M-10 -.5l1.5 -1 m12 -4 1.8 .4 m7 5 2 -.8 M2 4l1.5 -1" stroke="#89482d" stroke-width="1.2"/>
  </g>
  <g opacity={roast} fill="#603622" stroke="none"><path d="M-18 2 q3 -3 6 -2 l-4 3Z M-9 -6q4 -3 7 -2l-1 2 -5 2Z M3 -8q4 -2 7 0l-2 2 -3 -1Z M9 5q3 -4 7 -3l-1 2 -5 2Z"/></g>
  <path d="M-15 0q4 -4 8 -4 M-2 -6q3 -2 7 -1 M3 2l6 -2" fill="none" stroke="#ffce79" stroke-width="1.8" opacity={oil}/>
{/snippet}

{#snippet sheet()}
  {@render tin()}
  <path d="M62 65 H254 L277 155 H44Z" fill="#ead490" opacity=".38" stroke="none"/>
  <path d="M70 74h168 M69 94h161 M62 114h185 M60 137h179" stroke="#f2e7b5" fill="none" opacity=".64" stroke-width="1.9"/>
{/snippet}
{#snippet pad(amount:number)}
  {#if amount>0}<g transform="scale({Math.sqrt(amount)})"><path d="M-16 0q1 -6 15 -7q12 -1 17 4q6 5 -7 8q-8 3 -19 0q-8 -1 -6 -5Z" fill="#c27344" stroke="#a65e3b" stroke-width="1.1"/><path d="M-10 -2q7 -4 14 -3" fill="none" stroke="#e9a468" stroke-width="1.55"/></g>{/if}
{/snippet}
{#snippet drippings(amount:number)}
  <g opacity={amount} stroke="#aa7b42" stroke-width="1" fill="#d5a150">
    <path d="M48 143q3 -5 18 -4q8 -1 14 2q-2 4 -13 5q-17 1 -19 -3Z M186 112q8 -5 15 -3q3 3 -7 5q-13 3 -8 -2Z M228 146q9 -5 21 -2q5 3 -5 6q-13 2 -16 -1Z"/>
    <path d="M54 142q6 -2 13 -1 M231 146q5 -2 10 -2" fill="none" stroke="#fbe3a5" stroke-width="1.6"/>
  </g>
{/snippet}

<!-- Bowl rim at the origin. Its wide ceramic body and the six thighs fit the refrigerator's middle shelf. -->
{#snippet marinatingDish(amount:number)}
  <g transform="scale(1.34 1.04)">{@render bowl()}</g>
  {#if amount>0}<g transform="scale({.91*Math.sqrt(amount)} {.49*Math.sqrt(amount)})">{@render sauce(1,false)}</g>{/if}
{/snippet}
