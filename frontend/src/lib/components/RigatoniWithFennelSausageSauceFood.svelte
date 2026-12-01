<svelte:options namespace="svg" />
<script module lang="ts">
  import {sites} from './MejadraKitchen.svelte';
  import {mix} from './ZucchiniKitchen.svelte';
  import {oliveFace} from './ChickenParmentierFood.svelte';
  export {coin, link, seed, tube, garlicWafer, crumb, pesto, tomato, vegetable, sauce, dressed, pastaBed};
  export const sausages=[[-62,-5,-16],[-28,-15,21],[12,-13,-10],[52,-9,24],[-41,10,14],[1,8,-14],[40,13,16]];
  export const pasta=sites(28).sort((a,b)=>a.y-b.y);
  export const seeds=sites(31), veg=sites(32), olives=sites(9), tomatoes=sites(21);
  const flecks=sites(21);
</script>
{#snippet link()}
  <path d="M-53 3Q-55 -6 -45 -11Q-16 -23 28 -12Q48 -8 52 1Q57 10 46 15Q40 18 31 14Q-9 0 -41 13Q-52 17 -53 3Z" fill="#ce8b77" stroke="#8f5d4c"/>
  <path d="M-43 -6Q-15 -18 13 -11M24 -8l9 3" fill="none" stroke="#e8b99a" stroke-width="3"/>
  <path d="M-52 2l-4 -1 1 4 4 -1M52 5l4 4-2 -6Z" fill="#bb816a" stroke="#8f5d4c" stroke-width="1.1"/>
{/snippet}
{#snippet coin(brown=0)}
  <g stroke="#815241" stroke-width="1.1">
    <path d="M-13 -2Q-8 -10 3 -8Q11 -7 13 -2L13 3Q10 10 -3 9Q-14 8 -13 1Z" fill={`rgb(${mix(185,132,brown)} ${mix(120,74,brown)} ${mix(97,51,brown)})`}/>
    <ellipse cy="-2" rx="13.1" ry="7.4" fill={`rgb(${mix(229,183,brown)} ${mix(165,105,brown)} ${mix(144,64,brown)})`}/>
    <path d="m-8 -2 2 -1.5 2 1 -2 1.5Zm9 -2 2 -1 2 1.4 -2 1ZM3 1l2 -.6 1 1.7-2 1Z" fill="#f2d2a3" stroke="none"/>
    <path d="m-3 -5 1 .8m-2 6 2 -1m10 -4 -1.4 1" stroke="#88683c" stroke-width="1.4"/>
    {#if brown>0}<path d="M-9 -4q5 -4 9 -3m4 10 4 -2" fill="none" stroke="#75492e" stroke-width="2.3" opacity={brown}/>{/if}
  </g>
{/snippet}
{#snippet seed(brown=0,broken=false)}
  {#if broken}<path d="m-3 -.5 2.4 -1.7 1.6 1.1 -1.3 2.3Zm5 .5 2.2 -.8 -.5 2Z" fill="#b58a4e" stroke="#796941" stroke-width=".65"/>
  {:else}<path d="M-4 1Q-3 -1.8 2 -2Q5 -2 4 -1Q2 2 -3.1 2Z" fill={`rgb(${mix(157,171,brown)} ${mix(157,125,brown)} ${mix(94,71,brown)})`} stroke="#756844" stroke-width=".8"/><path d="m-2.6 .8 5 -2" stroke="#dacf99" fill="none" stroke-width=".7"/>{/if}
{/snippet}
{#snippet garlicWafer()}
  <ellipse rx="7.7" ry="3.8" fill="#f4e3b4" stroke="#b69b74" stroke-width="1"/><path d="M-4.8 .5q2.2 -1.4 4.3 -1" fill="none" stroke="#d8c397" stroke-width="1"/>
{/snippet}
{#snippet tube(soft=1,gloss=0)}
  <g transform="scale({.86+.14*soft} {.84+.16*soft})" stroke-width="1.15">
    <path d="M-11 -5Q-14 -4 -13 1Q-12 5 -9 5L10 4Q13 4 13 -2Q13 -6 9 -6Z" fill={soft>.5?'#e7b963':'#d99b42'} stroke="#9b6f36"/>
    <path d="m-9 -3 16 -1m-15 3 15 -.8m-15 3 15 -.8" stroke="#f9d991" stroke-width="1" fill="none"/>
    <ellipse cx="10" cy="-1" rx="3.2" ry="5" fill="#966332" stroke="#f7d58d" stroke-width="1.6"/>
    <path d="m-9 -4 9 -.5" stroke="#fff2bd" stroke-width="1.6" opacity={gloss}/>
  </g>
{/snippet}
{#snippet vegetable(i:number,soft=0)}
  <path d={i%2?'M-6 0Q-4 -5 2 -4L6 -1Q4 4 -3 4Z':'M-5 -2l5 -2 5 2 -1 5 -5 1 -4 -2Z'} fill={`rgb(${mix(i%2?217:241,i%2?178:223,soft)} ${mix(i%2?226:230,i%2?106:158,soft)} ${mix(i%2?173:187,i%2?52:78,soft)})`} stroke={soft>.5?'#946139':'#a58b60'} stroke-width="1"/>
  <path d={i%2?'M-4 1q2 -3 6 -3':'m-3 -2 3 1 2 -1'} stroke={soft>.5?'#dca95e':'#f3edc8'} fill="none" stroke-width="1"/>
{/snippet}
{#snippet tomato(i:number)}
  <path d={i%2?'M-6 -2l3 -3 6 1 3 4 -4 4 -6 -1Z':'M-5 0l1 -4 6 -1 4 3 -2 5 -6 1Z'} fill={i%2?'#ce5c3c':'#b84731'} stroke="#954331" stroke-width="1"/><path d="m-2 -2 3 -.5" stroke="#ed9672" stroke-width="1.2"/>
{/snippet}
{#snippet crumb(i:number)}
  <path d={i%2?'M-4 -.6l1 -3 4 -1 3 3 -1 4 -5 .5Z':'M-4 1l1 -4 3 1 2 -2 3 4 -2 3 -4 .5Z'} fill={i%2?'#e9d39b':'#f5e1ac'} stroke="#ae9566" stroke-width=".9"/><path d="m-1 -2 2 1" stroke="#fff4d0"/>
{/snippet}
{#snippet pesto(green=1)}
  <path d="M-24 2Q-25 -5 -18 -6Q-16 -11 -9 -9Q-5 -15 2 -11Q9 -13 13 -8Q20 -9 20 -4Q28 -3 24 3Q21 8 11 8Q1 13 -7 8Q-21 11 -24 2Z" fill={`rgb(${mix(194,89,green)} ${mix(168,132,green)} ${mix(117,57,green)})`} stroke={green>.5?'#48683b':'#998157'} stroke-width="1.5"/>
  {#each flecks as s (s.i)}<path transform="translate({20*s.x} {7*s.y-1}) rotate({s.angle})" d="m-1.6 0 1.6 -1.7 2.5 1.2 -1.4 1.5Z" fill={s.i%4===0?'#ead6a1':s.i%3?(green>.5?'#7b9955':'#d9c18c'):(green>.5?'#3f6b3d':'#967650')} stroke="none"/>{/each}
{/snippet}
{#snippet sauce(thick=1,withOlives=true)}
  <ellipse rx={90-5*thick} ry={28-3*thick} fill={thick>.5?'#a84430':'#bc5239'} stroke="#933d2e" stroke-width="1.4"/>
  {#each tomatoes as s (s.i)}<g transform="translate({77*s.x} {21*s.y}) rotate({s.angle})">{@render tomato(s.i)}</g>{/each}
  {#each veg as s (s.i)}{#if s.i%3===0}<g transform="translate({78*s.x} {21*s.y}) rotate({s.angle}) scale(.67)">{@render vegetable(s.i,1)}</g>{/if}{/each}
  {#each sausages as s (s)}<g transform="translate({s[0]} {s[1]}) rotate({s[2]}) scale(.94)">{@render coin(1)}</g>{/each}
  {#if withOlives}{#each olives as s (s.i)}<g transform="translate({76*s.x+5} {20*s.y}) rotate({s.angle+50}) scale(.54 .66)">{@render oliveFace()}</g>{/each}{/if}
{/snippet}
{#snippet pastaBed(gloss=1)}
  {#each pasta as s (s.i)}<g transform="translate({54*s.x} {13*s.y-3*(1-s.x*s.x)}) rotate({s.angle}) scale(.88)">{@render tube(1,gloss)}</g>{/each}
{/snippet}
{#snippet dressed(amount=1,green=1)}
  {@render pastaBed()}
  {#if amount>0}<g transform="translate(0 -5) scale({.59*Math.sqrt(amount)} {.58*Math.sqrt(amount)})">{@render sauce()}</g>{/if}
  {#if green>0}<g transform="translate(4 -12) scale({.75*Math.sqrt(green)})">{@render pesto()}</g>{/if}
{/snippet}
