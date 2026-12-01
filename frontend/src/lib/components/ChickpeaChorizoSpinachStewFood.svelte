<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { pea } from './ChickenCouscousFood.svelte';
  import { onionBit } from './CarbonadaCriollaFood.svelte';
  import { spinach } from './ChickenGratinFood.svelte';
  import { sprig } from './BeefPumpkinStewFood.svelte';
  import { bay } from './OssobucoFood.svelte';
  import { morsel } from './CurryWithZucchiniChickpeasAndMushroomsFood.svelte';

  export { bite };
  const pattern = ['pea','onion','carrot','pea','chorizo','pea','celery','onion','spinach','pea','garlic','pea','chorizo','pea','carrot','spinach','pea','onion','celery','garlic'] as const;
  type Food = typeof pattern[number] | 'thyme' | 'bay';
  const herbSites: Record<number,Food> = {16:'thyme',33:'bay',67:'thyme',86:'bay',103:'thyme'};
  const starts: Record<Food,number> = {onion:5,carrot:6,celery:6,thyme:6,bay:6,garlic:7,chorizo:7,pea:8,spinach:9};
  export const pieces = sites(115).map(s => {
    const kind = herbSites[s.i] ?? pattern[s.i % pattern.length];
    const size = kind==='spinach' ? .82 : kind==='thyme' ? .68 : kind==='bay' ? .84 : kind==='chorizo'?1.10:1;
    return {...s, x:s.x*84, y:s.y*24, kind, size, step:starts[kind]};
  });
  export type Piece = typeof pieces[number];
  export const batches = [5,6,7,8,9].map(n=>({step:n,food:pieces.filter(s=>s.step===n)}));
  // Two generous scoops: only ingredients near each point of contact transfer to the bowl.
  export const scoops = [[-32,-2],[37,1]].map(([x,y])=>{
    const distance = (s: Piece) => (s.x-x)**2 + (3*(s.y-y))**2;
    return {x,y,food:pieces.filter(s=>s.kind!=='thyme' && s.kind!=='bay' && (s.x<0)===(x<0)).sort((a,b)=>distance(a)-distance(b)).slice(0,17)};
  });
  export const picked = new Map(scoops.flatMap((s,j)=>s.food.map(f=>[f.i,j] as const)));
  export const bowlSites = sites(scoops.reduce((n,s)=>n+s.food.length,0));
</script>

{#snippet bite(s:Piece, soft:number, crisp:number, wilt:number)}
  {#if s.kind==='pea'}{@render pea()}
  {:else if s.kind==='onion'}<g transform="scale(1 {1-.23*soft})">{@render onionBit(soft)}</g>
  {:else if s.kind==='garlic'}{@render morsel('garlic',s.i)}
  {:else if s.kind==='spinach'}{@render spinach(wilt)}
  {:else if s.kind==='thyme'}{@render sprig(soft)}
  {:else if s.kind==='bay'}{@render bay()}
  {:else if s.kind==='chorizo'}
    <path d="M-7 -3L-.6 -6.9l7.4 2.8 .7 6.7L1 6.5l-7.5 -3Z" fill={`hsl(${12-4*crisp} 57% ${48-15*crisp}%)`} stroke="#753b2b" stroke-width="1.25"/>
    <path d="M-7 -3l6.3 -3.9 7.5 2.8L.5 .2Z" fill={`hsl(18 64% ${60-10*crisp}%)`} stroke="#9b4933" stroke-width="1"/>
    <path d="m-3 -3 1.6 -.8m2.8 1.3 1.1 .2m-5.3 3.9 1.4 .8m5.4 1.3 1.2 -.8" stroke="#f2c99b" stroke-width="1.35"/>
    <path d="m-6 2 4.7 2.7m5.6 -9.1 2.1 .8" stroke="#603426" stroke-width="1.5" opacity={crisp}/>
  {:else}
    {@const orange = s.kind==='carrot'}
    <path d="M-3.6 -1.7l2.8 -2.4 4.6 .8 .7 4.8 -3.3 2.2 -4.4 -1.5Z" fill={orange?`hsl(29 76% ${58-7*soft}%)`:`hsl(${78-6*soft} 35% ${67-9*soft}%)`} stroke={orange?'#a16a38':'#869058'} stroke-width=".9"/>
    <path d="m-3.4 -1.6 4.2 1.4 3 -2.3m-3 2.3 .3 3.3" fill="none" stroke={orange?'#ffbe6e':'#dce5a4'} stroke-width=".85"/>
  {/if}
{/snippet}
