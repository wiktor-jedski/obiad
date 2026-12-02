<svelte:options namespace="svg" />
<script module lang="ts">
  import { bowl } from './ZucchiniKitchen.svelte';
  import { noodles, ribbon } from './VietnameseChickenSaladFood.svelte';
  import { halfMoon } from './ThaiRiceNoodleSaladFood.svelte';
  import { ring } from './LaksaKingPrawnNoodlesFood.svelte';
  import { mint } from './PotatoSaladFood.svelte';
  import { leaf } from './ThaiFriedRiceWithPrawnsPeasFood.svelte';
  import { peeledPrawn } from './FishStewWithRouilleFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  export { saladBowl, food };
  export type Kind='noodles'|'prawn'|'onion'|'chilli'|'cucumber'|'coriander'|'mint';
  export type Bite={kind:Kind; i:number; key:string; x:number; y:number; angle:number; size:number};
  function cluster(kind:Kind,count:number,rotation:number,rx:number,ry:number,size:number):Bite[] {
    const c=Math.cos(rotation),s=Math.sin(rotation);
    return sites(count).map(b=>({kind,i:b.i,key:kind+b.i,x:rx*(b.x*c-b.y*s),y:ry*(b.x*s+b.y*c),angle:b.angle*.67,size}));
  }
  export const nests=cluster('noodles',7,.32,58,14,.86);
  export const greens=[...cluster('cucumber',8,.7,68,16,.91),...cluster('onion',11,1.3,70,17,.83),...cluster('chilli',9,2.1,69,15,.68)];
  export const herbs=[...cluster('coriander',10,.54,71,16,.64),...cluster('mint',8,3.8,72,17,.51)];
  export const prawns:Bite[]=[[-60,1,-17],[-32,-11,11],[3,-12,-12],[41,-9,16],[58,4,43],[18,10,8],[-25,12,175]].map(([x,y,angle],i)=>({kind:'prawn',i,key:'prawn'+i,x,y,angle,size:.52}));
  export const toppings=[...greens,...prawns,...herbs];
</script>

{#snippet saladBowl()}
  <g class="salad-bowl">{@render bowl()}</g>
{/snippet}
{#snippet food(b:Bite,coat=0)}
  {#if b.kind==='noodles'}{@render noodles(coat*.72)}
  {:else if b.kind==='prawn'}{@render peeledPrawn(1)}
  {:else if b.kind==='cucumber'}<g transform="translate(-21 0)">{@render ribbon(true,43,6.1,b.i)}</g>
  {:else if b.kind==='onion'}{@render halfMoon()}
  {:else if b.kind==='chilli'}{@render ring(b.i)}
  {:else if b.kind==='mint'}{@render mint()}
  {:else}{@render leaf()}{/if}
  {#if b.kind!=='noodles' && coat>0}<path d="M-5 -2q3 -1.7 5.3 -1.1" stroke="#fff0c3" stroke-width="1.7" fill="none" opacity={.88*coat}/>{/if}
{/snippet}
<style>
  /* Match the earthenware soaking bowl from RiceNoodlePrep throughout the salad. */
  .salad-bowl :global(path:first-child) { fill: #bc7d55; }
  .salad-bowl :global(path:nth-child(2)) { stroke: #e5b88a; }
  .salad-bowl :global(ellipse) { fill: #f3ddba; }
  .salad-bowl :global(ellipse:last-child) { fill: #dcc09c; }
</style>
