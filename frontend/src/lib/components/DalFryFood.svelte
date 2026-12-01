<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  import { bay } from './OssobucoFood.svelte';
  import { cilantro, masala } from './BengaliChickenCurryWithPotatoesFood.svelte';
  export { splitPea, heap, dal, seed, aromatic, finishedSeasoning, naan };
  export const pulses=sites(57);
  export const aromatics=sites(29);
  export const herbBits=sites(17);
  export const seeds=sites(36);
  const texture=sites(43);
  const blisters=[[-28,4,5,3],[-24,-6,4,2],[-16,11,7,3],[-12,-11,6,3],[-6,0,9,4],[4,12,4,2],[9,-14,4,2],[14,-5,6,3],[23,4,7,3],[32,-8,4,3],[36,0,3,1.8]];
  export const dalColor=(seasoned:number)=>`hsl(${mix(44,30,seasoned)} 77% ${mix(61,56,seasoned)}%)`;
</script>

{#snippet splitPea(i:number,plump:number)}
  <g transform="scale({1+.25*plump} {1+.26*plump})" stroke-width=".7">
    <path d="M-4.9 .1Q-5.3 -2.6 -2.1 -3.4Q1.5 -4.1 4.3 -1.9Q6 .2 3.6 2.2Q.5 4.1 -2.9 2.9Q-4.3 2.3 -4.9 .1Z" fill={['#efbf49','#eeb541','#f6cc61'][i%3]} stroke="#ac863c"/>
    <path d="M-3.5 -.6Q-1.6 -2.6 1.4 -2.2" fill="none" stroke="#ffe49a" stroke-width="1"/>
  </g>
{/snippet}
{#snippet heap(x:number,y:number,rx:number,ry:number,plump:number,size:number)}
  {#each pulses as s (s.i)}
    <g transform="translate({x+rx*s.x} {y+ry*s.y}) rotate({s.angle*.56}) scale({size})">{@render splitPea(s.i,plump)}</g>
  {/each}
{/snippet}

<!-- A local 60 x 15 surface fits the shared pot rim. Soft yellow split peas and specks of the tomato tadka remain visible. -->
{#snippet dal(seasoned:number,turn=0)}
  <ellipse rx="60" ry="14.9" fill={dalColor(seasoned)} stroke="none"/>
  {#each texture as s (s.i)}
    {@const dx=s.x*Math.cos(turn)-s.y*Math.sin(turn)}
    {@const dy=s.x*Math.sin(turn)+s.y*Math.cos(turn)}
    <g transform="translate({55*dx} {11*dy}) rotate({s.angle*.44})">
      {#if s.i%3===0}
        <path d="M-3.7 -.4q.8 -2.3 4.3 -1.9q3.2 .1 3.4 1.8q-.6 2.3 -4 2.2q-3 .2 -3.7 -2.1Z" fill="#f3c45d" stroke="#c58e3b" stroke-width=".6"/>
      {:else}
        <path d="M-2.6 .8q2.2 -1.7 5.2 -.8" stroke="#efbd5f" fill="none" stroke-width="1.3"/>
      {/if}
      {#if seasoned>0 && s.i%3!==0}
        <g opacity={seasoned}>
          {#if s.i%4===0}<ellipse rx="2.3" ry=".7" fill="#795435" stroke="none"/>
          {:else if s.i%4===1}<path d="m-1.8 .8 .6 -1.9 1.2 .5 .8 -.8 .8 1.3 -1 1.2Z" fill="#63783c" stroke="none"/>
          {:else}<path d="M-2.6 -.4q2 -2.2 4.8 -.7l.8 1.4q-3.2 1.7 -5.6 -.7Z" fill="#c66137" stroke="none"/>{/if}
        </g>
      {/if}
    </g>
  {/each}
  <path d="M-50 -2q4 -3 12 -3.8M18 10q8 .3 16 -2.1M-22 8q4 1 8 .8" stroke="#ffe096" stroke-width="1.3" fill="none"/>
{/snippet}

{#snippet seed(i:number)}
  {#if i%2}
    <circle r="1.75" cy="-.1" fill="#4c4031" stroke="#302f29" stroke-width=".7"/><circle cx="-.55" cy="-.7" r=".53" fill="#a29470" stroke="none"/>
  {:else}
    <path d="M-4 .3Q-2.4 -2.1 .9 -1.7Q3.5 -1.5 4.1 -.7Q2.7 1.4 -.8 1.7Q-3 1.6 -4 .3Z" fill="#ae7c3d" stroke="#694e31" stroke-width=".8"/>
    <path d="M-2.5 .35Q.3 -.95 2.8 -.8" stroke="#dfb56b" stroke-width=".7" fill="none"/>
  {/if}
{/snippet}
{#snippet aromatic(i:number)}
  {#if i<2}{@render bay()}
  {:else if i%3===0}
    <path d="M-4.4 1Q-5.3 -3 -1 -4.2Q3.3 -5.3 4.8 -1.1Q5.9 2.9 1.4 4.3Q-3.5 5.3 -4.4 1ZM-2.5 .1Q-2 2.6 .5 2.6Q3.8 2.4 2.8 -.7Q2.2 -3 -1 -2.2Q-2.5 -1.9 -2.5 .1Z" fill="#78a34e" fill-rule="evenodd" stroke="#486d35" stroke-width=".9"/>
    <ellipse cx=".1" cy=".6" rx="1.1" ry=".75" fill="#ebdda7" stroke="none"/>
  {:else}<path d="M-5 1q2 -3 4 -.6t5 -2" fill="none" stroke="#b08a43" stroke-width="2.5"/><path d="M-5 .3q2 -3 4 -.6t5 -2" fill="none" stroke="#f2d594" stroke-width="1.45"/>{/if}
{/snippet}
{#snippet finishedSeasoning()}
  {@render masala(1,.80,1)}
  {#each herbBits as s (s.i)}<g transform="translate({77*s.x} {18*s.y}) scale(.67)">{@render cilantro(s.i,1)}</g>{/each}
  {#each [-1,1] as side (side)}<g transform="translate({side*27} {side*7}) rotate({side*24}) scale(.75)">{@render bay()}</g>{/each}
{/snippet}

{#snippet naan()}
  <path d="M-43 7Q-43 -2 -32 -8Q-21 -12 -10 -19Q.5 -26 15 -23Q32 -24 42 -14Q53 -2 41 10Q31 20 9 21Q-13 22 -28 18Q-38 17 -43 10Z" fill="#c58b4f" stroke="#93623b" stroke-width="1.6"/>
  <path d="M-43 6Q-43 -2 -32 -9Q-21 -13 -10 -20Q.5 -27 15 -24Q32 -25 42 -15Q51 -4 40 7Q31 16 8 18Q-16 20 -29 15Q-40 14 -43 6Z" fill="#eed09c" stroke="#b6844e" stroke-width="1.3"/>
  {#each blisters as b,i (b)}<g transform="translate({b[0]} {b[1]}) rotate({(i%3-1)*17}) scale({b[2]} {b[3]})" stroke="none"><path d="M-1 0Q-.9 -1 -.1 -1T1 -.1Q.8 .8 -.1 .8T-1 0Z" fill={i%3?'#cc9456':'#b57842'}/><path d="M-.7 -.3Q-.3 -1 .4 -.65L.3 -.1Q-.3 -.35 -.7 .1Z" fill={i%2?'#9b6239':'#b07543'}/></g>{/each}
  <path d="M-37 6q1 -3.5 4.5 -5.3m26 -15q6 -4 11 -3M24 13q6 -2 9 -4" stroke="#fff0c8" stroke-width="2.1" fill="none"/>
{/snippet}
