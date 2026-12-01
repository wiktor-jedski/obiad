<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { batterBowl } from './PancakeBatter.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { cake, scattered, batterColor } from './CarrotPancakesFood.svelte';
  import { tablespoonOil } from './CarrotPancakesBatter.svelte';

  let {step, progress: t}: {step: number; progress: number} = $props();
  const sites = [[105,114],[178,111],[147,136]];
  const portionTime = $derived(3*part(t,.06,.93));
</script>

{#snippet pan()}
  {@const pour = step===8 ? part(t,.065,.66) : 1}
  {@const oil = ease(pour,.33,.72)}
  {@const spread = step===8 ? ease(t,.33,.87) : 1}
  {@const heat = step===8 ? ease(t,.05,.38) : 1}
  {@const shimmer = step===8 ? ease(t,.56,.95) : 1}
  <g>
    {@render burner(146,170,.43*heat)}
    <Skillet />
    {#if oil>0}
      <g transform="translate(146 120) scale({Math.sqrt(oil)*mix(.19,1,spread)} {Math.sqrt(oil)*mix(.25,1,spread)})">
        <path d="M-82 1 Q-86 -10 -57 -17 Q-31 -26 -4 -21 Q30 -27 65 -14 Q91 -5 83 5 Q76 17 45 21 Q10 26 -20 23 Q-63 23 -82 7Z" fill="#bfa755" stroke="#c7b36f" fill-opacity={mix(.9,.26,spread)} stroke-opacity=".6" stroke-width="1.2" />
        <path d="M-73 -4 Q-61 -14 -40 -15 M45 15 Q64 12 70 7" fill="none" stroke="#ead793" stroke-width="1.8" opacity=".8" />
        <g transform="translate({step===8 ? 2*Math.sin(t*23) : 0} 0)" opacity={shimmer} stroke="#e1cf8a" stroke-width="1.3" fill="none"><path d="M-54 2 q7 -4 13 -2 t12 -1 M8 -15 q6 -3 13 -.5 t11 0 M22 13 q7 -3 14 -1" /></g>
      </g>
    {/if}
    {#if step===8}{@render tablespoonOil(pour,146,120)}{/if}
  </g>
{/snippet}

{#snippet portion(i: number)}
  {@const site = sites[i]}
  {@const f = part(portionTime-i)}
  {@const dip = ease(f,.025,.17)}
  {@const carry = ease(f,.18,.49)}
  {@const tip = ease(f,.48,.62)-ease(f,.77,.88)}
  {@const drop = ease(f,.55,.72)}
  {@const flatten = ease(f,.705,.9)}
  {@const back = ease(f,.76,.999)}
  {@const x = mix(mix(68,site[0],carry),68,back)}
  {@const y = mix(mix(55+8*dip,site[1]-27,carry)-12*Math.sin(Math.PI*carry),55,back)-8*Math.sin(Math.PI*back)}
  {#if portionTime>=i && f<1}
    <g transform="translate({x} {y}) rotate({-42*tip}) scale(.84)" opacity={i===2 ? 1-back : 1}>{@render spoon()}</g>
  {/if}
  {#if portionTime>=i && dip>0}
    <g transform="translate({mix(x,site[0],drop)} {mix(y-3,site[1],drop*drop)}) rotate({-14*(1-drop)}) scale({dip*mix(.48,1,flatten)} {dip*mix(.66,1,flatten)})">{@render cake(i,0,0)}</g>
  {/if}
{/snippet}

{#snippet cook(i: number)}
  {@const site = sites[i]}
  {@const bubbles = step===10 ? ease(t,.035+i*.047,.84+i*.043) : 1}
  {@const f = step===11 ? part(3*part(t,.012,.51)-i) : 0}
  {@const turn = ease(f,.24,.77)}
  {@const up = 26*Math.sin(Math.PI*turn)}
  {@const blade = ease(f,.02,.23)-ease(f,.77,.98)}
  {@const check = step===11 && i===2 ? ease(t,.78,.96) : 0}
  {@const grip = Math.max(blade,step===11 && i===2 ? ease(t,.71,.79) : 0)}
  {@const x = site[0]+5*check}
  {@const y = site[1]-up-10*check}
  {@const face = Math.cos(Math.PI*(turn+.84*check))}
  {#if grip>0}
    <g transform="translate({x+10+33*(1-grip)} {y+5}) rotate(-8) scale(.74)" opacity={Math.min(1,grip*3)}>{@render spatula()}</g>
  {/if}
  <g transform="translate({x} {y}) rotate({-7*Math.sin(Math.PI*turn)-10*check}) scale(1 {Math.max(.095,Math.abs(face))})">
    {@render cake(i,bubbles,turn<.5 ? 0 : check<.6 ? .76 : 1,bubbles)}
  </g>
  {#if step===11 && check===0 && up<2 && t<.95}
    <g transform="translate({x} {y})" fill="none" stroke="#e5d693" stroke-width="1.1">
      {#each [-1,1] as side (side)}
        {@const pop = (t*6+i*.24+side*.36+1)%1}
        <ellipse cx={side*(27+pop)} cy={-1+side*2} rx={1+pop*1.6} ry={.55+pop} opacity={Math.sin(Math.PI*pop)*.8} />
      {/each}
    </g>
  {/if}
{/snippet}

{@render pan()}
{#if step===9}
  {@const out = ease(t,.93,1)}
  <g transform="translate(68 63) scale(.61)" opacity={1-out}>
    {@render batterBowl(batterColor,1-portionTime*.12)}<g transform="scale({1-.05*portionTime})">{@render scattered(0,1)}</g>
  </g>
  {#each sites as site,i (site)}{@render portion(i)}{/each}
{:else if step===10 || step===11}
  {#each sites as site,i (site)}{@render cook(i)}{/each}
{/if}
