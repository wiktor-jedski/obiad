<svelte:options namespace="svg" />
<script module lang="ts">
  import { carrot, carrotShape } from './BeefStewFood.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { potatoCube } from './PaprikaCreamPorkStewFood.svelte';
  import ChickenBreast from './ChickenBreast.svelte';
  import { onion } from './FrenchOnionSoupFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  export { root, bulb, carrotSlice, cube, breast, marmalade, shred, cheese, mash };
  export const boardSpots=[[109,99],[212,99],[104,145],[216,145]];
  export const panSpots=[[105,106],[175,106],[107,131],[180,132]];
  export const potatoes=sites(22).sort((a,b)=>a.y-b.y);
  export const carrots=Array.from({length:18},(_,i)=>({i,x:66+(i%6)*36+(Math.floor(i/6)%2)*6,y:87+Math.floor(i/6)*28+2*Math.cos(i),angle:(i*23)%40-27}));
  const flecks=sites(19), slivers=sites(10), shreds=sites(19);
</script>

{#snippet root(skin:number)}
  {@render carrot()}
  {#if skin>0}<g opacity={skin}><path d={carrotShape} fill="#ce823e" stroke="#a36537" stroke-width="1.7"/><path d="M16 1 q51 -10 103 -11 m-50 7 -2 5 m37 -8 -2 7 m15 2 -2 5" fill="none" stroke="#e8ab69" stroke-width="2"/></g>{/if}
{/snippet}
{#snippet bulb()}
  <g transform="translate(-148 -115)">{@render peeledOnion()}</g>
  <path d="M-38 17 Q-46 -7 -20 -21 Q-8 -27 -6 -37 L0 -33 L5 -39 Q4 -29 17 -22 Q46 -5 34 21 Q20 41 -13 31 Q-31 31 -38 17Z" fill="#bd814c" stroke="#835636"/>
  <path d="M-10 -25 q-26 24 -14 48 M-2 -27 q-16 24 -8 50 M6 -23 q17 16 11 43 M-7 32 l-4 5 m10 -4 -2 5 m7 -6 4 5" fill="none" stroke="#dfa666" stroke-width="2.3"/>
{/snippet}

<!-- Oblique cuts expose a long oval core; the roasted edge is darker than the face. -->
{#snippet carrotSlice(roast=0, oil=0, seasoning=0)}
  <path d="M-16 2 Q-15 -4 -4 -7 Q9 -12 15 -7 Q19 -3 13 3 Q7 9 -7 10 Q-15 10 -16 6Z" fill={`hsl(${26-5*roast} 67% ${48-17*roast}%)`} stroke="#a15b30" stroke-width="1.1"/>
  <path d="M-16 2 Q-11 -7 4 -9 Q13 -11 15 -7 Q19 -2 9 3 Q-4 9 -13 7 Q-17 6 -16 2Z" fill={`hsl(${29-3*roast} 87% ${63-12*roast}%)`} stroke="#ba7033" stroke-width="1.1"/>
  <path d="M-7 2 Q-3 -3 5 -4 Q11 -4 7 0 Q1 4 -5 4Z" fill={`hsl(27 76% ${55-12*roast}%)`} stroke="none"/>
  <path d="M-14 3 q1 -3 5 -5 m13 -6 q8 -1 9 2 m-18 13 q-5 1 -7 -1" stroke="#91512c" stroke-width="2.6" fill="none" opacity={roast}/>
  <path d="M-8 -.6 q4 -3 8 -4" stroke="#ffe0a2" stroke-width="1.5" fill="none" opacity={oil}/>
  <g opacity={seasoning} stroke-width="1.2"><path d="m4 -.5 1 -.3 m-13 5 1.3 -.3" stroke="#604336"/><path d="m8 -5 1.5 -.2" stroke="#fff0c7"/></g>
{/snippet}
{#snippet cube(i:number,cooked=0)}
  {@render potatoCube(cooked)}
  {#if i%3!==1}<path d="M0 1 12 -5 11 7 0 12Z" fill="#b78c5c" stroke="#a08156" stroke-width="1"/><path d="m3 4 1 -.6 m4 1 .8 -.6" stroke="#8c6947" stroke-width="1.1"/>{/if}
{/snippet}
{#snippet mash()}
  <path d="M-36 4 Q-39 -2 -32 -6 Q-30 -15 -19 -13 Q-15 -21 -7 -17 Q1 -25 10 -19 Q21 -19 25 -11 Q34 -13 35 -5 Q43 0 36 7 Q30 14 12 13 Q-5 18 -25 12 Q-35 12 -36 4Z" fill="#f2dcaa" stroke="#b69966" stroke-width="1.5"/>
  <path d="M-28 1 q3 -7 14 -6 t18 -5 M-21 7 q11 4 20 -1 t18 -6 M4 8 q14 0 21 -5" fill="none" stroke="#d5b883" stroke-width="2"/><path d="M-16 -9 q4 -5 11 -3 m10 -5 q8 -1 10 3" fill="none" stroke="#fff0c7" stroke-width="2"/>
  <path d="m-15 2 1.8 -.8 m24 1 1.2 .6 m-6 7 1.6 -.4 m-24 -15 .8 .6" stroke="#937348" stroke-width="1.3"/>
{/snippet}
{#snippet breast(brown:number, spice:number)}
  <g transform="translate(-155 -122)"><ChickenBreast/>{#if brown>0}<g opacity={brown}><ChickenBreast cooked/><path d="M105 120 Q103 108 115 102 L123 102 Q127 105 121 108 L115 109 Q112 111 111 118Z M142 141 Q155 134 165 136 L174 140 Q160 144 150 144Z M181 123 q10 2 16 13 q-7 0 -12 -6Z" fill="#997044" stroke="none"/></g>{/if}</g>
  <g opacity={spice}>{#each flecks as d (d.i)}<path d="m-1 0 2 -.6" transform="translate({42*d.x-4} {15*d.y+11*d.x}) rotate({d.angle})" stroke={d.i%3?'#5c4737':'#fff4d6'} stroke-width="2.1"/>{/each}</g>
{/snippet}
{#snippet marmalade(n=1)}
  <g transform="scale({n})"><path d="M-23 0 Q-24 -4 -16 -5 Q-11 -9 -6 -6 Q2 -10 7 -6 Q20 -7 23 -2 Q26 1 20 4 Q10 8 -1 6 Q-13 9 -21 5 Q-25 4 -23 0Z" fill="#89522d" stroke="#704528" stroke-width="1"/>
    {#each slivers as s (s.i)}<g transform="translate({s.x*15} {s.y*4-1}) rotate({s.angle*.5}) scale(.55 .52)">{@render onion(s.i,1,1)}</g>{/each}
    <path d="M-17 0q7 3 12 -.5 m6 -2 q6 1 10 -1" stroke="#dfa268" stroke-width="1" fill="none"/>
  </g>
{/snippet}
{#snippet shred(i:number)}
  <path d={i%2?'M-8 -1 q5 1 12 -2 l3 2 q-8 4 -14 3Z':'M-7 1q8 -1 12 -6l2 2q-4 6 -12 7Z'} fill="#fff1ce" stroke="#c5ac80" stroke-width=".8"/>
{/snippet}
{#snippet cheese(amount:number,melt:number)}
  {#if melt>0}<g opacity={melt}><path d="M-44 -5 Q-43 -17 -31 -20 Q-18 -26 -7 -20 Q3 -20 11 -14 Q25 -10 30 -2 Q44 3 41 11 Q37 15 33 12 Q29 9 23 14 Q21 23 17 20 Q15 13 7 15 Q-7 19 -13 14 Q-20 11 -25 15 Q-32 19 -35 14 Q-33 10 -39 7 Q-46 6 -44 -5Z" fill="#fff1ce" stroke="#cfba8f" stroke-width="1.6"/><path d="M-35 -7 q8 -11 18 -9 m9 14 q8 -5 18 -1 m6 9 q8 -3 13 -1" stroke="#e7d2a7" fill="none" stroke-width="2"/></g>{/if}
  {#each shreds as d (d.i)}
    {#if d.i<amount*shreds.length && melt<1}<g transform="translate({d.x*34-2} {d.y*12+10*d.x-4-mix(0,2,melt)}) rotate({d.angle})" opacity={1-melt}>{@render shred(d.i)}</g>{/if}
  {/each}
{/snippet}
