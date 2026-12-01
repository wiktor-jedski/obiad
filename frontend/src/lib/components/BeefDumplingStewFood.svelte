<svelte:options namespace="svg" />
<script module lang="ts">
  import { pot, bay } from './OssobucoFood.svelte';
  import { oil, fond } from './BeefBourguignonFood.svelte';
  import { beef } from './BeefPumpkinStewFood.svelte';
  import { chunk } from './BrunLapskausNorwegianBeefVegetableStewFood.svelte';
  import { bulb } from './SeswaaFood.svelte';
  import { celeryFace } from './TangyCabbageSlawSlice.svelte';
  import { garnish } from './PotatoSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  export { base, gravy, meat, veg, leafBits, bayLeaf, dumpling, casserole };
  export const meats=[[113,81,.73],[150,78,.75],[196,79,.74],[221,90,.70],[90,93,.73],[137,92,.79],[200,104,.70],[120,106,.72],[166,87,.73],[174,103,1.10]];
  export const vegSites=[[90,87],[142,82],[184,80],[225,93],[112,97],[158,108],[202,92],[174,94],[102,103],[184,108],[136,90],[155,86],[213,102],[153,99],[120,90],[190,88],[138,111],[171,88]];
  export const leaves=[[136,88,-13],[195,99,19]];
  export const balls=[[111,85],[150,80],[188,82],[218,92],[92,98],[129,102],[168,105],[199,104]];
  export const specks=sites(47);
  export const brown='#915639';
  const kinds=['onion','carrot','swede','leek','celery','swede','onion','carrot','leek','celery','garlic','onion','swede','celery','garlic','leek','carrot','garlic'] as const;
</script>

{#snippet base(fat:number,heatMarks=0)}
  {@render pot('#83694e')}
  <g transform="translate(160 94)">{@render oil(fat)}{@render fond(heatMarks)}</g>
{/snippet}
{#snippet gravy(wine:number,stock:number,cooked=0)}
  {@const size=Math.sqrt(.48*wine+.52*stock)}
  {#if size>0}<g transform="translate(160 94) scale({size})">
    <ellipse rx="94" ry="21.8" fill="#854751" stroke="#794237" stroke-width="1"/>
    <ellipse rx="94" ry="21.8" fill="#b58057" opacity={stock} stroke="none"/>
    <ellipse rx="94" ry="21.8" fill={brown} opacity={cooked} stroke="none"/>
    <path d="M-85 -4q11 -5 21 -5m106 22q12 -.3 18 -4m-69 7q9 2 17 1" stroke={stock>.5?'#dca16e':'#c88a85'} stroke-width="1.7" fill="none"/>
  </g>{/if}
{/snippet}
{#snippet meat(i:number,sear:number,flour:number,stock:number)}
  <g transform="rotate({i*17%19-9}) scale({meats[i][2]} {meats[i][2]*.83})">
    <svg x="-17" y="-14" width="34" height={31-15*stock} overflow="hidden"><g transform="translate(17 14)">{@render beef(sear,flour,.2*stock)}</g></svg>
  </g>
{/snippet}
{#snippet veg(i:number,soft:number)}
  {@const k=kinds[i]}
  <g transform="rotate({(i%3-1)*12})">
    {#if k==='onion'}<g transform="scale(.44)">{@render bulb(soft,.35*soft)}</g>
    {:else if k==='garlic'}<path d="m-4 -1 3 -2 2 2 -1 2 -4 0z m6 2 3 -2 2 1 -2 3z" fill="#edda9f" stroke="#ac9765" stroke-width=".8"/>
    {:else if k==='celery'}<path d="M-8 -3l3 -4 13 3 -3 8 -12 -3Z" fill="#9eb578" stroke="#788e55" stroke-width="1.1"/><g transform="translate(4 0) rotate(25) scale(.71)">{@render celeryFace()}</g>
    {:else}<g transform="scale({k==='leek'?.70:.63} {.65-.14*soft})">{@render chunk(k,i,soft)}</g>{/if}
  </g>
{/snippet}
{#snippet leafBits(i:number)}
  {#if i%3===0}<g transform="scale(.58)">{@render garnish(1)}</g>
  {:else}<path d="M-2.7 .3q.7 -3.2 4.7 -2.6q.1 3.2 -4.7 2.6Z" fill="#718451" stroke="#596f43" stroke-width=".65"/>{/if}
{/snippet}
{#snippet bayLeaf(i:number)}<g transform="rotate({leaves[i][2]}) scale(.83)">{@render bay()}</g>{/snippet}

{#snippet dumpling(i:number,smooth=1,bake=0)}
  {@const r=1-smooth}
  <g transform="rotate({(i%3-1)*8}) scale({1+.32*bake} {1+.43*bake})" stroke-width="1.3">
    <ellipse cy="4.7" rx="9.6" ry="3.4" fill="#806348" stroke="none" opacity=".26"/>
    <path d="M-10.5 2Q{-13-r*2} {-4+r*3} -8 -7Q{-6+r*3} {-10-r*2} -2 -9.5Q{4-2*r} {-12+3*r} 7 -6.8Q{12+3*r} {-4-2*r} 10.4 2Q{10-2*r} 8.3 2 8.4Q-7 9 -10.5 2Z" fill="#e7d5ad" stroke="#a68963"/>
    <path d="M-10.2 1Q-11 -7 -3 -9Q6 -12 10 -4Q14 2 7 6Q-3 10 -10.2 1Z" fill="#d7974d" stroke="#a26d37" opacity={bake}/>
    <path d="M-8 -.6Q-9 -5 -4 -6Q-1 -9 3 -7Q7 -7 8 -3Q4 -2 2 -2Q-4 3 -8 -.6Z" fill={bake>.46?'#edbd73':'#f6ead0'} stroke="none"/>
    <path d="m-6 -3 2.2 -.8m4 7 1.6 -.8m3.3 -5 1 .8" stroke={bake>.46?'#a87443':'#c0ab85'} stroke-width="1.1" fill="none"/>
    {#if bake>0}<path d="m-4 -6 2.2 2.2 -1.1 1.5m5 -4 -1.7 2.1 .6 1.6" stroke="#ae794a" stroke-width=".95" opacity={bake} fill="none"/>{/if}
  </g>
{/snippet}

<!-- Positions are shared by the hob, the pot going into the oven and the serving ladle. -->
{#snippet casserole(bays=true,withBalls=false,baked=0,served=0)}
  {@const depleted=served/4}
  {@const removed=Math.floor(served)}
  {@render base(.45*(1-depleted),1-depleted)}
  {#if served>0}<ellipse cx="160" cy="93" rx="94" ry="22" fill="#b68b70" stroke="none" opacity={depleted}/>{/if}
  <g transform={served>0?`translate(160 ${94+8*depleted}) scale(${1-.31*depleted} ${1-.56*depleted}) translate(-160 -94)`:undefined}>
    {@render gravy(1,1,1)}
    {#each meats as m,i (m)}{#if i>=2*removed}<g transform="translate({m[0]} {m[1]})">{@render meat(i,1,0,1)}</g>{/if}{/each}
    {#each vegSites as v,i (v)}{#if i>=4*removed}<g transform="translate({v[0]} {v[1]})">{@render veg(i,1)}</g>{/if}{/each}
    {#each specks as s (s.i)}<g transform="translate({160+84*s.x} {94+18*s.y}) rotate({s.angle}) scale(.79)">{@render leafBits(s.i)}</g>{/each}
    {#if bays}{#each leaves as l,i (l)}<g transform="translate({l[0]} {l[1]})">{@render bayLeaf(i)}</g>{/each}{/if}
    {#if withBalls}{#each balls as b,i (b)}{#if i>=removed*2}<g transform="translate({b[0]} {b[1]})">{@render dumpling(i,1,baked)}</g>{/if}{/each}{/if}
  </g>
{/snippet}
