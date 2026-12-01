<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { yogurtBowl } from './ShawarmaFood.svelte';
  import { garnish, rocket } from './PotatoSaladFood.svelte';
  import { tomatoHalf } from './ChickenLiverWithChickpeasFood.svelte';

  export { beet, bulb, shred, shreds, latke, sheet, mintFlake, dip, saladPiece };
  export const strands = sites(52);
  export const flecks = sites(29);
  export const traySites = [[98,97],[158,97],[218,97],[98,125],[158,125],[218,125]];
  export const salad = sites(36).map(s => ({...s, tomato:s.i % 3 === 1}));
  const fibers = sites(16);
  const rootShape = 'M-25 -14 C-16 -29 5 -29 18 -17 Q26 -10 28 -3 Q32 3 39 5 Q46 8 49 4 Q47 12 38 10 C30 8 27 9 23 14 C9 30 -14 28 -24 17 Q-33 9 -29 -2 Q-32 -11 -25 -14Z';
  const outline = 'M-23 0 l3 -3 -1 -2 5 -1 1 -3 4 1 4 -3 3 1 5 -2 3 2 4 -1 2 3 4 -1 1 3 4 2 -1 3 2 2 -4 2 1 2 -5 1 -2 3 -5 -1 -3 2 -4 -1 -5 1 -3 -2 -5 0 -1 -3 -4 -1 1 -2 -3 -1Z';
</script>

{#snippet bulb(skin=false)}
  <path d={rootShape} fill={skin?'#79565a':'#ab3155'} stroke={skin?'#533d42':'#73213e'} stroke-width="1.8"/>
  {#if skin}
    <path d="M-23 -8q8 -11 17 -12m1 4 4 -1m-21 25q8 6 14 6m5 5q13 1 22 -6m-2 -17 5 3" fill="none" stroke="#9b7776" stroke-width="2"/>
    <path d="M-15 -13l2 1m11 -5 2 .3m6 11 2 -1m-8 22 3 -1m-16 -8 2 1m29 -8 2 1" stroke="#69484a" stroke-width="1.6"/>
  {:else}
    <path d="M-22 -8 Q-16 -19 -3 -21 M-24 -2l1 -2 M3 21 q11 -1 17 -8" fill="none" stroke="#d65b78" stroke-width="2.4"/>
    <path d="M-15 -12q7 -6 15 -7m-17 31 7 4m19 -4 4 -3" fill="none" stroke="#95304b" stroke-width="1.3"/>
  {/if}
{/snippet}
{#snippet beet(skin=false)}
  <g stroke="#6e3944" stroke-width="1.35">
    <path d="M-23 -8 Q-31 -8 -40 -18 l-4 3 Q-35 -1 -24 0Z" fill="#9c5b62"/>
    <path d="M-23 0 Q-38 0 -48 -4 l-1 5 Q-40 7 -24 7Z" fill="#a3626e"/>
    <path d="M-24 5q-8 6 -17 6l1 5q12 0 20 -7Z" fill="#945a62"/>
    <path d="M-40 -17l-3 2m-5 12 -.5 3m7.5 12 .5 3" stroke="#80965c" stroke-width="2.4"/>
  </g>
  {@render bulb(skin)}
{/snippet}
{#snippet shred(i:number)}
  <path d={i%2?'M-8 1q4 -4 8 -2t8 -2':'M-8 -1q3 3 7 0l8 -3'} fill="none" stroke={['#9b234a','#c33b60','#841d3c','#e15a78'][i%4]} stroke-width="3.2" stroke-linecap="round"/>
{/snippet}
{#snippet shreds(amount:number, stir=0, wet=0)}
  {#if stir>0 && amount>0}
    <path d="M-54 -1 Q-53 -8 -40 -9 Q-32 -16 -22 -12 Q-9 -19 2 -15 Q16 -18 25 -12 Q40 -14 48 -8 Q61 -4 54 2 Q45 8 30 7 Q15 13 -1 9 Q-19 13 -34 7 Q-50 9 -54 -1Z"
      transform="scale({Math.sqrt(amount)})" fill="#b63f60" stroke="#9e3253" stroke-width="1.2" opacity={stir}/>
  {/if}
  {#each strands as s (s.i)}
    {#if s.i<amount*strands.length}
      {@const turn = stir*2*Math.PI+s.i*.37}
      <g transform="translate({54*s.x+5*stir*Math.sin(turn)} {10*s.y-7*(1-s.x*s.x)+2*stir*Math.cos(turn)}) rotate({s.angle+6*stir*Math.cos(turn)})">{@render shred(s.i)}
        {#if wet>0 && s.i%3===0}<path d="M-5 0l4 -1" fill="none" stroke="#f28b97" stroke-width="1.1" opacity={wet}/>{/if}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet latke(brown:number, baked=0)}
  <path d={outline} transform="translate(0 1.8)" fill="#723042" stroke="#5d3037" stroke-width="1.3"/>
  <path d={outline} fill="#b43d60" stroke="#822440" stroke-width="1.1"/>
  <path d={outline} fill="#915034" stroke="#713c2d" stroke-width="1.3" opacity={brown}/>
  {#each fibers as f (f.i)}
    <g transform="translate({18*f.x} {7*f.y}) rotate({f.angle*.64})">
      <path d="M-4 1q2 -2 4 -.6l4 -.8" stroke={f.i%2?'#ec7190':'#86223e'} stroke-width="1.65" fill="none"/>
      <path d="M-4 1q2 -2 4 -.6l4 -.8" stroke={f.i%4===0?'#d18b4e':f.i%3===0?'#77374a':'#b96248'} stroke-width="1.9" fill="none" opacity={brown}/>
    </g>
  {/each}
  <path d="M-18 1l4 2 3 0 m18 2 4 -1m3 -7 4 2m-23 -4 3 -.9" stroke="#60382d" stroke-width="2.2" fill="none" opacity={.55*brown+.35*baked}/>
{/snippet}
{#snippet sheet()}{@render tray()}{/snippet}
{#snippet mintFlake(i:number)}<g transform="rotate({i*29}) scale(.46 .4)">{@render garnish(1)}</g>{/snippet}
{#snippet dip(amount:number, blended:number)}
  {@render yogurtBowl(0)}
  {#each flecks as f (f.i)}
    {#if f.i<amount*flecks.length}
      <g transform="translate({mix(-18+12*f.x,56*f.x,blended)} {mix(-2+5*f.y,10*f.y,blended)})" opacity={1-blended*(f.i%4)*.14}>{@render mintFlake(f.i)}</g>
    {/if}
  {/each}
{/snippet}
{#snippet saladPiece(tomato:boolean)}
  {#if tomato}<g transform="scale(.7 .67)">{@render tomatoHalf()}</g>{:else}<g transform="scale(.70 .66)">{@render rocket()}</g>{/if}
{/snippet}
