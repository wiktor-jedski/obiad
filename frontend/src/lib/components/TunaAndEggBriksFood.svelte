<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { scallion } from './SichuanEggplantFood.svelte';
  import { spinach } from './ChickenGratinFood.svelte';
  import { tuna } from './TunaNicoiseFood.svelte';
  import { saladBit } from './KapsalonFood.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { ease, mix } from './ZucchiniKitchen.svelte';
  export { greens, filling, disc, stack, parcel, sheet, saladPiece, salad };
  export const onionSites=sites(25), leafSites=sites(22), fishSites=sites(16), saladSites=sites(35);
  export const sheets=[0,1,2,3], packs=[0,1,2,3,4,5], layers=[0,1,2];
  export const berths=Array.from({length:8},(_,i)=>({x:83+50*(i%4), y:i<4?102:132}));
  export const packX=(i:number)=>212+45*(i%2);
  export const packY=(i:number)=>94+30*Math.floor(i/2);
  const crimps=Array.from({length:15},(_,i)=>{
    const a=Math.PI*(i+.55)/15;
    return {x:-50*Math.cos(a),y:-33*Math.sin(a),angle:Math.atan2(-33*Math.cos(a),50*Math.sin(a))*180/Math.PI};
  });
</script>

{#snippet greens(wilt:number, turn=0)}
  {#each onionSites as s (s.i)}<g transform="translate({50*s.x} {10*s.y}) rotate({s.angle+turn}) scale(.7)">{@render scallion(s.i,1)}</g>{/each}
  {#each leafSites as s (s.i)}<g transform="translate({(49-5*wilt)*s.x} {(11-2*wilt)*s.y-(1-s.x*s.x)*(12-9*wilt)}) rotate({s.angle+turn}) scale(.83)">{@render spinach(wilt)}</g>{/each}
{/snippet}

{#snippet filling()}
  <path d="M-23 2 Q-25 -3 -20 -6 Q-19 -11 -12 -10 Q-8 -16 -3 -14 Q2 -19 7 -14 Q16 -15 17 -8 Q24 -8 25 0 Q28 5 18 7 Q2 12 -14 8 Q-22 8 -23 2Z" fill="#8b8b51" stroke="#5d673e" stroke-width="1.3"/>
  {#each fishSites as s (s.i)}
    <g transform="translate({19*s.x} {8*s.y-4*(1-s.x*s.x)}) rotate({s.angle}) scale(.42)">{@render tuna(s.i)}</g>
    <g transform="translate({18*s.y} {-4+7*s.x}) rotate({-s.angle}) scale(.31)">{@render spinach(1)}</g>
  {/each}
{/snippet}

{#snippet disc(oil=0)}
  <ellipse rx="53" ry="34.5" fill="#f7e9c2" stroke="#baa577" stroke-width="1.5"/>
  <path d="M-46 6 Q-50 -7 -36 -16 M-36 19 Q-32 22 -28 23 M16 -27 Q29 -25 36 -20" fill="none" stroke="#e1cfa7" stroke-width=".95"/>
  {#if oil>0}<g opacity={oil}><ellipse rx="46" ry="28" fill="#eed68e" fill-opacity=".43" stroke="none"/><path d="M-31 -6 Q-16 -12 7 -12 M-25 4 Q3 -3 28 -4 M-7 12 L21 7" fill="none" stroke="#fff4cb" stroke-width="2.3"/></g>{/if}
{/snippet}
{#snippet stack(n:number,oil=0)}
  {#each layers as i (i)}{#if i<n}<g transform="translate({i%2*.8} {-i*1.7})">{@render disc(oil)}</g>{/if}{/each}
{/snippet}

<!-- The straight folded edge is at the front; the curved edge is the twisted seal. -->
{#snippet parcel(seal:number,oil=0,bake=0)}
  <path d="M-53 0 C-46 -19 -28 -34 -3 -35 C21 -38 44 -24 53 -2 Q51 4 41 5 Q3 9 -34 7 Q-48 8 -53 3Z" fill="hsl({43-9*bake} 77% {86-27*bake}%)" stroke="hsl({39-9*bake} 42% {62-24*bake}%)" stroke-width="2"/>
  <path d="M-51 1 Q-34 7 0 5 T52 0 M-40 5 Q-11 9 23 5" fill="none" stroke="hsl(37 52% {72-26*bake}%)" stroke-width="1.3"/>
  <path d="M-33 -7 Q-23 -22 -3 -21 Q12 -24 24 -13 M-18 -9 q10 -6 21 -4" fill="none" stroke="hsl(42 83% {93-19*bake}%)" stroke-width="1.8"/>
  {#each crimps as crimp,i (crimp)}
    {@const tuck=ease(seal*crimps.length,i,i+.8)}
    {#if tuck>0}<g transform="translate({crimp.x} {crimp.y}) rotate({crimp.angle}) scale({tuck})"><path d="M-6 2 Q-2 -3 4 -2 L6 0 Q5 4 -2 5 L.8 1Z" fill="hsl(41 80% {88-24*bake}%)" stroke="hsl(34 44% {67-23*bake}%)" stroke-width="1.05"/></g>{/if}
  {/each}
  <path d="M-24 -11 q11 -8 26 -6 M0 -10 q10 -3 18 .2" fill="none" opacity={oil*(1-.65*bake)} stroke="#fff6c1" stroke-width="3"/>
  {#if bake>0}<g opacity={bake} fill="#b6702e" stroke="none"><path d="M-27 -12 q4 -4 9 -4 q-4 5 -9 4 M7 -23 q7 0 12 4 q-7 1 -12 -4 M21 -8 q6 -5 11 -1 q-6 -1 -11 1"/><ellipse cx="-10" cy="-7" rx="1.7" ry="1"/><ellipse cx="2" cy="-26" rx="2.5" ry=".9"/></g>{/if}
{/snippet}

{#snippet sheet(oil:number,bake:number)}
  {@render tray()}
  {#each berths as b (b)}<g transform="translate({b.x} {b.y}) scale(.43)">{@render parcel(1,oil,bake)}</g>{/each}
{/snippet}

{#snippet saladPiece(i:number)}{@render saladBit(i%4===0?3:2)}{/snippet}
{#snippet salad(t=1)}
  {#each saladSites as s (s.i)}
    {@const from=s.i%4===0?1:-1}
    {@const toss=ease(t,from>0?.37:0,from>0?.99:.63)}
    <g transform="translate({mix(from*26+28*s.x,55*s.x,toss)} {mix(s.y*10-3,13*s.y-3,toss)-18*Math.sin(toss*Math.PI)}) rotate({s.angle+35*Math.sin(toss*Math.PI)})"><g transform="scale(1.05)">{@render saladPiece(s.i)}</g></g>
  {/each}
{/snippet}
