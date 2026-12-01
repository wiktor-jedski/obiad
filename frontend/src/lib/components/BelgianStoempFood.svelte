<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { fat } from './CarbonaraFood.svelte';
  import { crescent, sausage } from './BakedWhiteSausageWithOnionAndApplesFood.svelte';
  import { cabbageMash } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { garnish } from './PotatoSaladFood.svelte';

  export { piece, feedPlate, stoemp, link, drippings, liquor, onion, foam };
  // The cut potatoes and the smaller ivory pieces of garlic travel together.
  export const roots = [[-36,-4],[-14,-7],[8,-7],[30,-5],[-45,3],[-24,4],[-1,3],[22,4],[42,4],[-13,10],[14,10],[-33,8],[39,-2],[-2,-1],[27,10],[2,9]];
  export const greens = sites(38);
  export const herbs = sites(18);
  export const onions = sites(26);
  const fond = sites(14);
  const fizz = sites(23);
  export const beer = '#dfaa4f';
  export const gravy = '#a16133';
  export const milk = '#fff3d8';
  export const water = '#a0cdd3';
  export const links = [[111,116,-16],[177,128,11]];

  // Tip the plate about its right lip. The food slides to that actual lip before falling.
  export function transfer(t:number,i:number,n:number,x:number,y:number,dx:number,dy:number,toX:number,toY:number) {
    const at=.20+.38*i/Math.max(1,n-1), slide=1-ease(t,at-.14,at), fall=part(t,at,at+.24);
    const a=26*ease(t,.01,.21)*Math.PI/180, lx=(-35+23*dx)*slide, ly=5*dy*slide;
    return `translate(${mix(x+lx*Math.cos(a)-ly*Math.sin(a),toX,fall)} ${mix(y+lx*Math.sin(a)+ly*Math.cos(a),toY,fall*fall)})`;
  }
</script>

{#snippet feedPlate(t:number,x:number,y:number)}
  {@const leave=ease(t,.78,1)}
  {#if leave<1}<g transform="translate({x-20*leave} {y-23*leave}) rotate({26*ease(t,.01,.21)}) scale(.55 .52) translate(-64 0)" opacity={1-leave}>{@render plate()}</g>{/if}
{/snippet}
{#snippet piece(i:number)}
  {#if i<11}
    <g transform="rotate({i%3*12-10})" stroke-width="1.3" stroke="#b79b61">
      <path d="M-11 -3 L-5 -10 L6 -9 Q11 -8 12 -3 L9 6 L-2 9 L-10 5Z" fill="#d9bc80" />
      <path d="M-11 -3 L-5 -10 L6 -9 L8 -2 L-2 3Z" fill="#f7e1ab" />
      <path d="M-2 3 L8 -2 L12 -3 L9 6 L-2 9Z" fill="#ecd399" />
    </g>
  {:else}<path d="M-5 -2 L-1 -5 L5 -3 L6 2 L2 5 L-4 3Z" fill="#f9ebc9" stroke="#baa381" stroke-width="1.25" />{/if}
{/snippet}
{#snippet stoemp()}
  {@render cabbageMash(1)}
  {#each herbs as h (h.i)}<g transform="translate({26*h.x} {8*h.y-2}) rotate({h.angle}) scale(.37)">{@render garnish(1)}</g>{/each}
{/snippet}
{#snippet link(id:string, cooked:number)}
  {@render sausage(id,0,0,cooked)}
  <path d="M-28 1 q3 -6 9 -9 M-10 -10 q4 -2 9 -2 M14 -7 q8 1 12 7" fill="none" stroke="#864327" stroke-width="2.3" opacity={cooked} />
{/snippet}
{#snippet drippings(amount:number)}
  {@render fat(1,amount)}
  <g opacity={amount} stroke="#996337" stroke-width="1.4" fill="#a1673b">
    {#each fond as s (s.i)}<path d="M{146+61*s.x} {120+9*s.y} q2 -2 4 -.6 l-1.6 1.5Z" />{/each}
  </g>
{/snippet}
{#snippet liquor(fill:number,reduced:number)}
  {#if fill>0}
    <g transform="translate({mix(174,146,fill)} 120) scale({Math.sqrt(fill)*(1-.18*reduced)} {Math.sqrt(fill)*(1-.37*reduced)})">
      <path d="M-88 0 C-87 -11 -46 -22 -12 -21 Q37 -24 72 -14 Q99 -5 89 4 Q80 17 28 20 Q-14 26 -51 16 Q-86 12 -88 0Z" fill={`hsl(${39-12*reduced} ${65-12*reduced}% ${62-20*reduced}%)`} stroke="#ab7944" stroke-width="1.4" />
      <path d="M-74 0 q10 -8 27 -9 M45 12 q17 -1 28 -7" fill="none" stroke="#f2cf89" stroke-width="2" />
    </g>
  {/if}
{/snippet}
{#snippet onion(soft:number,reduced:number)}{@render crescent(soft,reduced*.78)}{/snippet}
{#snippet foam(t:number,heat:number,rx:number,ry:number)}
  <g fill="none" stroke="#ffe2a5" stroke-width="1.25" opacity={heat}>
    {#each fizz as b (b.i)}
      {@const f=(t*4+.16*b.i)%1}
      <ellipse cx={146+rx*b.x} cy={120+ry*b.y-2*f} rx={1+2.7*f} ry={.8+1.6*f} opacity={Math.sin(Math.PI*f)} />
    {/each}
  </g>
{/snippet}
