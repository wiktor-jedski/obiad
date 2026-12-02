<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { prawn } from './KungPoPrawnsFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { openChilli } from './NuttyChickenCurryFood.svelte';
  import { onionBit } from './RadishPieFood.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  export { pea, pod, puree, fritter, tomatoDie, filling, shrimpBite, pocket, lip };
  export const flecks=sites(35);
  export const shrimpSites=[[-49,-5,-16],[-16,-12,6],[24,-10,17],[53,3,36],[-23,9,-3],[17,9,-21]];
  export const tomatoes=sites(17), herbs=sites(24);
  export const plateSites=[[88,124,-14],[150,105,6],[185,146,11]];
  const rough='M-17 1Q-19 -5 -15 -9L-13 -13Q-9 -15 -6 -14L-1 -17Q3 -18 7 -15L12 -14Q16 -12 16 -8Q20 -5 19 0L17 4Q18 9 14 12L9 14Q6 17 2 15L-3 17Q-8 17 -11 14L-15 12Q-19 10 -17 5Z';
</script>

{#snippet pea()}
  <path d="M-7 -1Q-7 -5 -2 -5Q2 -6 6 -4Q10 0 5 4Q1 7 -4 5Q-8 4 -7 -1Z" fill="#efe1b8" stroke="#b59d70" stroke-width="1.05"/>
  <path d="M-4 -.6Q-3 -3 .4 -2Q3 -1.7 3.3 .2Q2.7 2.8 .8 2.9Q-.6 .2 -2.7 1.8Q-4 1 -4 -.6Z" fill="#484138" stroke="none"/>
  <path d="M2 -3.2l2 .6" fill="none" stroke="#fff6d8" stroke-width="1.2"/>
{/snippet}
{#snippet pod(green:boolean)}<g class:green>{@render openChilli()}</g>{/snippet}
{#snippet tomatoDie(i:number)}
  <g transform="rotate({i*37%55-25})" stroke-width=".95">
    <path d="M-5 -2L0 -4.4 5 -2 5 2.5 0 5 -5 2.3Z" fill="#cb5136" stroke="#9f442f"/>
    <path d="M-4 -1.8L0 -3.8 4.7 -1.9 .1 .3Z" fill="#ef9269" stroke="none"/><path d="M.1 .5V3.9" fill="none" stroke="#aa5338"/>
  </g>
{/snippet}
{#snippet puree(bean:boolean,season=0)}
  <path d="M-50 2Q-50 -3 -42 -4Q-35 -11 -26 -9Q-14 -14 -6 -12Q6 -16 18 -10Q30 -11 37 -6Q48 -6 51 1Q55 8 35 10Q4 16 -30 11Q-51 9 -50 2Z" fill={bean?'#cec794':'#cc937b'} stroke={bean?'#928c65':'#9e6456'} stroke-width="1.5"/>
  <path d="M-42 -.7Q-34 -4 -28 -3Q-17 -9 -6 -7M22 5q12 .5 19 -3" fill="none" stroke={bean?'#e7dfb3':'#e5ad98'} stroke-width="2.2"/>
  {#each flecks as b (b.i)}<path d="m-1.4 0 1.4 -1 1.55 .7 -1.2 .9Z" fill={bean?['#6f7250','#9c9470','#e6dcb1'][b.i%3]:['#aa5c46','#915b74','#f0c990'][b.i%3]} stroke="none" transform="translate({44*b.x} {9*b.y-1}) rotate({b.angle})"/>{/each}
  {#if season>0}{#each tomatoes as b (b.i)}<g transform="translate({41*b.x} {8*b.y-1}) scale(.50)" opacity={season}>{@render onionBit()}</g>{/each}{/if}
{/snippet}
{#snippet fritter(cooked:number, i=0, rounded=1)}
  <g transform="rotate({(i%5-2)*4}) scale({1+.15*(1-rounded)} {1-.20*(1-rounded)})">
    <path d={rough} fill={`hsl(${mix(52,30,cooked)} ${mix(32,67,cooked)}% ${mix(72,52,cooked)}%)`} stroke={`hsl(${mix(50,22,cooked)} 43% ${mix(43,32,cooked)}%)`} stroke-width="1.5"/>
    <path d="M-15 -4Q-12 -13 -3 -13Q1 -16 7 -12Q2 -12 1 -9L-5 -7Q-7 -3 -12 -3Z" fill={cooked>.55?'#f0b968':'#e5dfb1'} stroke="none"/>
    <path d="M-10 10Q-4 14 1 11Q8 14 14 5L15 9Q13 15 6 14Q0 18 -7 14Z" fill={cooked>.55?'#ad642f':'#b0a97b'} stroke="none"/>
    {#each flecks as f (f.i)}{#if f.i%2===0}<path d="m-1.2 .3 1 -1.3 1.6 .7 -.4 1.2Z" transform="translate({15*f.x} {13*f.y}) rotate({f.angle})" stroke="none" fill={cooked>.55?['#9b582d','#f2ca80','#c27c3e'][f.i%3]:['#898b5d','#b69995','#eee4bb'][f.i%3]}/>{/if}{/each}
  </g>
{/snippet}
<!-- A slit exposes the interior, but leaves both ends and the underside joined. -->
{#snippet pocket(open:number)}
  {#if open>0}
    <path d="M-14 .5Q-5 {-9*open} 4 {-7*open}Q10 {-6*open} 14 -.5Q5 {7*open} -3 {6*open}Q-11 {6*open} -14 .5Z" fill="#96633a" stroke="#c79857" stroke-width="2.25"/>
    <path d="M-12 .5Q-4 {-7.6*open} 4 {-5.6*open}Q10 {-5*open} 13 -.5" fill="none" stroke="#efd39a" stroke-width="1.8"/>
  {/if}
{/snippet}
{#snippet lip()}
  <path d="M-14 .5Q-4 9 6 4Q10 3 14 -.5Q9 8 -2 7Q-12 6 -14 .5Z" fill="#edc284" stroke="#ac733b" stroke-width=".85"/>
{/snippet}
{#snippet shrimpBite(cook:number)}{@render prawn(0,cook)}{/snippet}
{#snippet filling(cook:number,turn=0)}
  {#each tomatoes as t (t.i)}<g transform="translate({69*t.x+5*Math.sin(turn)*t.y} {18*t.y}) scale(.88)">{@render tomatoDie(t.i)}</g>{/each}
  {#each shrimpSites as s,i (s)}<g transform="translate({s[0]+7*Math.sin(turn+i)*Math.sin(turn*.5)} {s[1]+2*Math.sin(turn)*Math.cos(i)}) rotate({s[2]+10*Math.sin(turn)}) scale(.48)">{@render shrimpBite(cook)}</g>{/each}
  {#each herbs as h (h.i)}<g transform="translate({68*h.x} {18*h.y}) rotate({h.angle}) scale(.61)">{@render chopped()}</g>{/each}
{/snippet}
<style>
  .green :global(path:first-child){fill:#579044;stroke:#436c38}
  .green :global(path:last-child){fill:#a1bb70;stroke:#759651}
</style>
