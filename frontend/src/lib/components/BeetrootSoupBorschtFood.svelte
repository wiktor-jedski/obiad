<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  import { potatoCube } from './PaprikaCreamPorkStewFood.svelte';
  import { bean } from './EasyWhiteBeanSoupFood.svelte';
  export type Ingredient = 'beet' | 'potato' | 'bean';
  const kinds = ['beet','potato','bean'] as const;
  export const pieces = sites(36).map(s => ({...s, kind:kinds[s.i%3], index:Math.floor(s.i/3)}));
  export type Piece = (typeof pieces)[number];
  export const rad = Math.PI/180;
  export const positions = (s:Piece, turn=0) => ({
    x:53*(s.x*Math.cos(turn)-s.y*Math.sin(turn)),
    y:10.4*(s.x*Math.sin(turn)+s.y*Math.cos(turn))
  });
  export const ruby='#962840';
  export const dillSpots=[[-26,-2,-18],[6,1,7],[30,-5,140]];
  export { beet, beetChunk, morsel, broth, oilDrops };
</script>

{#snippet beet()}
  <path d="M-23 -7C-23 -18 -14 -23 -5 -22Q0 -24 6 -21C22 -24 29 -12 27 1Q25 14 12 20Q6 23 5 27Q2 33 -6 33Q-.5 28 -3 24C-14 20 -24 10 -23 -7Z" fill="#8b304b" stroke="#5d263d" stroke-width="2.3"/>
  <path d="M-5 -21l-5 -9 3 -2 6 10m0 .5 2 -12 4 1 -3 12m2 0 7 -8 3 2 -6 8" fill="#865059" stroke="#65414a" stroke-width="1.7"/>
  <path d="M-18 -9q2 -7 8 -8m-7 11 2 -2m26 20q10 -4 12 -13" fill="none" stroke="#ba6076" stroke-width="2.2"/>
  <path d="M-13 12l5 4m3 2 4 1" fill="none" stroke="#722c46" stroke-width="1.5"/>
{/snippet}

{#snippet beetChunk(i:number, cooked=0)}
  <g stroke="#78233e" stroke-width="1.1">
    <path d={i%2?'M-10 -4L-1 -9 10 -6 11 2 4 9 -9 6Z':'M-11 -3L-2 -10 10 -5 9 6 0 9 -10 5Z'} fill={cooked>.55?'#9c3150':'#a83956'}/>
    <path d={i%2?'M-10 -4L-1 -9 10 -6 2 0Z':'M-11 -3L-2 -10 10 -5 0 0Z'} fill={cooked>.55?'#bc4561':'#d35772'}/>
    <path d={i%2?'M2 0l2 9':'M0 0v9'} fill="none"/>
    <path d="M-6 -4q3 -3 6 -3m-2 2 3 -1" fill="none" stroke="#f18b9a" stroke-width=".9"/>
  </g>
{/snippet}

{#snippet morsel(s:Piece,soft:number)}
  <g transform="rotate({s.angle*.38}) scale({s.kind==='bean'?.65:.54} {s.kind==='bean'?.57:.48-.08*soft})">
    {#if s.kind==='beet'}{@render beetChunk(s.i,soft)}
    {:else if s.kind==='potato'}{@render potatoCube(soft>.68?1:0)}
    {:else}{@render bean(s.i)}{/if}
  </g>
{/snippet}

{#snippet broth(level:number, extraction:number)}
  {@const r=Math.sqrt(level)}
  {#if level>0}
    <g transform="translate({12*(1-r)} {3*(1-r)}) scale({r})">
      <ellipse rx="60.7" ry="15.2" fill={`rgb(${mix(220,150,extraction)} ${mix(186,40,extraction)} ${mix(184,64,extraction)})`} stroke="none"/>
      <path d="M-55 -2q5 -4 14 -5m-2 16q9 3 19 3 M32 -10q8 1 11 3m1 14 9 -3" stroke={extraction>.55?'#d86c7d':'#f2ded7'} stroke-width="1.2" fill="none"/>
    </g>
  {/if}
{/snippet}

{#snippet oilDrops(amount:number, turn=0)}
  {#each [[-26,3],[8,-6],[27,6],[-4,3]] as v,i (v)}
    {@const portion=Math.min(1,Math.max(0,amount-i))}
    {#if portion>0}<g transform="translate({v[0]*Math.cos(turn)-v[1]*3.5*Math.sin(turn)} {v[0]*.24*Math.sin(turn)+v[1]*Math.cos(turn)}) scale({portion})" fill="#e6af51" stroke="#efc170" stroke-width=".55">
      <ellipse rx="4.7" ry="1.15"/><ellipse cx="6.6" cy="1.4" rx="1.15" ry=".59"/>
    </g>{/if}
  {/each}
{/snippet}
