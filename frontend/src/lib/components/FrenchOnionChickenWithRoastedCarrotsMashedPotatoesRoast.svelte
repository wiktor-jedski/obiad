<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { metalTray } from './WarmRoastAsparagusSaladFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { mix, part, ease } from './ZucchiniKitchen.svelte';
  import { carrots, carrotSlice } from './FrenchOnionChickenWithRoastedCarrotsMashedPotatoesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const toss=$derived(step===6?part(p,.54,.95):1);
</script>

{#snippet tray(roast:number)}
  {@const wave=Math.sin(toss*4*Math.PI)*Math.sin(toss*Math.PI)}
  <g transform="translate({6*wave} {-6*Math.abs(wave)}) rotate({5*wave} 160 115)">
    {@render metalTray()}
    {#if step===6}<path d="M91 111 q32 -4 57 3 t69 -2" fill="none" stroke="#d7ae53" stroke-width="3.4" pathLength="1" stroke-dasharray="{ease(p,.04,.143)} 2" opacity={1-ease(toss,.02,.75)}/>{/if}
    {#each carrots as c (c.i)}
      {@const jump=Math.abs(Math.sin(toss*2*Math.PI))*Math.sin(toss*Math.PI)*(1+c.i%3*.13)}
      {@const oil=step===6?Math.max((c.i>5 && c.i<12?1:0)*ease(p,.04+c.i%6*.017,.067+c.i%6*.017),ease(toss,.05,.79)):1}
      <g transform="translate({mix(160+(c.x-160)*.81,c.x,ease(toss))+5*jump} {c.y-16*jump}) rotate({c.angle+31*jump*(c.i%2?1:-1)}) scale({.86-.07*roast})">{@render carrotSlice(roast,oil,step===6?ease(p,.27,.54):1)}</g>
    {/each}
  </g>
{/snippet}
{#if step===6}
  {@render tray(0)}
  <g transform="translate({-68+127*ease(p,.034,.14)} -6)">{@render oilBottle(.32*part(p,0,.225))}</g>
  {#if p>=.202 && p<.54}<g opacity={ease(p,.202,.22)-ease(p,.49,.54)}>{@render seasoning(part(p,.21,.376),'salt',133,112,52)}</g>{/if}
  {#if p>=.35 && p<.55}<g opacity={ease(p,.35,.365)-ease(p,.51,.55)}>{@render seasoning(part(p,.36,.53),'pepper',179,122,53)}</g>{/if}
{:else if step===7}
  {@const approach=ease(p,.02,.16)-ease(p,.85,.98)}
  {@const load=ease(p,.16,.29)-ease(p,.76,.87)}
  {@const closed=ease(p,.29,.40)-ease(p,.64,.76)}
  {@const brown=ease(p,.40,.73)}
  {@const cy=115+38*approach-39*load}
  {#snippet sheet()}<g transform="translate(160 {cy}) scale({1-.18*approach-.18*load} {1-.23*approach-.45*load}) translate(-160 -115)">{@render tray(brown)}</g>{/snippet}
  <g opacity={approach}><KitchenOven setting="220°C" timing="15–20 min" heat={1} door={1-closed}>{#if load===1}{@render sheet()}{/if}</KitchenOven></g>
  {#if load!==1}{@render sheet()}{/if}
  {#if p>.76}<g opacity={ease(p,.76,.87)}>{@render steam(155,cy-26,p)}</g>{/if}
{/if}
