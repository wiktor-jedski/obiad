<svelte:options namespace="svg" />
<script module lang="ts">
  import { whole, chunk } from './BrunLapskausNorwegianBeefVegetableStewFood.svelte';
  import { pickle } from './FalafelPitaFood.svelte';
  import { egg } from './MushroomCroquetteFood.svelte';
  import { pea } from './ChickenGratinFood.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';

  export type Dice = 'potato'|'carrot'|'egg'|'sausage'|'pickle';
  export type Bite = Dice|'pea'|'onion';
  export { ingredient, bite, dillBits };
  export const tubers = sites(28).map(s => ({...s, kind:(s.i % 3 ? 'potato' : 'carrot') as Dice})).sort((a,b)=>a.y-b.y);
  const kinds: Bite[] = ['potato','pea','carrot','potato','egg','sausage','pickle','onion','egg','potato','pea','sausage','potato','carrot'];
  export const salad = sites(70).map(s=>({...s, kind:kinds[s.i%kinds.length]})).sort((a,b)=>a.y-b.y);
  export const herb = sites(28);
</script>

<!-- All drawings are centred at the origin; the cut and the wash use the same silhouettes. -->
{#snippet ingredient(kind: Dice, skin=false)}
  {#if kind==='potato'}{@render whole('potato',skin)}
  {:else if kind==='carrot'}<g transform="translate(-70 0)">{@render whole('carrot',skin)}</g>
  {:else if kind==='egg'}<g transform="rotate(-90)">{@render egg(false)}</g>
  {:else if kind==='pickle'}{@render pickle()}
  {:else}
    <path d="M-34 -11 Q-19 -14 28 -12 Q39 -11 40 0 Q40 10 31 12 Q-12 16 -34 11Z" fill="#a25b4d" stroke="#714336" stroke-width="1.7"/>
    <path d="M-24 -8 Q1 -10 28 -9 M-20 8 Q3 10 30 7" fill="none" stroke="#ca8b72" stroke-width="1.6"/>
    <ellipse cx="-33" rx="8" ry="12" fill="#d68b7b" stroke="#794738" stroke-width="1.5"/>
    <path d="m-35 -7 2 1 m-4 4 2 -1 m4 4 -2 1 m-2 4 2 -1" fill="none" stroke="#f2cfac" stroke-width="2.3"/>
  {/if}
{/snippet}

{#snippet bite(kind:Bite, i:number, coat=0)}
  {#if kind==='pea' || kind==='onion'}
    {#if kind==='pea'}{@render pea()}{:else}{@render ring(i)}{/if}
    {#if coat>0}
      <ellipse rx={kind==='pea'?3.8:4.7} ry={kind==='pea'?3.8:3} fill="#fff1d2" fill-opacity={.42*coat} stroke="none"/>
      <path d="M-2.7 -.6q.7 -1.6 2.4 -1.6" fill="none" stroke="#fff4d8" stroke-width="1.1" opacity={coat}/>
    {/if}
  {:else}
    <g transform="scale(.60)">
      {#if kind==='potato' || kind==='carrot'}{@render chunk(kind,i)}
      {:else}
        {@const face=kind==='egg'?'#fffae7':kind==='pickle'?'#c2cc85':'#e2a18c'}
        {@const edge=kind==='egg'?'#dcd5b8':kind==='pickle'?'#91a45e':'#bf7b6d'}
        {@const outline=kind==='egg'?'#ada38a':kind==='pickle'?'#637e4c':'#915849'}
        <path d="m-10 -5 10 -5 11 4 -.6 11 -10 6 -10 -5Z" fill={edge} stroke={outline} stroke-width="1.25"/>
        <path d="m-10 -5 10 -5 11 4 -10 5Z" fill={face} stroke={outline} stroke-width="1.25"/>
        <path d="M1 -1 .4 10" fill="none" stroke={outline} stroke-width="1.25"/>
        {#if kind==='egg' && i%4!==1}<path d="m-7 -4 5 -4 7 1 1 3 -6 3Z" fill="#edba4b" stroke="none"/>
        {:else if kind==='sausage'}<path d="m-5 -4 2 -1 m5 0 2 -.8 m-9 10 1.7 -.5" stroke="#f5d2b7" stroke-width="1.7"/>
        {:else if kind==='pickle'}<path d="m-4 -5 3 -1 m3 1 2 -1" stroke="#f1e7a5" stroke-width="1.6"/>{/if}
      {/if}
      {#if coat>0}<g opacity={coat}>
        <path d="m-10 -5 10 -5 11 4 -.6 11 -10 6 -10 -5Z" fill="#fff3d4" fill-opacity=".42" stroke="#d5c6a4" stroke-width=".8"/>
        <path d="M-9 -5 q4 1 7 3 q3 2 7 -1" stroke="#fff6dd" stroke-width="2.3" fill="none"/>
      </g>{/if}
    </g>
  {/if}
{/snippet}

{#snippet dillBits(i:number)}
  <path d="M-2.7 .6 l2.5 -1.7 m-.4 3 2 -1 m.6 -2.2 1.4 1.2" transform="rotate({i*41%155})" fill="none" stroke={i%3?'#5e814b':'#466e42'} stroke-width="1.3"/>
{/snippet}
