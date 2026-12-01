<svelte:options namespace="svg" />
<script module lang="ts">
  import { cube } from './BeefStewFood.svelte';
  import { saffron } from './LambBiryaniFood.svelte';
  import { bowl, onionDie } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  export { lamb, onion, sauce, reserve, garnishDish };
  // In pan-surface coordinates; back row first, leaving channels for the jus.
  export const meat=[[-49,-10,-9],[2,-14,8],[50,-8,-10],[-58,8,7],[-13,10,-8],[40,11,8]];
  export const onions=sites(24), reserveSites=sites(12), herbs=sites(24);
  export const saffronSites=sites(12);
  export const gravy='#ac722e';
</script>

{#snippet lamb(i:number,brown:number,depth:number,glaze:number,seasoned:number)}
  {@render cube(brown,depth)}
  {#if glaze>0}<g opacity={glaze}>
    <path d="M-13 -4q6 -4 12 -5l12 2 -4 3q-3 .7 -5 5l-3 .8 -1 -4q-5 2 -11 -1Z" fill="#c2883b" stroke="none"/>
    <path d="M-8 -4l5 -2m6 11 0 2" stroke="#e9b766" stroke-width="1.4" fill="none"/>
  </g>{/if}
  {#if seasoned>0}<g opacity={seasoned}>
    <g transform="translate({i%2?-4:3} -5) scale(.72)">{@render saffron(i)}</g>
    <circle cx="5" cy="-4" r=".95" fill="#463729" stroke="none"/><circle cx="-8" cy="-3" r=".85" fill="#fff2cb" stroke="none"/>
  </g>{/if}
{/snippet}

{#snippet onion(soft:number)}
  <g transform="scale({.82-.14*soft} {.8-.30*soft})">{@render onionDie()}
    {#if soft>0}<path d="M-4 -2L0 -5 5 -3V3L1 5 -4 3Z" fill="#ce9b58" stroke="#b58750" stroke-width=".9" opacity={.88*soft}/>{/if}
  </g>
{/snippet}

<!-- Volume spreads from the landing point; reduction exposes the pan again. -->
{#snippet sauce(water:number,rich:number,buttered:number,reduced:number)}
  {#if water>0}
    <g transform="translate({25*(1-water)} 0) scale({Math.sqrt(water)*(1-.18*reduced)} {Math.sqrt(water)*(1-.27*reduced)})">
      <path d="M-91 2Q-96 -9 -69 -18Q-48 -26 -20 -24Q8 -30 32 -24Q60 -25 79 -15Q100 -4 90 6Q87 18 58 20Q30 29 0 25Q-31 28 -55 20Q-83 18 -91 2Z" fill={`hsl(${42-6*rich} ${53+10*buttered}% ${59-14*rich+2*buttered-7*reduced}%)`} stroke="#a4783f" stroke-width="1.2"/>
      <path d="M-74 -9q10 -5 22 -6m61 35q19 1 32 -3m21 -27q10 1 15 5" fill="none" stroke="#edc57d" stroke-width={1.5+.7*buttered}/>
    </g>
  {/if}
{/snippet}

{#snippet garnishDish(x:number,y:number,scale:number)}
  <g transform="translate({x} {y}) scale({scale})">{@render bowl()}</g>
{/snippet}
{#snippet reserve(x:number,y:number,scale:number)}
  {@render garnishDish(x,y,scale)}
  {#each reserveSites as s (s.i)}<g transform="translate({x+scale*54*s.x} {y+scale*9*s.y-scale*2}) rotate({s.angle}) scale({scale*1.72})">{@render onionDie()}</g>{/each}
{/snippet}
