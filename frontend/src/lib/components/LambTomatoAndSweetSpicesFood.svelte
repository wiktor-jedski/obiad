<svelte:options namespace="svg" />
<script module lang="ts">
  import { mince } from './CabbageRollFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { longGrain } from './CurryRiceWithChickenFood.svelte';
  import { onionDie, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  export { vine, stalk, roll, fillingBit, filling, slice, bedPiece, strip, sauce, liner, fennelBed, rawBed };
  export const specks=sites(32), potatoes=sites(42);
  export const batches=[{k:1,x:-39,y:-2,w:19,h:7,n:20},{k:2,x:6,y:-3,w:25,h:9,n:23},{k:3,x:40,y:3,w:14,h:6,n:20},{k:5,x:-25,y:5,w:8,h:4,n:16},{k:6,x:-6,y:7,w:8,h:4,n:16}].map(b=>({...b,bits:sites(b.n)}));
  export const leafBed=[[-58,-1,-27],[-25,-10,22],[12,-11,-6],[49,-6,32],[63,3,-8],[27,10,170],[-9,9,180],[-41,9,150]];
  export const fennelSites=[[-60,-3,-12],[-40,-9,-6],[-15,-12,1],[9,-12,4],[32,-10,9],[54,-7,14],[69,0,9],[-55,6,-6],[-32,6,9],[-7,10,-8],[19,10,8],[42,8,2]];
  export const rolls=[[-48,-13],[-16,-14],[16,-14],[48,-13],[-64,0],[-32,0],[0,0],[32,0],[64,0],[-48,13],[-16,14],[16,14],[48,13]];
  const layers=['#8c9754','#798a49','#738244'];
</script>

<!-- Five serrated lobes radiate from a deep petiolar sinus. The stalk end is at the bottom. -->
{#snippet vine(underside=true,boiled=0)}
  <path d="M0 25 Q-9 37 -23 36 L-21 31 -30 32 -27 26 -39 27 -36 21 -49 21 -42 12 -52 13 -46 5 -51 1 -40 0 -49 -7 -41 -8 -44 -15 -33 -12 -36 -21 -24 -15 -23 -23 -15 -16 -18 -31 -11 -28 -11 -39 -5 -34 0 -49 5 -33 10 -36 11 -26 18 -30 16 -14 24 -21 25 -15 36 -22 34 -13 45 -17 42 -8 51 -8 41 1 50 0 46 7 53 11 43 14 48 21 38 20 40 27 30 25 32 32 23 30 23 36 Q11 38 0 25Z" fill={underside?(boiled?'#949b57':'#9ca965'):(boiled?'#738347':'#7b9252')} stroke="#526638" stroke-width="1.7"/>
  <g fill="none" stroke={underside?'#ded69a':'#abb677'} stroke-linecap="round">
    <path d="M0 25 Q-2 2 0 -42 M0 25 Q-9 8 -33 -14 M0 25 Q-17 17 -43 11 M0 25 Q15 9 37 -15 M0 25 Q20 17 45 11" stroke-width={underside?2.45:1.55}/>
    <path d="M-1 -16 -10 -27 M0 -5 11 -22 M-1 6 -16 -8 M-13 9 -26 6 M-21 -2 -23 -13 M-18 20 -30 23 M15 8 26 6 M20 1 24 -11 M16 20 30 23" stroke-width="1.2"/>
  </g>
{/snippet}
{#snippet stalk()}<path d="M0 25 Q-1 37 7 47 L5 49 Q-5 38 -2 25Z" fill="#9a9662" stroke="#606741" stroke-width="1.5"/>{/snippet}
{#snippet torn(i:number)}
  <path d={i%2?'M-29 -2 -24 -7 -15 -6 -16 -10 -2 -7 5 -11 8 -5 18 -7 15 -3 26 -4 20 1 28 3 19 6 22 9 9 6 3 9 -3 5 -17 8 -14 4 -27 3Z':'M-27 4 -22 -3 -27 -5 -18 -5 -20 -10 -10 -7 -5 -12 3 -5 12 -9 12 -5 23 -6 20 -1 28 -1 21 3 23 7 11 6 4 10 -3 6 -11 9 -15 4Z'} fill={layers[i%3]} stroke="#59683b" stroke-width="1.3"/>
  <path d="M-22 3 Q-4 0 19 -4 M-6 0 -11 -5 M3 -1 11 4 M10 -2 14 -5" fill="none" stroke="#c5bf82" stroke-width="1.25"/>
{/snippet}
{#snippet roll(done=0,seam=0)}
  <path d="M-24 -6 Q-21 -10 -12 -10 Q-6 -9 7 -10 Q20 -12 24 -6 Q28 -2 25 5 Q23 10 14 10 L-15 10 Q-25 10 -26 4 Q-28 -2 -24 -6Z" fill={`hsl(${77-14*done} 35% ${43-7*done}%)`} stroke="#465532" stroke-width="1.7"/>
  <path d="M-20 -7 Q-26 -1 -21 6 Q-18 9 -13 8 M19 -8 Q25 -4 22 3 Q21 6 17 8 M-15 -9 Q-5 -3 3 8 M-9 -5 Q-2 -7 3 -8 M-6 -1 Q-12 0 -15 4 M7 -8 Q14 -2 17 1" fill="none" stroke="#b2b178" stroke-width="1.35"/>
  <path d="M-20 1 q0 -5 3 -4 m23 8 4 1 m6 -11 3 1" fill="none" stroke="#d5cb8c" stroke-width="1.3"/>
  {#if seam>0}<g transform="translate(0 {9*(1-seam)}) scale(1 {seam})"><path d="M-18 -5 Q-9 -2 0 5 Q6 4 16 -5" fill="#92a358" stroke="#52663b" stroke-width="1.6"/><path d="M-2 -3 0 4" stroke="#cfca90" stroke-width="1.2"/></g>{/if}
{/snippet}
{#snippet strip(i:number)}<path d={i%2?'M-9 1 q4 -4 9 -2 t8 -2':'M-8 -1 q3 4 8 1 t8 -1'} stroke="#b99c62" stroke-width="3.4" fill="none"/><path d={i%2?'M-9 0 q4 -4 9 -2 t8 -2':'M-8 -2 q3 4 8 1 t8 -1'} stroke="#f2d89b" stroke-width="2.3" fill="none"/>{/snippet}
{#snippet fillingBit(kind:number,i:number)}
  {#if kind===0}{@render strip(i)}{:else if kind===1}{#if i%3===0}<g transform="scale(.7)">{@render onionDie()}</g>{:else}{@render chopped()}{/if}
  {:else if kind===2}{@render mince(0)}{:else if kind===3}{@render longGrain(i,0,0)}{:else if kind===4}<path d="M-5 1 q-3 -5 2 -5 q3 -2 7 1 q5 4 -2 6Z" fill="#d96b49" stroke="#b55338" stroke-width=".8"/><path d="m-1 0 2 -1" stroke="#ffcf81" stroke-width="1.4"/>{:else}<circle r="1.6" fill={kind===5?'#79442d':'#ac6941'} stroke="none"/>{/if}
{/snippet}
{#snippet filling()}
  <path d="M-53 2 Q-56 -3 -47 -7 Q-42 -14 -31 -11 Q-24 -18 -14 -15 Q-5 -21 4 -16 Q18 -19 25 -13 Q38 -14 43 -7 Q55 -6 55 2 Q54 10 38 10 Q24 17 11 13 Q-4 18 -18 13 Q-41 15 -53 6Z" fill="#c5836d" stroke="#9b6552" stroke-width="1.6"/>
  {#each specks as s (s.i)}<g transform="translate({48*s.x} {11*s.y-1}) rotate({s.angle}) scale(.7)">{@render fillingBit([2,0,1,3,4,2,1][s.i%7],s.i)}</g>{/each}
{/snippet}
<!-- A lengthwise fennel cross-section has stalk ends above a layered, tapering bulb. -->
{#snippet slice(i:number)}
  <g transform="scale({.76+.18*Math.sin(i+1)} 1)"><path d="M-6 -12 -7 -21 -3 -22 0 -11 2 -22 6 -21 5 -10 Q7 -5 11 0 Q16 10 9 15 Q4 20 0 21 Q-10 18 -13 10 Q-16 3 -10 -3 Q-6 -8 -6 -12Z" fill="#e9e9c5" stroke="#8f9e6d" stroke-width="1.4"/><path d="M-4 -15 Q0 -7 -6 0 Q-13 11 0 17 Q-4 10 1 4 Q9 -4 4 -13 M7 14 q5 -6 1 -11" fill="none" stroke="#b5c398" stroke-width="1.6"/></g>
{/snippet}
{#snippet bedPiece(fennel:boolean,i:number,t=1)}
  {@const site=(fennel?fennelSites:leafBed)[i]}
  <g transform="scale(1 {mix(.76,fennel?.67:1,t)}) rotate({mix((i%3-1)*18,site[2]+(fennel?55:0),t)}) scale({mix(1,fennel?1.32:1.28,t)} {mix(1,1.22,t)})">{#if fennel}{@render slice(i)}{:else}{@render torn(i)}{/if}</g>
{/snippet}
{#snippet liner()}{#each leafBed as s,i (s)}<g transform="translate({s[0]} {s[1]})">{@render bedPiece(false,i)}</g>{/each}{/snippet}
{#snippet fennelBed(removed=0)}
  {#each fennelSites as s,i (s)}{#if i<fennelSites.length-removed}<g transform="translate({s[0]} {s[1]})">{@render bedPiece(true,i)}</g>{/if}{/each}
{/snippet}
{#snippet sauce(t:number)}
  <ellipse rx="59" ry="14.7" fill={t>.5?'#ad4b32':'#cf6347'} stroke="none"/>
  {#each specks as s (s.i)}<g transform="translate({54*s.x} {11*s.y}) rotate({s.angle}) scale({mix(.96,.57,t)} {mix(.79,.43,t)})">{@render fillingBit(4,s.i)}</g>{/each}
{/snippet}
{#snippet rawBed(tomato=0,loaded=true)}
  {#each potatoes as b (b.i)}<g transform="translate({54*b.x} {10*b.y-1}) rotate({b.angle}) scale(.78)">{@render strip(b.i)}</g>{/each}
  {#if loaded}
    {#each batches as b (b.k)}{#each b.bits as s (s.i)}<g transform="translate({b.x+s.x*b.w} {b.y+s.y*b.h}) rotate({s.angle}) scale(.79)">{@render fillingBit(b.k,s.i)}</g>{/each}{/each}
  {/if}
  {#each specks as s (s.i)}{#if s.i<tomato*specks.length}<g transform="translate({-5+s.x*34} {2+s.y*8}) rotate({s.angle}) scale(.76)">{@render fillingBit(4,s.i)}</g>{/if}{/each}
{/snippet}
