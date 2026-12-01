<svelte:options namespace="svg" />
<script lang="ts">
  import Leftovers from './BreadOmeletteLeftovers.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { steam } from './PierogiFood.svelte';
  import { ease, part } from './ZucchiniKitchen.svelte';
  import { bubbling } from './BeefPumpkinStewFood.svelte';
  import { casserole } from './BeefBourguignonFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { chicken, pool, piece, mushroom } from './CoqAuVinFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const food=[[-29,1,1],[9,-4,3],[30,4,0],[-7,6,2],[13,9,4],[-14,-4,0],[1,1,4],[33,-2,2]];
</script>
{#snippet portion(stir:number)}
  {#each food as a,i (a)}
    {@const theta=stir*Math.PI*2}
    {@const x=a[0]*Math.cos(theta)-a[1]*2.7*Math.sin(theta)}
    {@const y=a[1]*Math.cos(theta)+a[0]*.37*Math.sin(theta)}
    <g transform="translate({x} {y}) rotate({-10+i%3*11+19*Math.sin(theta)}) scale({a[2]===1 || a[2]===3?.79:.65})">
      {#if a[2]===1 || a[2]===3}{@render chicken(id,a[2],1,1,1)}{:else if a[2]===2}{@render mushroom(i%2===1,1)}{:else}{@render piece(a[2]===4?'bacon':'shallot',i,1)}{/if}
      {#if i%3!==2}<g transform="translate(1 -3) scale(.64)">{@render chopped()}</g>{/if}
    </g>
  {/each}
{/snippet}
{#if step===25}
  {@const slide=part(p,.29,.97)}
  <!-- Reuse the two-hour refrigerator scene with its tub, keeping only the limit in this recipe. -->
  <clipPath id="{id}-fridge-view"><path d="M0 0H320V200H0V101H138V81H0Z"/></clipPath>
  <g clip-path="url(#{id}-fridge-view)">
    <Leftovers step={6} progress={slide}>
      {#snippet leftovers()}<g transform="scale(.9)"><g transform="scale(.53 .68)">{@render pool(1,1)}</g>{@render portion(0)}</g>{/snippet}
    </Leftovers>
  </g>
  <g transform="translate(73 137)" opacity={1-ease(p,.025,.32)}>{@render steam(p,1)}</g>
{:else if step===26}
  {@const heat=ease(p,.02,.28)}
  {@const stir=part(p,.23,.81)}
  {@const angle=stir*Math.PI*2}
  {@const dip=ease(p,.17,.27)-ease(p,.82,.95)}
  {@const hot=ease(p,.47,.94)}
  <g transform="translate(151 104) scale(.94)">
    <g transform="translate(-160 -93)">{@render casserole(heat*.70,'#776149')}</g>
    {@render pool(.68+.14*heat,1)}{@render bubbling(p,.39*hot)}
    <g transform="scale(1.41 1.22)">{@render portion(stir)}</g>
    {#if dip>0}<g opacity={Math.min(1,dip*3)}><WoodenSpoon x={-34*Math.cos(angle)} y={6-6*Math.sin(angle)-30*(1-dip)} angle={22+16*Math.sin(angle)}/></g>{/if}
    {#each [-44,0,45] as x,i (x)}<g transform="translate({x} {-6+(i%2)*2}) scale({.72+.22*hot} {1+.55*hot})">{@render steam(p+i*.27,hot)}</g>{/each}
  </g>
{/if}
