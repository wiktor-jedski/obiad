<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites, lentil } from './MejadraKitchen.svelte';
  import { garlic } from './ChorizoSoftBoiledEggSaladFood.svelte';
  import { coin } from './BeefStewFood.svelte';
  import { veg as celerySlice } from './SnertDutchSplitPeaSoupFood.svelte';
  import { allium } from './BeefPumpkinStewFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  export type Kind='onion'|'garlic'|'carrot'|'celery'|'red'|'yellow'|'tomato'|'courgette'|'lentil';
  export const gravy='#a9482e';
  export { disc, food, pan, oil, patch };
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';

  const vegetables=['garlic','carrot','celery','red','yellow'] as const;
  function pieces(n:number,kind:Kind | 'vegetables',phase:number) {
    return sites(n).map(s=>({i:s.i,kind:kind==='vegetables'?vegetables[s.i%5]:kind,
      x:60*(s.x*Math.cos(phase)-s.y*Math.sin(phase)), y:13*(s.x*Math.sin(phase)+s.y*Math.cos(phase)), a:s.angle*.5}));
  }
  export type Piece=ReturnType<typeof pieces>[number];
  export const onions=pieces(22,'onion',.5), veg=pieces(18,'vegetables',1.8), tomatoes=pieces(12,'tomato',2.4), discs=pieces(6,'courgette',-.8), lentils=pieces(39,'lentil',.2);
  export const sprigs=[[-23,-4,-12],[26,5,16]];
</script>

{#snippet disc(soft=0)}
  <path d="M-11 -3 C-11 -11 8 -13 11 -4 L12 1 C13 9 -5 13 -10 6Z" fill={soft>.5?'#5e7548':'#417b4b'} stroke="#456642" stroke-width="1.3"/>
  <ellipse cx="0" cy="-2.9" rx="10.8" ry="6.7" fill={soft>.5?'#cad292':'#e4e6af'} stroke="#709358" stroke-width="1.3"/>
  <path d="m-5.3 -2.6 1.8 -.8 m2.8 -2.4 1.5 1 m4 .3 -1.7 1.1 M-.5 -.6 .9 -1" stroke="#b0b875" stroke-width="1.2" fill="none"/>
  <path d="m-6 6 3.2 .6" stroke="#94b779" stroke-width="1.3" fill="none"/>
{/snippet}
{#snippet food(kind:Kind,i:number,soft=0)}
  {#if kind==='onion'}{@render allium(i,soft)}
  {:else if kind==='garlic'}{@render garlic(i,soft)}
  {:else if kind==='carrot'}{@render coin()}
  {:else if kind==='celery'}{@render celerySlice(0)}
  {:else if kind==='red' || kind==='yellow'}{@render chunk('pepper',kind==='red'?1:2,soft)}
  {:else if kind==='tomato'}{@render chunk('tomato',0,soft)}
  {:else if kind==='courgette'}{@render disc(soft)}
  {:else if kind==='lentil'}<g style:filter="brightness(.81) saturate(.85)">{@render lentil(i,0,1)}</g>{/if}
{/snippet}
{#snippet pan(heat:number)}
  {#if heat>=0}{@render burner(160,177,heat)}{/if}
  <g transform="translate(160 110) scale(1.15 1.12) translate(-160 -112)"><SoupVessel fill="#877466"/></g>
{/snippet}
{#snippet oil(amount:number)}
  {#if amount>0}<g transform="translate(160 110) scale({Math.sqrt(amount)})">
    <path d="M-60 2 Q-62 -5 -41 -8 Q-21 -15 -3 -12 Q13 -15 30 -10 Q50 -10 58 -3 Q66 4 45 8 Q27 14 8 11 Q-9 16 -29 10 Q-52 10 -60 2Z" fill="#d5b862" fill-opacity=".52" stroke="#b59b57" stroke-width="1.1"/>
    <path d="M-49 0q9 -5 19 -5 M16 9q13 0 23 -4" stroke="#f7dd95" stroke-width="1.8" fill="none"/>
  </g>{/if}
{/snippet}
{#snippet patch(amount:number,rich:number)}
  {#if amount>0}<g transform="translate(160 110) scale({Math.sqrt(amount)})">
    <ellipse rx="69.2" ry="17" fill="color-mix(in srgb, #c55235, {gravy} {rich*100}%)" stroke="none"/>
    <path d="M-60 2q6 -4 13 -4 M27 10q8 -.4 14 -3 m-37 -18 13 1" stroke="#e88a56" fill="none" stroke-width="1.7"/>
  </g>{/if}
{/snippet}
