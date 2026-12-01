<svelte:options namespace="svg" />

<script module lang="ts">
  import NoodleNest from './NoodleNest.svelte';
  import { chickenStrip } from './GyrosWithPastaAndVegetablesFood.svelte';
  import { curd } from './ChineseTomatoEggStirFryFood.svelte';
  export { gaiLan, bite, noodle };
  export type Kind = 'chicken' | 'stem' | 'leaf' | 'egg' | 'noodle';
  export type Bit = {kind: Kind; i: number; x: number; y: number; angle: number; key: string};
  function pieces(kind: Kind, coords: number[][]): Bit[] {
    return coords.map(([x,y,angle],i)=>({kind,i,x,y,angle,key:kind+i}));
  }
  export const fry = [...pieces('chicken',[[-39,-6,-12],[4,-9,4],[32,5,-11],[-28,8,7],[0,2,-6]]), ...pieces('stem',[[-63,1,-9],[-52,-8,24],[-20,-9,6],[24,-9,-18],[52,-3,13],[-49,9,-15],[12,11,8],[54,6,-24]])].sort((a,b)=>a.y-b.y);
  export const eggs = pieces('egg',[[19,-4,-10],[34,2,14],[26,8,-9],[45,-4,7]]);
  export const leaves = pieces('leaf',[[-40,-9,-21],[-9,-13,15],[41,-8,-14],[-49,5,21],[14,7,-24],[53,3,26]]);
  export const nests = pieces('noodle',[[-26,-4,9],[24,-3,-9],[0,6,6]]);
  // In the mixed dish the folds, chicken and greens are interleaved, back to front.
  export const meal = [...fry,...eggs,...leaves,...nests].sort((a,b)=>a.y-b.y);
  export function folded(b: Bit) {
    if (b.kind==='egg') return {x:(b.i-1.6)*26,y:b.y+2};
    return {x:b.x,y:b.y};
  }
</script>

<!-- Thick, pale gai lan stalk with a blue-green blade, alternating veins and flower buds. -->
{#snippet gaiLan(buds: boolean)}
  <path d="M0 -4 Q37 -7 67 -4 L85 -1 Q95 -2 105 -9 L109 -6 Q94 3 81 5 Q42 3 1 7Z" fill="#8eb661" stroke="#537e46" stroke-width="1.7" />
  <path d="M3 -1 Q44 -4 73 -1 M12 4 Q43 0 59 1" stroke="#c2d88c" stroke-width="1.6" fill="none" />
  <ellipse rx="3.2" ry="5.1" cy="1.5" fill="#d3e2a5" stroke="#729653" stroke-width="1.2" />
  <path d="M80 0 Q81 -9 93 -10 Q93 -16 107 -13 Q112 -20 124 -15 Q136 -18 144 -11 Q153 -11 161 -4 Q157 2 146 5 Q142 12 128 11 Q120 18 108 11 Q96 14 90 8 Q81 9 80 0Z" fill="#487e58" stroke="#305d45" stroke-width="1.6" />
  <path d="M74 1 Q116 0 155 -5 M96 0 l11 -10 M111 -1 l13 -11 M126 -2 l12 -7 M100 0 l13 8 M118 -2 l14 8 M137 -4 l9 5" fill="none" stroke="#8eb681" stroke-width="1.5" />
  {#if buds}
    <path d="M76 -1 q5 -11 14 -14 m-8 9 0 -7" fill="none" stroke="#6e9859" stroke-width="3" />
    <g fill="#769c61" stroke="#456c4b" stroke-width="1.2"><ellipse cx="82" cy="-14" rx="3.5" ry="4"/><ellipse cx="87" cy="-17" rx="3.6" ry="4.1"/><ellipse cx="93" cy="-16" rx="3.7" ry="4.3"/><ellipse cx="88" cy="-12" rx="3.9" ry="3.5"/></g>
  {/if}
{/snippet}

{#snippet noodle(coat:number,i:number)}
  <g class="ribbons" style:--edge={`hsl(${37-13*coat} ${28+17*coat}% ${59-36*coat}%)`} style:--face={`hsl(${43-17*coat} ${79-25*coat}% ${88-52*coat}%)`}>
    <NoodleNest bend={.83+(i%2)*.17}/>
    <path class="fold" d="M-30 6 Q-21 -10 -12 -6 L2 2 Q11 9 28 -3 L30 1 Q13 14 0 8 L-15 0 Q-19 -2 -26 9Z" stroke-width="1.1" />
    <path d="M-15 0 q-2 -3 2 -6 l4 2 -2 6Z" fill="var(--edge)" stroke="none" />
  </g>
{/snippet}

{#snippet bite(b:Bit,id:string,cook=1,coat=0)}
  {#if b.kind==='chicken'}
    <g transform="scale(.43 .74)">{@render chickenStrip(id,b.i,0,cook)}</g>
    {#if cook>0}<path d="M-6 -.2 q3 -1 6 -.8 m3 1.4 4 -.6" stroke="#ab6d3e" opacity={cook*.75} stroke-width="1.35" fill="none"/>{/if}
  {:else if b.kind==='stem'}
    <path d="M-8 -3 Q-1 -4 8 -3 L9 2 Q0 4 -8 3Z" fill="#8bb561" stroke="#50744a" stroke-width="1.15"/><ellipse cx="-8" rx="2.3" ry="3.1" fill="#cae39d" stroke="#719452" stroke-width=".9"/><path d="M-4 -1.7 h9" fill="none" stroke="#b6d485" stroke-width="1.25"/>
  {:else if b.kind==='egg'}<g transform="scale(.62 .70)">{@render curd(b.i)}</g>
  {:else if b.kind==='leaf'}
    <g transform="scale({1-.10*cook} {1-.38*cook})" stroke-width="1.25" stroke="#355d44">
      <path d="M-15 1 L-12 -7 Q-7 -7 -3 -10 Q4 -8 9 -10 L15 -4 L12 4 Q5 4 2 8 Q-6 7 -12 8Z" fill={`hsl(${128+9*cook} 28% ${43-13*cook}%)`}/>
      <path d="M-12 3 Q-3 -1 13 -3 M-3 0 l3 -7 M3 -2 l6 5" fill="none" stroke={cook?'#81a273':'#aac68c'}/>
    </g>
  {:else}<g transform="scale(1.02 .83)">{@render noodle(coat,b.i)}</g>{/if}
{/snippet}

<style>
  .ribbons :global(path[stroke-width="4.8"]) { stroke:var(--edge); stroke-width:5.7; }
  .ribbons :global(path[stroke-width="2.8"]) { stroke:var(--face); stroke-width:3.75; }
  .fold { fill:var(--face); stroke:var(--edge); }
</style>
