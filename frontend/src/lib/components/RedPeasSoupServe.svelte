<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon,mix,part,ease } from './ZucchiniKitchen.svelte';
  import { steam } from './PierogiFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { creamy,stovetop,activity,finalSoup } from './RedPeasSoupFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const salt=sites(16);
  const sample=$derived(ease(p,.05,.15));
  const full=$derived(ease(p,.13,.16));
  const taste=$derived(ease(p,.18,.36));
  const season=$derived(part(p,.36,.61));
  const stir=$derived(ease(p,.60,.87));
  const turn=$derived(stir*2*Math.PI);
  const dip=$derived(ease(p,.57,.64)-ease(p,.87,.96));
</script>

{@render stovetop(1-ease(p,0,.15))}
<g transform="translate(160 103)">{@render finalSoup(1,turn)}</g>
{#if p<.17}<g opacity={1-ease(p,0,.17)}>{@render activity(p,1)}</g>{/if}
{#if p>=.12}<g transform="translate(160 86)">{@render steam(p,(.88-.70*ease(p,.14,.95))*ease(p,.12,.17))}</g>{/if}

{#if taste<1}
  <g transform="translate({141-49*taste} {71+33*sample-52*taste}) rotate({-14+12*taste}) scale(.78)" opacity={1-ease(taste,.78,1)}>
    {@render spoon()}
    {#if full>0}<ellipse transform="rotate(-21)" rx={11*full} ry={5.5*full} fill={creamy} stroke="none"/>{/if}
  </g>
{/if}

{#if season>0 && season<1}
  <g opacity={ease(season,0,.13)-ease(season,.88,1)}>{@render shaker(166,false,season)}</g>
  {#each salt as s (s.i)}
    {@const drop=part(season,.12+s.i*.022,.43+s.i*.022)}
    {#if drop>0 && drop<1}<ellipse cx={166+drop*s.x*19} cy={mix(63,103+8*s.y,drop*drop)} rx="1.35" ry="1.05" fill="#fff7de" stroke="#a59a80" stroke-width=".45"/>{/if}
  {/each}
{/if}

{#if dip>0}
  {@const x=160+45*Math.cos(turn)}
  {@const y=104+10*Math.sin(turn)}
  <g opacity={Math.min(1,dip*3)}><WoodenSpoon {x} y={y-34*(1-dip)} angle={26+15*Math.cos(turn)}/></g>
{/if}
{#if stir>.75 && p<.98}
  <path d="M174 116Q192 115 201 107Q208 102 201 100" fill="none" stroke="#d89c88" stroke-width="2.4" opacity={ease(stir,.75,.98)-ease(p,.89,.98)}/>
{/if}
