<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { ribbon } from './CabbageAndMincedMeatCasseroleFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { onionDie } from './ZucchiniKitchen.svelte';
  import { sprig } from './BeefPumpkinStewFood.svelte';

  const counts = { aromatic:29, garlic:13, cabbage:40, tomato:14, thyme:2, beef:29 };
  export type Kind = keyof typeof counts;
  export const pile = (Object.keys(counts) as Kind[]).flatMap((kind,k) => sites(counts[kind]).map(s=>{
    const a=1.38*k, c=Math.cos(a), b=Math.sin(a);
    const u=s.x*c-s.y*b, v=s.x*b+s.y*c;
    return {kind, i:s.i, n:counts[kind], key:kind+s.i, u, v, angle:s.angle, lane:Math.min(3,Math.max(0,Math.floor((u+1)*2)))};
  })).sort((a,b)=>a.v-b.v);
  export type Bite = typeof pile[number];
  export { morsel, beefTin, pressedBeef, sauce };
</script>

{#snippet morsel(s:Bite,soft:number,glaze:number)}
  {#if s.kind==='aromatic'}
    <g transform="scale({s.i%2 ? .78 : .90} {(s.i%2 ? .78 : .90)*(1-.18*soft)})" opacity={s.i%2?1:1-.23*soft}>
      {#if s.i%2}{@render chunk('pepper',0,soft)}{:else}{@render onionDie()}{/if}
    </g>
  {:else if s.kind==='cabbage'}
    <g transform="scale({1-.07*soft} {1-.23*soft})">{@render ribbon(s.i,soft)}
      {#if glaze>0}<path d="M-11 0 q3 -1.6 6 .2 t6 .7" stroke="#c78250" opacity={.70*glaze} fill="none" stroke-width="1.3" />{/if}
    </g>
  {:else if s.kind==='garlic'}
    <path d="M-2.5 -.6 l2 -2 2.8 1.1 .7 2 -2.4 1.7 -3 -.8Z" fill="#ebdbad" stroke="#a89266" stroke-width=".8" />
  {:else if s.kind==='tomato'}
    <g transform="scale(.72 {.77-.12*soft})">{@render chunk('tomato')}</g>
  {:else if s.kind==='thyme'}
    <g transform="scale(.83)">{@render sprig(soft)}</g>
  {:else}
    <g transform="scale({(s.i%3===0?-1:1)*(.73+.11*(s.i%5))} {.75+.06*(s.i%4)})" stroke-width="1.1">
      <path d="M-8 1 l1.2 -3.4 3.2 -1.5 2.2 -2.3 4.1 .7 3.2 -.8 1.1 3.1 2.4 1.4 -1.6 3.2 -2.4 .3 -2.2 2 -3.1 -.8 -2.5 1 -2.1 -1.9 -2.7 .1Z" fill={`hsl(${9+7*glaze} ${32+12*glaze}% ${[50,58,53,62][s.i%4]-2*glaze}%)`} stroke="#864e42" />
      <path d="m-5 .3 3.7 -2.1 m1 2.3 4 -2.5 M2 2.8 5 .6" fill="none" stroke="#e9b29b" stroke-width="1.35" />
      <path d="m-3 2 2 -1 m6 -2 1.2 -.7" stroke="#a56653" />
    </g>
  {/if}
{/snippet}

<!-- The keyed, tapered beef tin opens at its wider end; the pressed beef retains this outline. -->
{#snippet beefTin()}
  <path d="M-32 -1 L-27 -43 Q-6 -49 22 -44 L29 -2 24 3 -23 5Z" fill="#aebcba" stroke="#48585a" />
  <path d="M-30 -9 L-27 -37 Q-4 -41 23 -39 L27 -8 Q0 -3 -30 -9Z" fill="#a54637" stroke="#853e33" stroke-width="1.1" />
  <path d="M-28 -29 Q-6 -32 24 -30 L25 -21 Q-1 -24 -29 -19Z" fill="#f2cb85" stroke="none" />
  <path d="M-7 -16 L-12 -17 -16 -22 -21 -24 -20 -27 -16 -26 -12 -30 -5 -29 0 -31 10 -30 16 -27 17 -24 14 -23 11 -24 8 -17 5 -17 5 -22 -4 -21 -4 -16Z" fill="#703e32" stroke="none" />
  <path d="M-25 -42 Q-5 -47 20 -43 M-30 -5 Q-2 0 27 -5" fill="none" stroke="#e5e9dd" stroke-width="2.3" />
  <path d="m19 -37 2 16" stroke="#d3d9cd" stroke-width="2.1"/><ellipse cx="19" cy="-38" rx="3.5" ry="2.1" fill="none" stroke="#6b7978" stroke-width="1.5" />
  <path d="M-32 -2 Q-4 3 29 -3 L28 1 Q1 7 -30 2Z" fill="#778585" stroke="#515e5c" stroke-width="1.3" />
{/snippet}
{#snippet pressedBeef()}
  <path d="M-29 -14 Q-27 -17 -22 -17 L20 -18 28 -13 31 5 Q30 11 22 13 L-22 14 Q-31 13 -31 8Z" fill="#b37065" stroke="#855346" stroke-width="1.6" />
  <path d="M-28 -14 L-18 -18 20 -18 28 -13 20 -9 -19 -8Z" fill="#d49888" stroke="#a26d61" stroke-width="1.35" />
  <g stroke="#e2ac96" stroke-width="1.65" fill="none"><path d="m-25 1 4 -2 m-1 6 6 -3 m1 -5 5 -2 m-2 12 4 -2 m4 -4 5 -3 m5 9 5 -3 m1 -6 5 -3 m2 7 3 -2 m-36 -16 6 -1 m6 1 6 -1 m6 0 4 -2" /></g>
  <path d="m-24 8 2 -1 m7 -10 3 -1 m8 12 3 -.8 m3 -11 4 -1.4 m10 11 3 -.7" stroke="#915d4e" fill="none" stroke-width="1.5" />
{/snippet}
{#snippet sauce(hot:boolean)}
  {#if hot}<path d="M-9 .7 Q-7 -4 -2 -3.9 Q5 -6 9 -3 Q12 .2 7 2 Q-4 5 -9 .7Z" fill="#d97133" stroke="#aa5230" stroke-width="1" /><path d="m-3 -1 1.6 -.8 m4 .6 1 -.7" stroke="#f7cb78" stroke-width="1.2" />
  {:else}<path d="M-13 1 C-15 -4 -6 -3 -5 -7 Q-2 -10 -1 -6 Q1 -5 5 -5 Q12 -6 15 0 Q17 5 5 6 Q-9 7 -13 1Z" fill="#bd422d" stroke="#8f3d2c" stroke-width="1.25" /><path d="M-7 0 q3 -4 7 -3" fill="none" stroke="#ef8762" stroke-width="1.45" />{/if}
{/snippet}
