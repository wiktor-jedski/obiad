<svelte:options namespace="svg" />
<script module lang="ts">
  import { leg } from './MeatCroquettesFood.svelte';
  import { mushroom } from './CoqAuVinFood.svelte';
  import { olive } from './AjiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  export { definitions, chicken, gravy, cap, kalamata, stew };
  export const red = '#b94430';
  // Positions relative to the centre of the casserole, retained through the braise.
  export const joints = [[-32,-9,-5],[39,-10,7],[-38,10,5],[36,9,-6]];
  export const caps = [[-71,-2],[-5,-16],[69,-7],[-55,11],[21,16],[-13,3],[76,6],[2,11]];
  export const olives = [[-66,-9],[-49,-14],[-13,-11],[14,-14],[56,-10],[78,1],[-72,6],[-46,14],[-5,16],[49,11],[7,2]];
  const flecks = sites(38);
</script>

{#snippet definitions(id:string)}
  <!-- Keep the flesh and bone of the approved leg art; its removed skin is outside the clip. -->
  <defs><clipPath id="{id}-bare"><rect x="-47" y="-32" width="99" height="59"/></clipPath></defs>
{/snippet}

{#snippet chicken(id:string, brown:number, coat=0)}
  <g clip-path="url(#{id}-bare)">{@render leg(brown,0,3)}</g>
  {#if brown>0}
    <g opacity={brown}>
      <path d="M-36 8 Q-46 -5 -33 -16 Q-23 -25 -11 -19 Q-3 -18 3 -12 Q-8 -14 -16 -11 Q-24 -10 -27 -1 Q-30 6 -36 8Z M-21 17 Q-13 12 -5 5 Q1 0 8 -1 Q7 7 -2 14 Q-11 20 -21 17Z" fill="#c28850" stroke="none"/>
      <path d="m-32 -6 q3 -6 9 -9 m9 24 6 -5 m13 -11 9 -4" stroke="#af7848" stroke-width="2" fill="none"/>
    </g>
  {/if}
  {#if coat>0}
    <g opacity={coat}>
      <path d="M-39 -2 Q-39 -14 -28 -18 Q-15 -25 -6 -16 Q4 -9 12 -12 Q17 -15 24 -14 Q22 -9 15 -8 Q7 -7 2 -2 Q-1 1 -5 -2 Q-12 -7 -16 -1 Q-22 8 -27 4 Q-32 1 -33 6 Q-37 11 -39 -2Z" fill={red} stroke="#983922" stroke-width="1.25"/>
      <path d="M-34 -8 q7 -9 17 -8 m17 9 q6 -1 9 -3" fill="none" stroke="#e18655" stroke-width="2.3"/>
      <path d="m-25 -9 2 -1 m8 5 2 .3 m6 -5 2 .4 m20 -4 1 -1" fill="none" stroke="#676746" stroke-width="1.8"/>
    </g>
  {/if}
{/snippet}

{#snippet gravy()}
  <ellipse rx="92" ry="22.5" fill={red} stroke="#9b422c" stroke-width="1"/>
  <path d="M-81 -2 q13 -6 27 -8 m75 27 q25 -.6 40 -6 m-24 -23 q10 0 15 2" fill="none" stroke="#e48250" stroke-width="1.9"/>
  {#each flecks as h (h.i)}<path d="M-1 .4 l1.8 -.8" transform="translate({88*h.x} {20*h.y}) rotate({h.angle})" stroke={h.i%4?'#7b6642':'#ecd297'} stroke-width="1.4"/>{/each}
{/snippet}
{#snippet cap(i:number,soft=1)}
  <g transform="rotate({i*31%46-23}) scale({.78-.07*soft} {.71-.12*soft})">{@render mushroom(true,.47*soft)}</g>
{/snippet}
{#snippet kalamata(i:number)}
  <g transform="rotate({-47+i*33%82}) scale(.67 .57)">{@render olive()}</g>
{/snippet}
{#snippet stew(id:string,omit=-1,servingScoop=false)}
  {@render gravy()}
  {#each caps as c,i (c)}{#if !servingScoop || (i!==2 && i!==6)}<g transform="translate({c[0]} {c[1]})">{@render cap(i)}</g>{/if}{/each}
  {#each joints as j,i (j)}
    {#if i!==omit}<g transform="translate({j[0]} {j[1]}) rotate({j[2]}) scale(.67 -.48)">{@render chicken(id,1,1)}</g>{/if}
  {/each}
  {#each olives as o,i (o)}{#if !servingScoop || (i!==4 && i!==5)}<g transform="translate({o[0]} {o[1]})">{@render kalamata(i)}</g>{/if}{/each}
{/snippet}
