<svelte:options namespace="svg" />
<script module lang="ts">
  import { cube } from './BeefStewFood.svelte';
  import { bay } from './OssobucoFood.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { ring } from './LaksaKingPrawnNoodlesFood.svelte';
  import { herbs } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';

  export { beefBit, vegetable, aromatic, broth, cookedSurface, topping };
  // Pot coordinates; the front right cube is deliberately the largest for the probe check.
  export const beef = [[124,80,.72],[158,79,.74],[197,82,.74],[99,92,.68],[139,91,.71],[177,92,.78],[223,94,.66],[117,104,.70],[155,106,.71],[192,104,.97]];
  export const veg = sites(60);
  export const aromas = [[115,85,-24],[200,92,28],[145,99,-18],[180,81,12]];
  export const parsley = sites(22);
  export const peppers = [[133,86,-20],[179,100,14],[202,88,-6]];
  export const soupColor = '#92472f';
</script>

{#snippet beefBit(brown:number, coat:number, level=0, cook=0)}
  <svg x="-17" y="-14" width="34" height={33-15*level} overflow="hidden">
    <g transform="translate(17 14)">
      {@render cube(brown,.24*cook)}
      {#if coat>0}<g opacity={coat*(1-.88*brown)}>
        <path d="M-12 -4 q2 -3 6 -4 q2 -1 5 -1 l4 -1 7 3 -3 2 -4 .6 q-2 0 -3 2 l-2 4 -2 -1 .2 -4 -4 .2Z" fill="#d3a238" stroke="#ac793a" stroke-width=".65"/>
        <path d="m-7 -5 1 -1 m6 .5 1 -.6 m-6 7 1 -.8 m13 -7 1 -.5" stroke="#af4b2c" stroke-width="1.7"/>
        <path d="m3 -7 .8 -.5 m-9 4.5 .8 -.2 M7 -.7 l.7 -.4" stroke="#534032" stroke-width="1.3"/>
        <path d="m-3 -6 1 -.5" stroke="#f6e8c1" stroke-width="1.2"/>
      </g>{/if}
    </g>
  </svg>
  {#if level>.45}<path d="M-12 {19-15*level} q5 1.9 13 .5 t11 -.7" stroke="#d49a6c" stroke-width="1.2" opacity={level} fill="none"/>{/if}
{/snippet}

{#snippet vegetable(i:number,soft:number)}
  {#if i%2}
    <path d="M-6 1 Q-3 -2 0 -.5 Q2 .8 6 -2" fill="none" stroke={`hsl(${26-5*soft} 71% ${54-16*soft}%)`} stroke-width={2.6-.6*soft}/>
  {:else}
    <path d="M-4 -1.6 l3.6 -2.2 4.8 1.3 -.5 4 -4 1 -3.4 -1.6Z" fill={`hsl(${47-16*soft} 62% ${85-31*soft}%)`} stroke={`hsl(${44-14*soft} 36% ${65-26*soft}%)`} stroke-width=".9"/>
    <path d="m-2.8 -1.3 2.4 1.2 2.7 -.6" stroke="#f0d7a2" fill="none" stroke-width=".8"/>
  {/if}
{/snippet}
{#snippet aromatic(i:number)}
  {#if i<2}{@render bay()}{:else}<g transform="scale(.41)">{@render whole('garlic')}</g>{/if}
{/snippet}
{#snippet broth(level:number, wine:number, cook:number)}
  {#if level>0}
    {@const r=Math.min(1,Math.sqrt(level/.48))}
    <g transform="translate({mix(174,160,r)} {99-6*level}) scale({r})">
      <ellipse rx={86+8*level} ry={17+6*level} fill={`rgb(${126+27*(1-wine)-7*cook} ${54+31*(1-wine)-14*cook} ${70-13*(1-wine)-10*cook})`} stroke="none"/>
      <path d="M-80 -1 q7 -5 16 -5 M29 13 q9 2 22 -1 m19 -17 8 2" fill="none" stroke={wine>.7?'#c08884':'#d69a72'} opacity={.75*level+.2} stroke-width="1.4"/>
    </g>
  {/if}
{/snippet}
{#snippet topping(i:number,chilli:boolean)}
  {#if chilli}{@render ring(i)}{:else}{@render herbs(i)}{/if}
{/snippet}
{#snippet cookedSurface(level:number,cook:number,scooped=0,garnished=false)}
  {@render broth(level,0,cook)}
  {#each veg as s (s.i)}
    <g transform="translate({160+84*s.x} {93+17*s.y}) rotate({s.angle}) scale(.67 .59)" opacity=".61">{@render vegetable(s.i,1)}</g>
  {/each}
  {#each beef as b,i (b)}
    {#if (i!==7 || scooped<1) && (i!==8 || scooped<2)}
      <g transform="translate({b[0]} {b[1]}) rotate({i%3*8-8}) scale({b[2]} {b[2]*.83})">{@render beefBit(1,1,level,cook)}</g>
    {/if}
  {/each}
  {#each aromas as a,i (a)}<g transform="translate({a[0]} {a[1]}) rotate({a[2]}) scale(.74 .63)" opacity=".85">{@render aromatic(i)}</g>{/each}
  {#if garnished}
    {#each parsley as s (s.i)}<g transform="translate({160+80*s.x} {91+18*s.y}) rotate({s.angle}) scale(.84)">{@render topping(s.i,false)}</g>{/each}
    {#each peppers as a,i (a)}<g transform="translate({a[0]} {a[1]}) rotate({a[2]})">{@render topping(i,true)}</g>{/each}
  {/if}
{/snippet}
