<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { cube } from './ChickenCouscousFood.svelte';
  import { piece } from './ChickenParmentierFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { pepperRibbon } from './PaprikaCreamPorkStewFood.svelte';
  import { mix, onionDie } from './ZucchiniKitchen.svelte';

  const positions = sites(48);
  export const macaroni = positions.filter(s=>s.i%4!==0);
  export const chicken = positions.filter(s=>s.i%4===0).map((s,i)=>({
    ...s, i, col:i%4, cx:146+(i%4-1.5)*22+(Math.floor(i/4)===1?2:0),
    cy:120+(Math.floor(i/4)-1)*13, fx:146+82*s.x, fy:118+24*s.y,
    size:i===10?.99:.83+(i%3)*.035
  }));
  export const probePiece = chicken.reduce((best,c)=>c.fy>best.fy ? c : best);
  export const vegetables = sites(42).map(s=>{
    const a = Math.atan2(s.y,s.x);
    const sector = (Math.round(a/(Math.PI/2))+4)%4;
    const ring = .82+.13*(s.i%3)/2;
    return {...s, sector, outerX:Math.cos(a)*ring, outerY:Math.sin(a)*ring,
      mixedX:Math.cos(a+.68)*Math.hypot(s.x,s.y), mixedY:Math.sin(a+.68)*Math.hypot(s.x,s.y)};
  });
  export const shreds = sites(38);
  export const parsley = sites(22);
  export const peppers = [[-53,-4,12],[-19,-10,-20],[19,-13,15],[53,-4,-27],[-33,8,-12],[4,2,23],[31,8,-8]];
  export const seasoning = ['#b54728','#d47332','#8d5835','#b3532d'];
  export { aromatic, dicedChicken, roastedStrip, spicePacket, sauce };
</script>

{#snippet aromatic(i:number,soft:number)}
  {#if i%7<3}<g transform="scale(.60 {.62-.11*soft})">{@render chunk('pepper',1)}</g>
  {:else if i%7<6}<g transform="scale(1 {.97-.19*soft})" opacity={1-.43*soft}>{@render onionDie()}</g>
  {:else}<g transform="scale(.92)">{@render piece('garlic')}</g>{/if}
{/snippet}

{#snippet dicedChicken(brown:number,spice:number,salt:number,cheese=0)}
  {@render cube(brown,.14*spice)}
  {#if spice>0}<g opacity={spice*(1-.28*cheese)} stroke-width="1.7" fill="none">
    <path d="M-6 -3l1.5 -.2m5.4 2.8 1.1 .2 m2 -5.3 1.2 -.1" stroke={seasoning[0]}/>
    <path d="m-1.8 -4.7 1.4 -.3m-5.7 7.6 1.5 -.4m9.3 1.5 1 -.7" stroke={seasoning[2]}/>
  </g>{/if}
  {#if salt>0}<path opacity={salt*(1-.7*brown)} d="m-4.1 -4.9 1.1 -.5m6.3 2.7 .9 .2" fill="none" stroke="#fff8dd" stroke-width="1.4"/>{/if}
  {#if cheese>0}<path d="M-7 0q1.9 2.1 3.2 1.6t3.4 1.1q1.7 1.4 3.1 .1t4.8 -.1" opacity={cheese} fill="none" stroke="#f6c563" stroke-width="1.7"/>{/if}
{/snippet}

{#snippet sauce(cream:number,stock:number,reduced:number,melt:number)}
  {#if cream>0}
    {@const span = Math.sqrt(cream)}
    {@const r = mix(mix(249,231,stock),237,melt)}
    {@const g = mix(mix(237,194,stock),173,melt)}
    {@const b = mix(mix(214,136,stock),70,melt)}
    <g transform="translate({mix(158,146,stock)} 120) scale({span*(.54+.46*stock)*(1-.05*reduced)} {span*(.58+.42*stock)*(1-.09*reduced)})">
      <ellipse rx="94.8" ry="29.8" fill={`rgb(${r} ${g} ${b})`} stroke={`rgb(${r-29} ${g-30} ${b-28})`} stroke-width="1.2"/>
      <path d="M-82 -5 q7 -5 19 -6 m100 31 q13 -2 23 -6 m-95 6 12 1" fill="none" stroke="#fff2bd" stroke-width="1.5" opacity=".8"/>
    </g>
  {/if}
{/snippet}

{#snippet spicePacket()}
  <!-- Torn corner at (0,0), the pivot and outlet for the spice. -->
  <path d="M0 0l-3.5 -6 3.2 -1.5 -.8 -34 -35 -1 -2 43 31 1Z" fill="#df944f" stroke="#825637" stroke-width="1.6"/>
  <path d="m-36 -39 34 .8m-34 34.8 29 1" fill="none" stroke="#b17442" stroke-width="1.6"/>
  <path d="m-32 -32 26 .7 -.6 20 -26 -.9Z" fill="#fff0cb" stroke="none"/>
  <path d="M-27 -17q9.6 -2.7 11 -10 3 -2 5 .3 .7 3.5 -4.5 7.5 -5.2 4.2 -11.5 3.1Z" fill="#c05339" stroke="#93422c" stroke-width="1.1"/>
  <path d="M-15.5 -26.5q2.3 -.5 3.7 1.4l1.5 -1.1q-1 -3 2 -4.5" fill="none" stroke="#718450" stroke-width="2"/>
  <path d="m-4.3 -5.7 2 -1.3 1.9 6.7 -3.4 -.5Z" fill="#84543b" stroke="none"/>
{/snippet}

{#snippet roastedStrip(i:number)}
  {@render pepperRibbon(i)}
  <g transform="scale({i%2?1:-1} 1)" fill="none" stroke="#854a30" stroke-width="1.4">
    <path d="m-14 3 2.1 -1.8 m6.5 -3 2.7 -.35 m11.4 -1.6 1.7 -.9"/>
  </g>
{/snippet}
