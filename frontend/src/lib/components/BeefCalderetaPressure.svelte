<svelte:options namespace="svg" />
<script lang="ts">
  import Cooker,{ fittings } from './BlackBeansHotpotCooker.svelte';
  import { steam, cover } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { part, ease } from './ZucchiniKitchen.svelte';
  import { stew } from './BeefCalderetaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const sealing=$derived(step===9);
  const lid=$derived(sealing?ease(p,.025,.27):1-ease(p,.75,.98));
  const lock=$derived(sealing?ease(p,.28,.40):1-ease(p,.63,.74));
  const valve=$derived(sealing?1-ease(p,.40,.48):ease(p,.045,.18));
  const pin=$derived(sealing?ease(p,.49,.59):1-ease(p,.44,.58));
  const elapsed=$derived(part(p,.60,.965));
</script>

{#if step===9 || step===11}
  {@const display=sealing?(p<.28?'BOIL':p<.60?'HEATING':elapsed===1?'END':`HI ${Math.ceil(30*(1-elapsed))}:00`):'END'}
  <Cooker {lid} {lock} {pin} {valve} {display}>{@render stew(1,sealing?.25:.60,sealing?1-lid:.08*(1-lid),p)}</Cooker>
  {#if sealing}
    {#if elapsed>0}<g opacity={ease(p,.60,.65)}>{@render clock(57,40,'30 min',elapsed)}</g>{/if}
  {:else}
    {@const zoom=1-ease(p,.59,.65)}
    {#if zoom>0}<g opacity={zoom}>
      <path d="M200 71 L231 54" stroke="#889996" stroke-width="1.3" fill="none"/>
      <ellipse cx="252" cy="42" rx="33" ry="25" fill="#e2e8de" stroke="#879a96" stroke-width="1.55"/>
      <g transform="translate(261 47) scale(1.7)">{@render fittings(valve,pin)}</g>
    </g>{/if}
    {@const jet=ease(p,.12,.19)-ease(p,.36,.45)}
    {#if jet>0}{#each [-1,0,1] as i (i)}
      {@const f=(part(p,.12,.45)*2+i*.333+1)%1}
      <path d="M{199+3*i+4*f} {68-35*f}q{-4+4*Math.sin(f*11+i)} -6 0 -12t0 -12" fill="none" stroke="#acbfbd" stroke-width={1.7+2.7*f} opacity={jet*(1-f)}/>
    {/each}{/if}
    {#if lid<.3}<g opacity={.6*(1-lid/.3)}>{@render steam(141,84,p)}</g>{/if}
  {/if}
{:else if step===14}
  {@const lower=ease(p,.045,.32)}
  {@const cook=part(p,.34,.95)}
  <Cooker display="SIMMER">{@render stew(1,1,.42,p,true)}</Cooker>
  <g transform="translate(160 {95+38*(1-lower)}) scale(.84 .66) translate(-146 -120)">{@render cover(1-lower,.87*ease(cook))}</g>
  <g opacity={.44*lower}>{@render steam(215,89,p)}</g>
  {#if cook>0}<g opacity={ease(p,.34,.40)}>{@render clock(54,48,'5–7 min',cook)}</g>{/if}
{/if}
