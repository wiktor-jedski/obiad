<svelte:options namespace="svg" />

<script module lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { fond } from './CurryRiceWithChickenFood.svelte';
  import { cube } from './ChickenCouscousFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { portion } from './RisottoPot.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  export { fatPan, seasonedCube, season, helping };
  export const clusters = [[93,117],[145,119],[189,119]];
  export const pieces = clusters.flatMap(([cx,cy],batch) => [[-13,-8],[9,-7],[-13,9],[10,9]].map(([dx,dy],j) => ({
    batch, j, x: batch===2 && j===2 ? 171 : cx+dx, y: batch===2 && j===2 ? 135 : cy+dy,
    i:batch*4+j, angle:(batch*17+j*31)%45-22, size:batch===2 && j===2 ? 1.18 : .86+.06*(j%3)
  })));
  export type Spot = {x:number; y:number};
</script>

{#snippet fatPan(t:number, browned:number, heat:number)}
  {@render burner(146,169,heat)}
  <Skillet />
  {@render oil(.9,heat,t)}
  {#if browned>0}<g opacity={browned}>{@render fond()}</g>{/if}
{/snippet}

{#snippet seasonedCube(cook:number)}
  {@render cube(cook,0)}
  <path d="M-3 -5 l1 .3 M4 -2 l.8 -.4" stroke="#544339" stroke-width="1.3" />
  <path d="M-6 -2 l1 -.5" stroke="#fff4d8" stroke-width="1.5" />
{/snippet}

{#snippet season(t:number, places:Spot[])}
  {#each [false,true] as pepper (pepper)}
    {@const s=part(t,pepper?.46:0,pepper?1:.54)}
    {@const move=ease(s,.08,.72)}
    {@const sx=mix(116,188,move)}
    {#if s>0 && s<1}<g opacity={ease(s,0,.07)-ease(s,.85,1)}>{@render shaker(sx,pepper,s)}</g>{/if}
    {#each places as pt,i (pt)}
      {@const at=.1+.54*i/(places.length-1)}
      {@const fall=part(s,at,at+.18)}
      {#if fall>0}
        <ellipse cx={mix(mix(116,188,ease(at,.08,.72))+5*Math.sin(at*7*Math.PI),pt.x+(pepper?2:-3),fall)} cy={mix(63+3*Math.sin(at*9*Math.PI),pt.y-(pepper?3:4),fall*fall)} rx={pepper?1.35:1.55} ry="1.05" fill={pepper?'#554335':'#fff9e3'} stroke={pepper?'#554335':'#b8b099'} stroke-width=".45" />
      {/if}
    {/each}
  {/each}
{/snippet}

{#snippet helping(index:number)}
  {@render portion()}
  <g transform="translate(-12 -5) rotate(-13) scale(.67)">{@render seasonedCube(1)}</g>
  <g transform="translate(10 1) rotate(9) scale(.71)">{@render seasonedCube(1)}</g>
  <g transform="translate(-22 1) rotate(8) scale(.54)">{@render chunk('zucchini',1)}</g>
  <g transform="translate(4 -5) rotate(-10) scale(.51)">{@render chunk('tomato',1)}</g>
  <g transform="translate(-4 4) rotate({10*index}) scale(.48)">{@render chunk('tomato',1)}</g>
  <g transform="translate(20 -2) scale(.55)">{@render chunk('zucchini',1)}</g>
{/snippet}
