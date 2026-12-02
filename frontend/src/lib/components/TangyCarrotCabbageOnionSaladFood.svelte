<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { bowl } from './ZucchiniKitchen.svelte';
  import { shred } from './PiriPiriChickenAndSlawRoots.svelte';
  import { ribbon } from './RosemaryBraisedRedCabbageWithKabanosFood.svelte';
  import { halfMoon } from './ThaiRiceNoodleSaladFood.svelte';
  import { chilli } from './SesameCucumberSaladFood.svelte';
  import { mint } from './PotatoSaladFood.svelte';
  import { leaf } from './ThaiFriedRiceWithPrawnsPeasFood.svelte';
  import { grain } from './VietnameseChickenSaladFood.svelte';

  type Kind = 'carrot'|'cabbage'|'onion'|'chilli'|'mint'|'coriander'|'peanut';
  function pieces(kind: Kind, count: number, offset: number) {
    const cos = Math.cos(offset), sin = Math.sin(offset);
    return sites(count).map(b => ({ ...b, kind, key: kind+b.i, order: b.i/(count-1),
      x: b.x*cos-b.y*sin, y: b.x*sin+b.y*cos }));
  }
  export const vegetables = [...pieces('carrot',35,1.1), ...pieces('cabbage',37,2.4), ...pieces('onion',23,.47)].sort((a,b)=>a.y-b.y);
  export const pepper = pieces('chilli',16,2.8);
  export const herbs = [...pieces('mint',9,.34), ...pieces('coriander',11,2.1)].sort((a,b)=>a.y-b.y);
  export const nuts = pieces('peanut',30,.86);
  export type Piece = typeof vegetables[number];
  export const clusterX = (b: Piece) => b.kind==='carrot' ? -45 : b.kind==='onion' ? 45 : 0;
  export const pileY = (x: number,y: number) => y*14-9*(1-Math.abs(x))-3;
  export { ingredient, dressing, largeBowl };
</script>

{#snippet ingredient(b: Piece, coat=0)}
  {#if b.kind==='carrot'}<g transform="scale(1.23 .91)">{@render shred(0,b.i)}</g>
  {:else if b.kind==='cabbage'}{@render ribbon(b.i,0)}
  {:else if b.kind==='onion'}<g transform="scale(.89 .73)">{@render halfMoon()}</g>
  {:else if b.kind==='mint'}<g transform="scale(.55)">{@render mint()}</g>
  {:else if b.kind==='coriander'}<g transform="scale(.86)">{@render leaf()}</g>
  {:else if b.kind==='chilli'}<g transform="scale(1.12)">{@render chilli(b.i)}</g>
  {:else if b.kind==='peanut'}{@render grain(b.i)}{/if}
  {#if coat>0 && b.i%3===0 && (b.kind==='carrot' || b.kind==='cabbage' || b.kind==='onion')}
    <path d={b.kind==='onion'?'M-4 -3.4q2 -2 5 -1.6':'M-7 0q2.2 -1.9 5 -1.5'} fill="none" stroke="#fff1bb" stroke-width="1.7" opacity={.88*coat}/>
  {/if}
{/snippet}

{#snippet largeBowl()}<g transform="scale(1.38 .99)">{@render bowl()}</g>{/snippet}

<!-- The juice, measured oil and dissolved sugar stay in this small bowl until the pour. -->
{#snippet dressing(juice: number, oil=0, stirred=0)}
  <g transform="scale(.80 .76)">
    {@render bowl()}
    {#if juice>0}
      {@const radius = Math.sqrt(juice)}
      <g transform="scale({radius})">
        <ellipse rx="63" ry="13" fill={`hsl(${65-24*stirred} ${47+11*stirred}% ${72-10*stirred}%)`} stroke="#acaa6c" stroke-width="1.1"/>
        <path d="M-36 -3q6 -2.7 14 -2.8m35 12q9 .2 15 -2" fill="none" stroke="#f3e7ae" stroke-width="1.4"/>
        {#if oil>0 && stirred<1}<g transform="translate(13 -2) scale({Math.sqrt(oil)})" opacity={1-stirred} fill="#deaf4d" stroke="#f4d378" stroke-width="1.2"><ellipse rx="13" ry="3.3"/><ellipse cx="13" cy="4" rx="5" ry="1.9"/></g>{/if}
      </g>
    {/if}
  </g>
{/snippet}
