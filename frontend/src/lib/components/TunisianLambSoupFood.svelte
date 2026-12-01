<svelte:options namespace="svg" />
<script module lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { spinach } from './ChickenGratinFood.svelte';
  import { onionBit } from './CarbonadaCriollaFood.svelte';
  import { paste as puree } from './OssobucoFood.svelte';
  import { pea, paste as harissa } from './ChickenCouscousFood.svelte';
  import { seasoning } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { elbow } from './MacaroniPieFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';

  export { casserole, fat, bite, dose };
  export const cx=132, cy=112, bx=265, by=123, bs=.61;
  export const centers=[89,117,146,174];
  export type Kind='lamb'|'spinach'|'onion'|'garlic'|'pea'|'macaroni';
  export type Piece={i:number; kind:Kind; x:number; y:number; angle:number; size:number};
  export const lamb=centers.flatMap((x,j)=>sites(7).map(s=>({i:7*j+s.i,kind:'lamb' as const,
    x:x+14*s.x, y:cy+(j%3===0?10:14)*s.y, angle:s.angle+j*14, size:.66+(s.i%3)*.10})));
  export const veg=sites(38).map((s):Piece=>({i:s.i,kind:s.i%3===0?'spinach':s.i%4===0?'garlic':'onion',
    x:cx+64*s.x,y:cy+15*s.y,angle:s.angle+(s.i%4)*22,size:s.i%3===0?.81:.74}));
  export const peas=sites(19).map((s):Piece=>({i:s.i,kind:'pea',x:cx-62*s.x,y:cy-13*s.y,angle:s.angle,size:1.04}));
  export const pasta=sites(13).map((s):Piece=>({i:s.i,kind:'macaroni',x:cx+59*s.y,y:cy-13*s.x,angle:s.angle*2.7,size:.68}));
  export const spec=['puree','cumin','harissa'] as const;
  export type Spice=typeof spec[number];
  export const piles=[[104,109],[140,116],[163,106]];
  const dust=sites(25);
  const fond=sites(14);
  export function position(s:Piece, turn=0) {
    const dx=s.x-cx, dy=s.y-cy, a=Math.cos(turn), b=Math.sin(turn);
    return [cx+dx*a-4*dy*b,cy+dy*a+dx*b/4];
  }
  export function reserved(s:Piece) {return [bx+.52*(s.x-cx),by+.55*(s.y-cy)-1.4];}
  export function broth(done:number) {return `hsl(${mix(25,20,done)} 60% ${mix(48,41,done)}%)`;}
</script>

{#snippet casserole()}
  <g transform="translate({cx} {cy}) scale(1.24 1.16) translate(-160 -112)"><SoupVessel fill="#635750"/></g>
  {#each fond as s (s.i)}<path d="m{cx+65*s.x} {cy+15*s.y}q3 -1.6 6 -.5" fill="none" stroke="#865f40" stroke-width="1.7"/>{/each}
{/snippet}

{#snippet fat(amount:number, tilt=0)}
  {#if amount>0}
    {@const radius=Math.sqrt(amount)}
    <g transform="translate({cx-(76-67*radius)*tilt} {cy}) scale({radius})">
      <path d="M-67 1C-69 -8 -40 -11 -23 -12Q-2 -18 25 -12C55 -11 70 -6 67 2Q62 12 35 12Q8 19 -17 13Q-45 16 -62 7Z" fill="#d5a856" stroke="#a77d42" stroke-width="1.3"/>
      <path d="M-55 -2q8 -5 22 -6m40 -1 9 .5m14 16q15 -.6 22 -5" fill="none" stroke="#ffe2a1" stroke-width="2.3"/>
    </g>
  {/if}
{/snippet}

{#snippet bite(kind:Kind, done:number, i:number)}
  {#if kind==='lamb'}{@render mince(done)}
  {:else if kind==='spinach'}{@render spinach(done)}
  {:else if kind==='onion'}{@render onionBit(done)}
  {:else if kind==='garlic'}{@render seasoning('garlic',i)}
  {:else if kind==='pea'}{@render pea()}
  {:else}{@render elbow(done,0,.42*done)}{/if}
{/snippet}

{#snippet dose(kind:Spice)}
  {#if kind==='puree'}
    <g transform="scale(.86 .8)">{@render puree()}</g>
  {:else if kind==='cumin'}
    <path d="M-14 3Q-14 .2 -8 -3Q-2 -8 3 -6Q9 -5 14 2Q13 7 0 7Q-12 7 -14 3Z" fill="#a4783e" stroke="#78552f" stroke-width="1.1"/>
    {#each dust as s (s.i)}<ellipse cx={11*s.x} cy={4*s.y+1} rx="1" ry=".65" fill={s.i%3?'#d1a96a':'#724d30'} stroke="none"/>{/each}
  {:else}
    <g transform="scale(1.32)">{@render harissa()}</g>
    <path d="m-8 1 1.3 .4m5.4 -4 1.3 -.5m4.5 5.3 1.7 -.7m1.9 -4.5 1 .3" stroke="#e9b05d" stroke-width="1.6"/>
  {/if}
{/snippet}
