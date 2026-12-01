<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { bowl, ease, mix } from './ZucchiniKitchen.svelte';
  import { pulp, slip } from './BainganBhartaFood.svelte';
  import { fruit, flesh } from './GrilledEggplantWithCoconutMilkFood.svelte';
  export { eggplant, half, dip, dipBowl, herbBit };
  export const boardSites=[[102,99],[212,99],[102,145],[212,145]];
  export const punctures=[[-20,-5],[6,-7],[30,3]];
  export const fibers=sites(32);
  export const herbs=sites(32);
  export const arch=(v:number)=>Math.sin(Math.PI*v);
</script>

{#snippet eggplant(id:string,cooked:number,marks=3,roll=0)}
  {@render fruit(id,cooked)}
  {#each punctures as xy,j (xy)}
    <g opacity={(1-cooked)*Math.max(0,Math.cos(roll))}>{@render slip(xy[0],xy[1]+6*Math.sin(roll),ease(marks,j,j+.2))}</g>
  {/each}
{/snippet}

<!-- The face is hinged along the knife seam, not a smaller replacement fruit. -->
{#snippet half(id:string,h:number,open:number)}
  {@const sign=h?1:-1}
  <g clip-path="url(#{id}-side{h})"><use href="#{id}-burnt"/></g>
  {#if open>0}
    <g transform="translate(0 {-4+sign*open*2}) scale(1 {.50*open}) translate(0 4)">
      <path d={flesh} fill="#796047" stroke="#45382e" stroke-width="3.4"/>
      <use href="#{id}-flesh"/>
      <path d="M-36 -6q13 -4 23 -2m22 13q17 7 28 2" fill="none" stroke="#c9ad78" stroke-width="1.7"/>
    </g>
  {/if}
{/snippet}

{#snippet herbBit(i:number)}
  <path d={i%3?'M-3.1 -.3l1.5 -2 2.5 1 1.4 1.8-2.8 1.1Z':'M-2 -.7l1.3 -2 1.5 1 .9 -.4 1.2 1.9-2.8 1.7Z'} fill={i%5?'#527c43':'#4b8960'} stroke="#3f603a" stroke-width=".55"/>
{/snippet}

<!-- Large soft fibers flatten into a textured cream; seeds and tiny chunks remain visible. -->
{#snippet dip(mashed:number,whisked=0,yogurt=0,herbed=0,turn=0)}
  <path d="M-63 2 Q-66 -5 -52 -8 Q-46 -14 -29 -12 Q-20 -17 -7 -15 Q7 -19 20 -14 Q34 -16 43 -10 Q56 -11 61 -5 Q70 1 59 6 Q53 11 39 10 Q28 15 15 12 Q0 16 -14 13 Q-29 15 -39 10 Q-54 12 -63 2Z" fill={`hsl(${41-5*whisked} ${39-4*yogurt}% ${63+7*mashed+4*whisked+7*yogurt}%)`} stroke="#a58e64" stroke-width="1.35"/>
  {#each fibers as s (s.i)}
    {@const a=.70*turn}
    {@const x=53*(s.x*Math.cos(a)-s.y*Math.sin(a))}
    {@const y=9.7*(s.x*Math.sin(a)+s.y*Math.cos(a))-1}
    <g transform="translate({x} {y}) rotate({s.angle*.22+turn*10})">
      {#if mashed<1}<g opacity={1-mashed} transform="scale({.97-.2*mashed} {.9-.34*mashed})">{@render pulp(s.i)}</g>{/if}
      {#if mashed>0}<g opacity={mashed}><path d="M-4 1q2 -2.6 5 -1.7t4 -.8" stroke="#b69b74" fill="none" stroke-width="1.1"/>{#if s.i%3===0}<ellipse cx=".8" cy="1.8" rx="1.6" ry=".78" fill="#f6e5bb" stroke="none"/>{/if}</g>{/if}
    </g>
  {/each}
  {#each herbs as s (s.i)}
    {#if herbed>0}
      {@const a=.75*turn}
      <g transform="translate({mix(-15+s.x*15,54*(s.x*Math.cos(a)-s.y*Math.sin(a)),herbed)} {mix(-2+s.y*3,11*(s.x*Math.sin(a)+s.y*Math.cos(a)),herbed)}) rotate({s.angle+turn*15}) scale(.79)">{@render herbBit(s.i)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet dipBowl(mashed:number,whisked=0,yogurt=0,herbed=0,turn=0)}
  {@render bowl()}{@render dip(mashed,whisked,yogurt,herbed,turn)}
{/snippet}
