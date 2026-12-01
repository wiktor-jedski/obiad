<svelte:options namespace="svg" />

<script module lang="ts">
  import { crown, stalkPiece } from './BroccoliCreamSoupFood.svelte';
  import { sites } from './MejadraKitchen.svelte';

  export { morsel, sauceSurface, almond };
  export const water = '#b4c6a9';
  export const cream = '#f6e8ca';
  export type Kind = 'pasta' | 'floret' | 'stem';
  const portion: {kind:Kind; x:number; y:number; angle:number}[] = [
    {kind:'pasta',x:-28,y:-8,angle:-18}, {kind:'floret',x:-4,y:-9,angle:16},
    {kind:'pasta',x:20,y:-7,angle:18}, {kind:'stem',x:-41,y:-3,angle:-12},
    {kind:'floret',x:42,y:0,angle:22}, {kind:'floret',x:-46,y:4,angle:-25},
    {kind:'stem',x:5,y:1,angle:6}, {kind:'pasta',x:-19,y:5,angle:8},
    {kind:'pasta',x:16,y:7,angle:-14}, {kind:'stem',x:32,y:8,angle:19},
  ];
  const potSites = sites(portion.length*2);
  export const bites = [0,1].flatMap(dish => portion.map((v,j) => {
    const i = dish*portion.length+j, site = potSites[(i*7)%potSites.length];
    return {...v, dish, j, i, x:dish?-v.x:v.x, angle:dish?-v.angle:v.angle, sx:site.x, sy:site.y};
  })).sort((a,b)=>a.sy-b.sy);
  export const vegetables = bites.filter(v=>v.kind!=='pasta');
  export const tortellini = bites.filter(v=>v.kind==='pasta');
  export const dishes = [84,235];
  export const plateY = (i:number) => 133+14*i;
</script>

{#snippet morsel(kind:Kind, cooked=1, coated=0)}
  {#if kind==='pasta'}
    <!-- The folded triangle wraps back on itself; the hole between the joined tips stays open. -->
    <g transform="scale({.91+.09*cooked} {.79+.21*cooked})" stroke-width="1.15">
      <path d="M-12 1 Q-11 -5 -5 -9 L-1 -13 Q2 -13 3 -10 Q6 -8 10 -7 Q14 -5 14 0 Q16 5 10 8 Q3 12 -5 9 Q-13 8 -12 1Z M-4 3 C-4 6 4 7 6 4 Q7 2 4 1 L0 2 Q-2 0 -4 3Z" fill-rule="evenodd" fill={`hsl(${41+2*cooked} 80% ${65+7*cooked}%)`} stroke="#a57939" />
      <path d="M-11 0 Q-8 -7 -3 -9 Q0 -11 1 -11 Q1 -6 6 -4 Q11 -2 12 1 Q6 -1 3 0 Q0 -2 -3 1 Q-6 2 -7 4 Q-10 4 -11 0Z" fill="#f2cb78" stroke="#c69649" />
      <path d="M-12 1 Q-10 5 -5 5 Q-2 6 2 8 Q-1 11 -7 8 Q-11 7 -12 4Z M13 0 Q10 4 6 4 L3 7 Q8 8 12 5Z" fill="#e6b866" stroke="#b78a45" stroke-width=".9" />
      <path d="M-8 -3 Q-5 -7 -2 -8 M-8 7 L-5 8" stroke="#ffebaa" fill="none" stroke-width="1.65" />
      {#if coated>0}<path d="M-10 -2 Q-7 -6 -3 -7 Q0 -8 3 -6 L6 -4 Q3 -5 0 -4 L-3 -3 Q-6 -3 -7 -1 L-9 1Z" fill="#fff1cd" stroke="#ddc699" stroke-width=".65" opacity={coated*.88} />{/if}
    </g>
  {:else if kind==='floret'}
    <g transform="scale(.7)">{@render crown(cooked)}
      {#if coated>0}<path d="M-13 -10 Q-11 -15 -8 -13 Q-5 -18 -1 -14 Q2 -16 5 -12 Q2 -13 1 -10 Q1 -8 -2 -10 Q-4 -12 -6 -9 Q-9 -10 -10 -8Z" fill="#f1e2b9" stroke="#c1bd8b" stroke-width=".8" opacity={coated*.86} />{/if}
    </g>
  {:else}
    <g transform="scale(.93)">{@render stalkPiece()}{#if coated>0}<path d="M-5 -3 L1 -6 L5 -4 L0 -1Z" fill="#f2e5bf" stroke="none" opacity={coated*.88} />{/if}</g>
  {/if}
{/snippet}

{#snippet sauceSurface(color:string, rich=1)}
  <ellipse rx="80.6" ry="18.4" fill={color} stroke="#bcaa82" stroke-width="1.25" />
  <path d="M-65 -4 Q-53 -10 -31 -10 M24 13 Q40 12 49 7" fill="none" stroke="#fff6d8" stroke-width="1.9" opacity={.5+.45*rich} />
{/snippet}

{#snippet almond()}
  <path d="M-6.5 1 Q-4 -5 2 -5 Q6 -5 7 -2 Q6 2 0 4 Q-4 5 -6.5 3Z" fill="#ddc397" stroke="#a78359" stroke-width=".95" />
  <path d="M-6.3 1 Q-3 -4 2 -4.5 Q6 -5 6.4 -2.6 Q5 .6 -.3 2.8 Q-4 4.1 -6.3 2.3Z" fill="#f9ebce" stroke="none" />
  <path d="M-3.8 1.4 L2 -2" fill="none" stroke="#e1cfa9" stroke-width=".7" />
{/snippet}
