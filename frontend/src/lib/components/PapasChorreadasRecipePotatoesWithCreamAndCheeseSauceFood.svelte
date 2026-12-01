<svelte:options namespace="svg" />

<script module lang="ts">
  import { plate } from './PierogiFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';

  export { potato, peeledBand, servingDish, vegetable, sauce, flecks, coating };
  export const tuber = 'M-23 -1 C-24 -9 -17 -16 -9 -17 C-3 -19 2 -16 8 -16 C17 -16 23 -10 23 -2 C25 6 18 13 10 15 C4 18 -1 15 -7 16 C-16 16 -22 10 -23 4Z';
  export const inPot = [[-38,-5],[-13,-7],[13,-7],[39,-4],[-41,4],[-15,6],[12,6],[40,4]];
  export const onDish = [[97,132],[135,122],[178,120],[218,130],[89,147],[130,153],[171,145],[207,150]];
  export const twist = [-14,12,-7,19,14,-10,8,-17];
  export const vegetables = sites(38);
  export const herbs = sites(25);
  export const dairy = '#fff1d2';
  export const finished = '#edbb84';
  export const cookingWater = '#b7c8b3';
  const fleckSites = sites(18);
  export function project(x:number,y:number,a:number,s:number,dx:number,dy:number) {
    const r=a*Math.PI/180;
    return [x+s*(dx*Math.cos(r)-dy*Math.sin(r)),y+s*(dx*Math.sin(r)+dy*Math.cos(r))];
  }
</script>

{#snippet peeledBand()}
  <path d="M-6 -16 Q-9 -10 -11 -3 Q-15 5 -11 11 Q-9 15 -5 16 L4 15 Q-2 9 2 3 Q7 -3 8 -9 Q10 -13 8 -16 Q2 -16 -1 -17Z" fill="#f5daa0" stroke="#c49467" stroke-width=".85" />
  <path d="M-2 -13 Q-1 -8 -5 -2 M-7 6 q-.5 3 2 5" fill="none" stroke="#ffeac0" stroke-width="1.7" />
{/snippet}
{#snippet potato(peeled=true)}
  <path d={tuber} fill="#b4584e" stroke="#793e38" stroke-width="1.75" />
  <path d="M-20 1 Q-16 12 -6 12 Q2 11 8 12 Q18 10 21 3 Q19 12 10 15 Q3 18 -7 15 Q-18 17 -20 6Z" fill="#964c43" stroke="none" />
  <path d="M-18 -6 q2 -4 6 -5 M12 -11 l2 .6 M17 0 l1 .3 M-15 5 l1 .3" fill="none" stroke="#dc9072" stroke-width="1.6" />
  <path d="M-18 -3 l1 .4 M13 6 l1.6 -.5 M8 10 l.8 -.5 M-11 0 l.8 -.5" fill="none" stroke="#743f37" stroke-width="1.3" />
  {#if peeled}{@render peeledBand()}{/if}
{/snippet}
{#snippet servingDish()}
  <g transform="translate(156 142) scale(1.92 2.12)">{@render plate()}</g>
{/snippet}
{#snippet vegetable(i:number,soft:number)}
  {#if i%3!==0}
    <g transform="scale({.82-.10*soft} {.82-.29*soft})">{@render chunk('tomato')}
      <path d="M-8 -3 Q-2 -7 5 -4 Q8 -1 6 3 Q2 5 -7 3Z" fill="#dc7650" opacity={.70*soft} stroke="none" />
    </g>
  {:else}
    {@const bulb=i%9===0}
    <path d="M-12 -2 Q-6 {-3+4*soft} 10 {-3-soft} l2 1 -1 4 Q3 {3+4*soft} -11 3Z" fill={bulb?'#dce4ae':`hsl(${108-21*soft} 32% ${48-4*soft}%)`} stroke={bulb?'#9ca677':'#506d43'} stroke-width="1.1" />
    <path d="M-8 0 Q1 {1+4*soft} 8 -1" fill="none" stroke={bulb?'#fcf4cd':'#9ab26c'} stroke-width="1.1" />
    <ellipse cx="-11" cy=".6" rx="1.4" ry="2.35" fill={bulb?'#bbca8d':'#3e623d'} stroke={bulb?'#f1edcd':'#a0b475'} stroke-width="1" />
  {/if}
{/snippet}
{#snippet flecks(w:number,h:number)}
  {#each fleckSites as s (s.i)}
    <g transform="translate({w*s.x} {h*s.y}) rotate({s.angle})">
      {#if s.i%3===0}<path d="m-2.7 -.7 3.9 -1.2 1.6 1.1 -1.3 1.6 -3.2 .2Z" fill="#688153" stroke="none" />
      {:else if s.i%3===1}<path d="m-3 -1.1 3.7 -1.4 2.5 1 -.4 2.4 -4.7 .6Z" fill="#cd775b" stroke="none" />
      {:else}<path d="m-1 0 1.4 -.8 .8 .9 -1.2 .6Z" fill="#806542" stroke="none" />{/if}
    </g>
  {/each}
{/snippet}
{#snippet sauce(cream:number,melt:number)}
  <g stroke-width="1.3">
    <path d="M-88 0 C-87 -13 -50 -25 -3 -25 Q46 -27 76 -14 Q99 -4 85 8 Q67 24 11 25 Q-38 28 -69 17 Q-88 11 -88 0Z" fill={`hsl(${mix(12,31,cream)} ${mix(54,73,cream)}% ${mix(54,78,cream)-4*melt}%)`} stroke={cream>.5?'#be9469':'#aa644c'} />
    <path d="M-76 -1 q8 -8 26 -11 M40 15 q17 -2 27 -8 M-29 17 q10 2 17 1" fill="none" stroke={cream>.5?'#f6d6a5':'#eaa17c'} stroke-width={1.6+.6*melt} />
  </g>
{/snippet}
{#snippet coating()}
  <path d="M-22 -3 Q-20 -13 -10 -16 Q-2 -18 6 -15 Q17 -17 22 -6 Q25 -1 21 2 Q17 1 17 6 Q17 10 14 9 Q11 9 12 4 Q12 1 8 2 Q2 6 -1 2 Q-5 -.4 -8 4 Q-12 9 -15 5 Q-16 2 -18 2 Q-23 3 -22 -3Z" fill={finished} stroke="#bb8963" stroke-width="1.2" />
  <path d="M-18 -6 q6 -6 12 -6 M0 -13 q4 1 7 .1" fill="none" stroke="#ffe0ad" stroke-width="1.5" />
  <g transform="translate(0 -6) scale(.83)">{@render flecks(22,9)}</g>
{/snippet}
