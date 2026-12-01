<svelte:options namespace="svg" />
<script module lang="ts">
  import NoodleNest from './NoodleNest.svelte';
  import { fishCube } from './FishSoupUkhaFood.svelte';
  import { limeLeaf } from './BeefRendangFood.svelte';
  import { prawnStage } from './ThaiCurryNoodleSoupFood.svelte';

  export { pakLeaf, noodles, foodDefs, bite, portion };
  export const broth = '#d68d4c';
  export const sides = [-1,1];
  export type Kind = 'noodle' | 'lime' | 'pak' | 'fish' | 'prawn';
  export type Piece = { kind:Kind; n:number; x:number; y:number; angle:number; size:number };
  // Coordinates within a ladleful: the same pieces travel from the saucepan into each bowl.
  export const pieces:Piece[] = [
    {kind:'noodle',n:0,x:-3,y:-8,angle:0,size:.86},
    {kind:'lime',n:0,x:9,y:-9,angle:-10,size:.35}, {kind:'lime',n:1,x:-9,y:8,angle:19,size:.32},
    {kind:'pak',n:0,x:24,y:-5,angle:65,size:.58}, {kind:'pak',n:1,x:-24,y:-3,angle:-62,size:.55},
    {kind:'pak',n:2,x:14,y:4,angle:122,size:.52}, {kind:'pak',n:3,x:-2,y:7,angle:-112,size:.52},
    {kind:'fish',n:0,x:-13,y:-1,angle:-14,size:.68}, {kind:'fish',n:1,x:5,y:-3,angle:4,size:.70},
    {kind:'fish',n:2,x:26,y:2,angle:13,size:.76}, {kind:'fish',n:3,x:-6,y:9,angle:0,size:.85},
    {kind:'prawn',n:0,x:-24,y:5,angle:-23,size:.65}, {kind:'prawn',n:1,x:14,y:7,angle:18,size:.68}
  ];
  export const fish = pieces.filter(b=>b.kind==='fish');
  export const limes = pieces.filter(b=>b.kind==='lime');
  export const courses = pieces.filter(b=>b.kind!=='lime');
  export const panX = (b:Piece,side:number) => side*(34+b.x);
</script>

<!-- Draw each leaf down to its own fleshy stalk, so the two heads can come apart without a leftover base. -->
{#snippet pakLeaf(n:number, soft=0)}
  <path d="M-2 0 Q-6 -3 -5 -12 Q-4 -21 -10 -28 Q-18 -34 -14 -40 Q-19 -47 -12 -50 Q-12 -57 -6 -56 Q-2 -65 4 -59 Q12 -63 13 -54 Q20 -53 16 -45 Q21 -39 13 -32 Q6 -26 5 -19 L5 -8 Q6 -2 2 0Z" fill={`hsl(${109+n*2} 32% ${39+n%3*3-7*soft}%)`} stroke="#40653b" stroke-width="1.7"/>
  <path d="M-3 -1 Q-6 -3 -5 -12 Q-4 -21 -8 -29 Q-2 -24 -2 -32 L0 -49 Q4 -37 2 -30 Q9 -33 12 -39 Q10 -30 5 -24 Q3 -16 6 -8 Q7 -1 2 0Z" fill={`hsl(72 38% ${82-10*soft}%)`} stroke="#99b07c" stroke-width="1.1"/>
  <path d="M0 -44 q-6 -2 -9 -7 M2 -48 q4 -2 7 -6 M-1 -36 q-5 -2 -9 -6 M1 -4 q-1 -8 .6 -15" fill="none" stroke="#a4bd87" stroke-width="1.3"/>
{/snippet}

{#snippet noodles(bend=1)}<g class="brown-noodles"><NoodleNest {bend}/></g>{/snippet}

{#snippet foodDefs(id:string, cooked:number)}
  {@render prawnStage(id,cooked)}
  <defs>
    <clipPath id="{id}-solid"><path d="M-17 -14H8L1 14H-17Z"/></clipPath>
    <clipPath id="{id}-flake"><path d="M8 -14H18V14H1Z"/></clipPath>
  </defs>
{/snippet}

{#snippet bite(id:string,b:Piece,side:number,fishCook:number,pakCook:number,flake:number)}
  <g transform="rotate({side*b.angle}) scale({b.size})">
    {#if b.kind==='noodle'}<g transform="scale(1 .76)">{@render noodles()}</g>
    {:else if b.kind==='lime'}{@render limeLeaf()}
    {:else if b.kind==='fish'}
      {#if flake>0 && side===1 && b.n===3}
        <g clip-path="url(#{id}-solid)">{@render fishCube(false,fishCook)}</g>
        <g transform="translate({5.2*flake} {-1.1*flake}) rotate({-7*flake})"><g clip-path="url(#{id}-flake)">{@render fishCube(false,fishCook)}</g></g>
      {:else}{@render fishCube(false,fishCook)}{/if}
    {:else if b.kind==='pak'}
      <g transform="scale({.91-.09*pakCook} {.72-.13*pakCook}) translate(0 30)">{@render pakLeaf(b.n,pakCook)}</g>
    {:else}<use href="#{id}-prawn"/>{/if}
  </g>
{/snippet}

{#snippet portion(id:string,side:number)}
  {#each pieces as b (b)}<g transform="translate({side*b.x} {b.y})">{@render bite(id,b,side,1,1,1)}</g>{/each}
{/snippet}

<style>
  .brown-noodles :global(path:nth-child(odd)) { stroke: #977044; }
  .brown-noodles :global(path:nth-child(even)) { stroke: #d7b783; }
</style>
