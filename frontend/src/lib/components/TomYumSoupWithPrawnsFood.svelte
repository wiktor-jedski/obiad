<svelte:options namespace="svg" />
<script module lang="ts">
  import { stalk, limeLeaf } from './BeefRendangFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { stockCube } from './CreamyCornSoupRecipeFood.svelte';
  import { ring } from './LaksaKingPrawnNoodlesFood.svelte';
  import { strip } from './OysterMushroomSoupFood.svelte';
  import { shell, meat } from './PrawnFennelBisqueFood.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  export { food, head, jacket, root, coin, jam, still };
  export type Kind='onion'|'tomato'|'chilli'|'root'|'stalk'|'head'|'cube'|'mushroom'|'leaf'|'prawn'|'herb';
  type Point={kind:Kind; x:number; y:number; a:number; i:number};
  const row=(kind:Kind, points:number[][]):Point[]=>points.map(([x,y,a],i)=>({kind,x,y,a,i}));
  export const vegetables=[...row('onion',[[-54,-5,2],[-8,-10,-15],[34,6,13],[1,8,2]]), ...row('tomato',[[-32,4,8],[12,-7,-13],[57,-1,12]]),...row('chilli',[[-55,4,-8],[-15,-4,20],[23,9,-9],[39,-10,12]]),...row('root',[[-23,-10,18],[7,4,12],[51,5,21]])];
  export const stalks=row('stalk',[[-21,-4,-7],[23,4,7]]);
  export const heads=row('head',[[-37,-2,7],[37,-3,-12],[4,8,3]]);
  export const cube=row('cube',[[4,-1,-5]]);
  export const base=[...vegetables,...stalks];
  export const stockSolids=[...base,...heads];
  export const mushrooms=row('mushroom',[[-45,-7,-5],[2,-9,-8],[40,-7,4],[-44,5,11],[-3,9,10],[45,7,-11]]);
  export const leaves=row('leaf',[[-63,-1,17],[-31,-8,-14],[17,-10,-5],[54,-7,13],[-54,6,-14],[-20,6,12],[22,7,-20],[60,3,7]]);
  export const late=[...mushrooms,...leaves];
  export const prawns=row('prawn',[[-33,-3,10],[12,-4,164],[38,5,-12]]);
  export const herbs=row('herb',[[-41,-8,-15],[-20,5,20],[2,-8,-30],[20,5,13],[44,-4,20],[-56,1,7],[7,9,16],[47,7,-10]]);
  export const strained='#c37d47', creamy='#e7ae7a', finished='#df9364';
  export const tint=(a:number[],b:number[],p:number)=>`rgb(${mix(a[0],b[0],p)} ${mix(a[1],b[1],p)} ${mix(a[2],b[2],p)})`;
  export function orbit(x:number,y:number,turn:number){const a=turn*2*Math.PI; return [x*Math.cos(a)-y*4.4*Math.sin(a),x*Math.sin(a)/4.4+y*Math.cos(a)];}
</script>

{#snippet root()}
  <path d="M-33 -5q2 -5 11 -5l12 3 12 -3 10 2 13 -3q8 1 9 6q.4 6 -4 10l-19 3 -13 -1 -13 3 -12 -3q-7 -4 -6 -12Z" fill="#f1dfb8" stroke="#ae956d" stroke-width="1.4"/>
  <path d="m-23 -4 12 1m13 -2 8 1m4 5 9 -.8m-38 4 7 -1" stroke="#ffefcf" stroke-width="1.7" fill="none"/>
{/snippet}
{#snippet coin()}
  <ellipse rx="6.4" ry="4.7" fill="#f4ddb3" stroke="#ad8f63" stroke-width="1.1"/><path d="M-4 -1q3 -2 6 -1m-4 3 3 -.6" stroke="#d5ba91" stroke-width="1" fill="none"/>
{/snippet}
<!-- Head and jacket are complementary sections of the same raw shell. -->
{#snippet head(cook:number)}
  <g transform="translate(39 2)"><svg x="-73" y="-24" width="46" height="50" viewBox="-73 -24 46 50" overflow="hidden">{@render shell(cook,false)}</svg></g>
{/snippet}
{#snippet jacket()}
  <svg x="-27" y="-24" width="59" height="50" viewBox="-27 -24 59 50" overflow="hidden">{@render shell(0,true)}</svg>
{/snippet}
{#snippet jam()}
  <path d="M-12 1q-2 -4 3 -6 3 -4 7 -2 5 -3 9 2 4 3 4 5 -2 5 -11 4 -9 1 -12 -3Z" fill="#943521" stroke="#722e20" stroke-width="1.25"/><path d="m-7 -2 3 -2m6 0 2 -.6m1 4 2 -1" fill="none" stroke="#ea9b52" stroke-width="1.6"/>
{/snippet}
{#snippet food(k:Kind,i:number,cook=1)}
  {#if k==='onion'}
    <path d="m-7 -1 4 -5 8 1 3 4 -3 5 -8 -.4Z" fill="#f1d9a7" stroke="#af916c" stroke-width="1.1"/><path d="m-5 -1 4 -2 6 1m-10 3 5 .4 5 -2" fill="none" stroke="#ceaf80" stroke-width="1"/>
  {:else if k==='tomato'}
    <path d="M-9 0q1 -6 5 -7l12 4q2 8 -8 9Z" fill="#d76745" stroke="#a74c30" stroke-width="1.25"/><path d="M-5 -3 4 -1 -2 2Z" fill="#ed9865" stroke="none"/><path d="m-1 -2 1 .3m2 1 1 .4" stroke="#f2cb82" stroke-width="1.3"/>
  {:else if k==='chilli'}{@render ring(i,cook)}
  {:else if k==='root'}{@render coin()}
  {:else if k==='stalk'}<g transform="scale(.34 .46)">{@render stalk(1)}</g>
  {:else if k==='head'}<g transform="scale(.59)">{@render head(cook)}</g>
  {:else if k==='cube'}{@render stockCube()}
  {:else if k==='mushroom'}<g transform="scale(.8 .9)">{@render strip(i,cook)}</g>
  {:else if k==='leaf'}<g transform="scale(.33 .34)">{@render limeLeaf()}</g>
  {:else if k==='prawn'}<g transform="scale(.57 .51)">{@render meat(cook)}</g>
  {:else}{@render chopped()}{/if}
{/snippet}
{#snippet still(points:Point[],cook=1,turn=0)}
  {#each points as s (s)}
    {@const xy=orbit(s.x,s.y,turn)}
    <g transform="translate({xy[0]} {xy[1]}) rotate({s.a+16*Math.sin(turn*6.28)})">{@render food(s.kind,s.i,cook)}</g>
  {/each}
{/snippet}
