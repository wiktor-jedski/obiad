<svelte:options namespace="svg" />

<script module lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner, spaghetti, ripples } from './CarbonaraFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { cutPiece, sauce } from './SpaghettiAllaPuttanescaFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { bowl, ease, onionDie } from './ZucchiniKitchen.svelte';

  export { boilingPot, aromatics, fish, fishTin, fishInPan, fishDefs, tomato, olivesInPan, noodleDefs, serving, reservedBowl };
  export const water = '#b7cdbe';
  export const pilchards = [[96,121,-8],[157,107,5],[176,131,-6]];
  export const seams = [-24,-8,8,25];
  const vegetables = sites(44);
  const olives = sites(14);
  const toppings = sites(9);
</script>

{#snippet boilingPot(t: number)}
  {@render burner(160,168,.85)}<SoupVessel fill="#a1c6c6" />
  <g transform="translate(160 112) scale(.85)">{@render spaghetti()}</g>
  <g transform="translate(160 112)">{@render ripples(t,.9)}</g>
  <g transform="translate(174 98)">{@render steam(t,.8)}</g>
{/snippet}

{#snippet aromatics(feed: number, softened: number, twist: number, coated: number)}
  {@const a = Math.sin(twist*Math.PI*4)*.69}
  {#each vegetables as s (s.i)}
    {@const x = 146+78*(s.x*Math.cos(a)-s.y*Math.sin(a))}
    {@const y = 120+21*(s.y*Math.cos(a)+s.x*Math.sin(a))}
    {@const kind = s.i%7<4 ? 'onion' : s.i%7<6 ? 'chilli' : 'garlic'}
    <g transform={feedPose(feed,115,68,41,s.x,s.y,s.i/(vegetables.length-1),x,y)}>
      <g transform="rotate({s.angle+19*softened+25*a}) scale({.9-.18*softened} {.85-.24*softened})" opacity={1-(kind==='onion'?.32:.08)*softened}>
        {#if kind==='onion'}{@render onionDie()}
        {:else if kind==='garlic'}{@render cutPiece('garlic',s.i)}
        {:else}<path d="m-4 -1.7 2.7 -1.8 4 1.1 1 4.1 -3.7 -.5 -2 1.1Z" fill="#d45437" stroke="#943d2b" stroke-width="1" />{/if}
        {#if coated>0}<path d="m-3 -1.8 3.2 -1.2 3.1 .9 .2 3.4 -3.4 .9 -3.3 -1.8Z" fill="#b84b29" stroke="none" opacity={coated*.74} />{/if}
      </g>
    </g>
  {/each}
{/snippet}

<!-- Headless canned pilchard, with a silvery skin strip and the cut flesh visible at the thick end. -->
{#snippet fish()}
  <path d="M-20 -7 Q-11 -10 3 -6 Q14 -4 23 0 L22 4 Q10 6 -4 8 Q-16 10 -21 5 Q-24 -.5 -20 -7Z" fill="#d3a28b" stroke="#78594d" stroke-width="1.5" />
  <path d="M-19 -6 Q-9 -10 4 -5 Q16 -3 23 0 L21 2 Q11 1 -3 2 Q-15 4 -19 1Z" fill="#819296" stroke="#53676d" stroke-width="1.15" />
  <path d="M-16 -5 Q-6 -7 2 -3 T16 -.5" fill="none" stroke="#d7ddd1" stroke-width="1.5" />
  <path d="M-8 3 l3 2 4 -1 m4 -2 3 2 4 -1" fill="none" stroke="#ab7364" stroke-width="1.1" />
  <path d="M-20 -6 Q-17 -5 -17 1 T-20 6 Q-26 1 -20 -6Z" fill="#e2b79a" stroke="#986c5b" stroke-width="1" />
{/snippet}

{#snippet fishTin(level: number)}
  {@render openedCan('tomato',level)}
  <path d="M-18 10 Q0 16 18 10 V31 Q0 36 -18 31Z" fill="#38787b" stroke="none" />
  <path d="M-12 21 Q-3 15 6 22 L12 18 L11 26 L6 24 Q-4 30 -12 23Z" fill="#f2d896" stroke="#d5c894" stroke-width="1" />
  <circle cx="-8" cy="21.8" r=".95" fill="#39686b" stroke="none" />
  <path d="M-13 30 Q-4 32 5 31" fill="none" stroke="#c6d9c4" stroke-width="1" />
{/snippet}

{#snippet fishDefs(id: string)}
  <defs>
    <g id="{id}-fillet">{@render fish()}</g>
    {#each seams.slice(0,3) as left,j (left)}<clipPath id="{id}-segment-{j}"><rect x={left} y="-12" width={seams[j+1]-left} height="24" /></clipPath>{/each}
  </defs>
{/snippet}

{#snippet fishInPan(id: string, breaks: number, twist = 0)}
  {@const a = .35*Math.sin(twist*Math.PI*4)}
  {#each pilchards as loc,i (loc)}
    {@const first = ease(breaks,2*i+.50,2*i+.85)}
    {@const second = ease(breaks,2*i+1.50,2*i+1.85)}
    {@const dx = loc[0]-146}
    {@const dy = loc[1]-120}
    <g transform="translate({146+dx*Math.cos(a)-3*dy*Math.sin(a)} {120+dy*Math.cos(a)+dx*Math.sin(a)/3}) rotate({loc[2]+a*30})">
      {#each [0,1,2] as j (j)}
        {@const split = j===0 ? first : second}
        {@const cx = (seams[j]+seams[j+1])/2}
        <g transform="translate({j===0?-5*first:j===2?6*second:0} {j===1?3*second:-2*split}) rotate({(j===0?-9:j===1?8:11)*split} {cx} 0)">
          <use href="#{id}-fillet" clip-path="url(#{id}-segment-{j})" />
          {#if j<2 && split>0}<path d={j===0?'M-8 -7.5 l-2 2 1.3 2.7 -2 3.2 2.4 2.1 -.7 5.2 2.8 -1.7 .6 -4.7 -1.6 -2.6 1 -3.7Z':'M8 -4.3 5.8 -2.6 7 -.1 5.7 2.4 7.3 6.1 9.6 4.3 8.6 1.5 10 -1Z'} fill="#efc7a6" stroke="#bd8970" stroke-width=".7" opacity={split} />{/if}
        </g>
      {/each}
    </g>
  {/each}
{/snippet}

{#snippet tomato(amount: number)}
  {#if amount>0}<g transform="translate({137+9*amount} 120) scale({Math.sqrt(amount)})">{@render sauce(0,0,false)}
    {#each vegetables as s (s.i)}{#if s.i%3===0}<path d="M-2.8 -.5 l2 -1.3 3.4 1.2 -1.6 1.9Z" transform="translate({79*s.x} {22*s.y}) rotate({s.angle})" fill={s.i%2?'#e98d62':'#bc402c'} stroke="none" />{/if}{/each}
  </g>{/if}
{/snippet}

{#snippet olivesInPan(feed: number, twist: number)}
  {@const a = .50*Math.sin(twist*Math.PI*4)}
  {#each olives as s (s.i)}
    <g transform={feedPose(feed,121,68,41,s.x,s.y,s.i/(olives.length-1),146+80*(s.x*Math.cos(a)-s.y*Math.sin(a)),120+23*(s.y*Math.cos(a)+s.x*Math.sin(a)))}>
      <g transform="rotate({s.angle+30*a}) scale(.77)">{@render cutPiece('olive',s.i)}</g>
    </g>
  {/each}
{/snippet}

{#snippet noodleDefs(id: string)}
  <defs>
    <g id="{id}-spaghetti">{@render spaghetti()}</g>
    <filter id="{id}-tomatoCoat" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".95 0 0 0 .025  0 .59 0 0 .018  0 0 .40 0 .017  0 0 0 1 0" /></filter>
  </defs>
{/snippet}

{#snippet serving(id: string, coated: number, tops: number)}
  <use href="#{id}-spaghetti" />
  {#if coated>0}<use href="#{id}-spaghetti" filter="url(#{id}-tomatoCoat)" opacity={coated} />{/if}
  {#if tops>0}
    <g opacity={tops}>
      {#each toppings as s (s.i)}
        <g transform="translate({s.x*46} {s.y*10-2}) rotate({s.angle})">
          {#if s.i%3===0}
            <path d="M-6 -2 L-4 -4 Q1 -4 6 -1 L4 .4 5 2.7 2.5 4 -6 2Z" fill="#dbac91" stroke="#986952" stroke-width="1.2" />
            <path d="m-6 -2 2 -2 q5 -.7 10 3 l-2 1.5 -9 .3Z" fill="#879294" stroke="none" />
          {:else}<g transform="scale(.7)">{@render cutPiece('olive',s.i)}</g>{/if}
        </g>
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet reservedBowl(level: number)}
  <g transform="scale(.34 .39)">{@render bowl()}</g>
  {#if level>0}<ellipse cy={1.4*(1-level)} rx={19*Math.sqrt(level)} ry={4.1*Math.sqrt(level)} fill={water} stroke="none" /><path d="M-10 1 Q-6 2 -2 1" stroke="#f1efd5" stroke-width="1.2" fill="none" opacity={level} />{/if}
{/snippet}
