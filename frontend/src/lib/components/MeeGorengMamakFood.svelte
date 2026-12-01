<svelte:options namespace="svg" />
<script module lang="ts">
  import NoodleNest from './NoodleNest.svelte';
  import { potatoCube } from './PaprikaCreamPorkStewFood.svelte';
  import { bite as aromatic } from './KungPoPrawnsFood.svelte';
  import { prawn } from './KungPoPrawnsFood.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import { ease, mix } from './ZucchiniKitchen.svelte';
  export { fried, paste, tofu, fritter, choy, noodle, garnish, bite, finished };
  export const water='#a6ccd0', soy='#553528';
  export type Kind='garlic'|'onion'|'prawn'|'tofu'|'potato'|'white'|'choy'|'fritter'|'egg';
  // The same locations carry the cooked ingredients from one wok operation to the next and onto the plate.
  export const garnishSites=[[-50,-3],[38,-4],[-28,8],[6,-10],[49,8],[18,10],[-5,2],[-39,-11],[65,0],[-13,-11],[31,2],[-59,7],[20,-13],[45,-11],[-20,4],[8,9],[-46,2],[57,-4]];
  export const vegetables:Kind[]=['potato','fritter','white','choy','tofu','fritter','potato','tofu','choy','white','potato','choy','white','fritter','tofu','white','choy','tofu'];
  export const nestSites=[[-35,-2,-7],[30,-5,9],[-1,4,0]];
  export const prawnSites=[[-42,4,-21],[34,-8,24],[20,10,-10]];
  export const eggSites=[[-52,-3],[-25,8],[-13,-10],[6,2],[29,-3],[43,8],[57,-6]];
</script>

{#snippet fried(i:number,toast:number)}
  {#if i%7<3}<g transform="scale(1.45)">{@render aromatic('peanut',toast,0)}</g>
  {:else if i%7===3}<g transform="scale(.30 .43)">{@render chilli(false)}<path d="M-36 -6l6 5 4 -2 6 5m5 0 6 4m9 -2 7 3" fill="none" stroke="#732e20" stroke-width="2.3"/></g>
  {:else if i%7===4}<g transform="scale(.30 .35)">{@render prawn(0,1)}</g>
  {:else}<ellipse rx="4.3" ry="3.3" fill={toast>.6?'#cf912f':'#e6b645'} stroke="#ac7b38" stroke-width="1"/><path d="M-2 -1q1 -1 3 -1" stroke="#f7d888" fill="none" stroke-width="1.1"/>{/if}
{/snippet}
{#snippet paste(cooked:number)}
  <path d="M-17 1Q-20 -4 -13 -6Q-10 -12 -3 -9Q2 -14 10 -8Q19 -7 18 -2Q25 2 17 6Q10 10 1 8Q-12 11 -17 5Z" fill={`rgb(${192-57*cooked} ${81-32*cooked} ${52-22*cooked})`} stroke="#753c28" stroke-width="1.2"/>
  <path d="M-11 -3q5 -4 10 -3m-7 9q8 -3 13 -.5m2 -7 3 1" fill="none" stroke={cooked?'#bd6841':'#e7a078'} stroke-width="1.4"/>
{/snippet}
{#snippet tofu()}
  <path d="M-39 -12L-21 -23 40 -17 40 14 22 23 -39 15Z" fill="#be7837" stroke="#88532d"/>
  <path d="M-39 -12L-21 -23 40 -17 22 -6Z" fill="#d89b50" stroke="#9d6834"/>
  <path d="M22 -6L40 -17 40 14 22 23Z" fill="#a96a37" stroke="#8d582f"/>
  <path d="M-31 -6l3 -2m6 11 4 2m13 -16 2 2m6 12 3 0m18 -16 4 -2m-42 2 5 -1m18 1 6 1" fill="none" stroke="#e9b670" stroke-width="2.3"/>
{/snippet}
{#snippet fritter()}
  <path d="M-38 0q-4 -9 5 -13q-2 -7 7 -8q8 -8 16 -4q6 -7 17 -2q8 -3 12 4q10 -1 13 6q9 3 7 10q8 6 -1 11q2 6 -7 9q-5 8 -14 5q-7 8 -17 2q-10 5 -16 -2q-9 1 -12 -7q-10 -1 -10 -11Z" fill="#ca8b41" stroke="#8c5a31"/>
  <path d="M-29 -6q9 -8 13 -4l5 4q-7 -1 -11 4l-6 2Z M6 2q8 -10 17 -5q3 2 4 5q-8 -4 -14 3Z" fill="#e6a06b" stroke="#aa6942" stroke-width="1.5"/>
  <path d="M-21 -14l6 -3m-15 24 6 2m29 -26 5 -1m-.5 34 8 -4M20 -11l7 3m-37 18 2 -4" stroke="#edc375" fill="none" stroke-width="3.2"/><path d="M-13 4l6 2m9 -18 4 2m15 17 4 -3" stroke="#79884a" stroke-width="2.4"/>
{/snippet}
{#snippet choy()}
  {#each [[-4,-10,11],[0,2,-1],[0,9,-11]] as stem (stem)}<g transform="translate({stem[0]} {stem[1]}) rotate({stem[2]})">
    <path d="M-39 1Q-19 1 4 -2L8 1Q-18 6 -38 5Z" fill="#98bb5c" stroke="#658c45" stroke-width="1.1"/>
    <path d="M-2 0Q-5 -9 6 -13Q7 -18 15 -14Q25 -20 36 -15Q33 -1 18 2Q3 6 -2 0Z" fill="#49804c" stroke="#355f3d" stroke-width="1.25"/><path d="M-6 1Q8 -1 27 -12m-12 7 -2 -5m9 2 5 1" stroke="#8eb16d" stroke-width="1.4" fill="none"/>
  </g>{/each}
  <path d="M-30 4Q-4 0 21 -10l12 -1" fill="none" stroke="#70974b" stroke-width="2"/>
  {#each [[28,-12],[31,-9],[34,-12],[24,-9]] as b (b)}<ellipse cx={b[0]} cy={b[1]} rx="2.3" ry="1.8" fill="#e8cb53" stroke="#a79344" stroke-width=".7"/>{/each}
{/snippet}
{#snippet bite(kind:Kind,cook=1)}
  {#if kind==='garlic'}{@render aromatic('garlic',cook,0)}
  {:else if kind==='onion'}<path d="M-10 -.5q7 -7 19 1q-11 -4 -17 2Z" fill="#e7b5ca" stroke="#955870" stroke-width="1.35"/>
  {:else if kind==='prawn'}<g transform="scale(.49 .49)">{@render prawn(0,cook)}</g>
  {:else if kind==='tofu'}<path d="M-11 -3l7 -4 16 6 -5 5 -17 -5Z" fill="#f2d89f" stroke="#a97945" stroke-width="1.4"/><path d="M-10 -1l17 5 5 -5v3l-5 5 -17 -5Z" fill="#c38c46" stroke="#a6733d" stroke-width="1"/><path d="m-5 -3 1 .5m5 .5 1 .3" stroke="#c6a674" stroke-width="1.3"/>
  {:else if kind==='potato'}<g transform="scale(.49)">{@render potatoCube(1)}</g>
  {:else if kind==='white'}<path d="M-8 -3l4 1 3 -3 8 2 -3 4 1 3 -9 -1Z" fill="#d8dca6" stroke="#99a771" stroke-width="1.1"/><path d="m-5 -1 6 1 3 -1" stroke="#fff0c7" fill="none" stroke-width="1.4"/>
  {:else if kind==='choy'}<path d="M-8 3Q-6 -4 -3 -4Q-1 -9 2 -5Q7 -8 9 -3Q9 2 1 3L-6 6Z" fill="#518652" stroke="#386542" stroke-width="1.1"/><path d="M-10 6L5 -3" stroke="#a9bf72" stroke-width="2.4"/>
  {:else if kind==='fritter'}<path d="M-10 0l2 -6 6 -2 6 2 4 5 -2 5 -6 2 -7 -2Z" fill="#c48843" stroke="#89572e" stroke-width="1.1"/><path d="M-6 -2q4 -4 9 0l2 2q-4 -2 -8 1Z" fill="#f0b788" stroke="#a76e48" stroke-width=".9"/><path d="m-5 2 2 1m5 -8 2 1" stroke="#efd28a" stroke-width="1.35"/>
  {:else if kind==='egg'}<path d="M-6 1q-3 -3 1 -4q3 -5 7 -2q4 -1 5 2q3 4 -3 5q-3 3 -6 1Z" fill="#f0c05e" stroke="#c89d51" stroke-width="1"/><path d="M-4 -.6q2 -2 4 -1t4 -1" fill="none" stroke="#fff1bb" stroke-width="1.6"/>{/if}
{/snippet}
{#snippet noodle(coat=0,bend=1)}
  <g class="yellow" style:--strand={`rgb(${246-42*coat} ${205-71*coat} ${99-36*coat})`} style:--shadow={`rgb(${180-35*coat} ${137-62*coat} ${64-25*coat})`}><NoodleNest {bend}/></g>
{/snippet}
{#snippet garnish(t:number)}
  {@const lime=ease(t,.06,.47)}
  <g transform="translate({mix(-57,-64,lime)} {mix(-64,5,lime*lime)}) rotate({-21+8*lime}) scale(1 .73)">
    <ellipse cy="3" rx="17" ry="16" fill="#739a40" stroke="#507439"/><ellipse rx="17" ry="16" fill="#d8e794" stroke="#799e46" stroke-width="2.4"/>
    {#each [0,60,120,180,240,300] as a (a)}<path transform="rotate({a})" d="M1 -2L2 -12Q7 -12 11 -7L2 0Z" fill="#adc95d" stroke="#ebedac" stroke-width="1.2"/>{/each}
  </g>
  {#each [[-22,-10],[4,2],[37,1],[9,-11],[-34,5]] as xy,i (xy)}
    {@const drop=ease(t,.40+i*.065,.65+i*.065)}
    {#if t>=.36+i*.065}<g opacity={ease(t,.36+i*.065,.41+i*.065)} transform="translate({mix(28+3*i,xy[0],drop)} {mix(-68,xy[1],drop*drop)}) rotate({18*drop-12*i})"><ellipse rx="6" ry="4.2" fill="none" stroke="#45783d" stroke-width="3.2"/><ellipse cy="-.5" rx="5.6" ry="3.8" fill="none" stroke="#9cc15e" stroke-width="1.35"/><path d="m1 .6 1 -.7" stroke="#e9dc9a" stroke-width="1.3"/></g>{/if}
  {/each}
{/snippet}
{#snippet finished()}
  {#each nestSites as n (n)}<g transform="translate({n[0]} {n[1]}) rotate({n[2]}) scale(1 .92)">{@render noodle(1)}</g>{/each}
  {#each garnishSites as v,i (v)}<g transform="translate({v[0]} {v[1]}) rotate({(i%4-1.5)*12}) scale(.86)">{@render bite(vegetables[i])}</g>{/each}
  {#each prawnSites as v (v)}<g transform="translate({v[0]} {v[1]}) rotate({v[2]})">{@render bite('prawn')}</g>{/each}
  {#each eggSites as v,i (v)}<g transform="translate({v[0]} {v[1]}) rotate({i*31}) scale(.79)">{@render bite('egg')}</g>{/each}
{/snippet}
<style>.yellow :global(path[stroke='#a58c66']){stroke:var(--shadow)}.yellow :global(path[stroke='#fff0cb']){stroke:var(--strand)}</style>
