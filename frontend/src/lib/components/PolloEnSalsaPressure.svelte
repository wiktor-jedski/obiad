<svelte:options namespace="svg" />
<script lang="ts">
  import Cooker,{ fittings } from './BlackBeansHotpotCooker.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { thigh, joints, seasonedStock, sauce, spice, spiceSites } from './PolloEnSalsaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const sealing=$derived(step===7);
  const lid=$derived(sealing?ease(p,.035,.28):1-ease(p,.745,.94));
  const lock=$derived(sealing?ease(p,.28,.40):1-ease(p,.64,.745));
  const valve=$derived(sealing?1-ease(p,.40,.48):ease(p,.055,.16));
  const pin=$derived(sealing?ease(p,.50,.61):1-ease(p,.475,.58));
  const cooked=$derived(sealing?ease(p,.61,.955):1);
  const vent=$derived(ease(p,.10,.21)-ease(p,.36,.48));
  const dip=$derived(ease(p,.04,.22));
  const lift=$derived(ease(p,.26,.45));
  const taste=$derived(ease(p,.39,.61));
  const saltTime=$derived(part(p,.64,.94));
</script>

{#snippet chicken(braise:number)}
  {@render seasonedStock(1,braise)}
  {#each joints as m (m)}<g transform="translate({m.x} {m.y+1}) rotate({m.a}) scale(.88 .55)">{@render thigh(1,braise,1)}</g>{/each}
{/snippet}

{#if step===7 || step===8}
  {@const setting=sealing && p<.42?'END':sealing && p<.61?'HIGH 20:00':!sealing || p>=.955?'END':'HI '+Math.ceil(20*(1-part(p,.61,.955)))+':00'}
  <g class="pressure" style:--lid-offset="{57*(1-lid)**2}px" style:--lid-opacity={ease(lid,0,.13)}>
    <Cooker {lid} {lock} {valve} {pin} display={setting}>{@render chicken(cooked)}</Cooker>
  </g>
  {#if step===8}
    {@const zoom=ease(p,.01,.095)-ease(p,.59,.65)}
    <!-- The magnified float mirrors the physical pin; the lid remains locked until both are down. -->
    {#if zoom>0}
      <g opacity={zoom}>
        <path d="M203 73 L227 57" fill="none" stroke="#788383" stroke-width="1.3"/>
        <ellipse cx="252" cy="42" rx="33" ry="25" fill="#e4ebe3" stroke="#819390" stroke-width="1.5"/>
        <path d="M224 48 Q244 39 276 47" fill="none" stroke="#b2bfba" stroke-width="3"/>
        <g transform="translate(258 45) scale(1.6)">{@render fittings(valve,pin)}</g>
      </g>
    {/if}
    {#if vent>0}
      {#each [0,1,2,3] as i (i)}
        {@const f=(part(p,.105,.48)*3+i*.25)%1}
        <path d="M{199+4*Math.sin(f*7+i)} {68-47*f} q{-6+6*Math.cos(8*f+i)} -4 0 -9 q5 -6 0 -10" stroke="#b2c4c1" stroke-width={1.8+2.6*f} fill="none" opacity={vent*(1-f)}/>
      {/each}
    {/if}
    {#if lid<.25}<g opacity={.6*(1-4*lid)}>{@render steam(147,88,p)}</g>{/if}
  {/if}
{:else if step===9}
  <Cooker display="END">{@render chicken(1)}</Cooker>
  <g opacity=".55">{@render steam(143,85,p)}</g>
  {#if p<.62}
    {@const x=mix(211,158,dip)-91*taste}
    {@const y=mix(59,96,dip)-44*lift-9*taste}
    {@const full=ease(p,.20,.27)}
    <g transform="translate({x} {y}) rotate({-14+12*lift+26*taste}) scale(.8)" opacity={1-ease(p,.565,.62)}>
      {@render spoon()}
      <g transform="rotate(-20) scale({full})"><ellipse cy="-1" rx="12.2" ry="5.6" fill={sauce} stroke="#873d25" stroke-width=".8"/><path d="M-8 -2 q3 -2 6 -1.6" fill="none" stroke="#df9257" stroke-width="1.3"/></g>
    </g>
  {/if}
  {#if saltTime>0 && saltTime<1}
    <g opacity={ease(saltTime,0,.12)-ease(saltTime,.81,.98)}>{@render shaker(160,false,saltTime)}</g>
    {#each spiceSites as s (s.i)}
      {@const fall=part(saltTime,.12+.043*s.i,.43+.043*s.i)}
      {@const sx=160+5*Math.sin((.12+.043*s.i)*7*Math.PI)+s.x*4}
      {#if fall>0}<g transform="translate({mix(sx,160+16*s.x,fall)} {mix(63,96+3*s.y,fall*fall)})" opacity={1-ease(saltTime,.62+.026*s.i,.75+.024*s.i)}>{@render spice('salt',s.i)}</g>{/if}
    {/each}
  {/if}
{/if}

<style>
  /* The lid is the cooker's only transformed top-level part. Leave room to see its underside. */
  .pressure > :global(g > g[transform]) {
    translate: 0 var(--lid-offset);
    opacity: var(--lid-opacity);
  }
</style>
