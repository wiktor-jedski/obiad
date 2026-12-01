<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import SalmonAndNoodleParcels from './SalmonAndNoodleParcels.svelte';
  import { board, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { paper, weights, shell, tart, tin, tinFront, piercings } from './FlamicheFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet ovenCase(which:number,cook:number)}
  {#if which===17}
    {@render tart(.56*cook,0)}<g transform="scale(.89 .88)">{@render paper()}{@render weights()}</g>
  {:else if which===19}
    {@render tart(.56+.18*cook,.73*cook)}
  {:else if which===24}
    {@render tart(.74+.26*cook,.73+.27*cook,piercings.length,1,cook)}
  {/if}
{/snippet}
{#if step===15}
  <SalmonAndNoodleParcels step={1} progress={p} />
{:else if step===17 || step===19 || step===24}
  {@const reveal=ease(p,0,.19)}
  {@const open=ease(p,.025,.22)-ease(p,.49,.61)+ease(p,.82,.97)}
  {@const push=ease(p,.23,.49)}
  {@const cook=ease(p,.61,.82)}
  {@const setting=step===24?'190°C':'200°C'}
  {@const timing=step===17?'15–20 min':step===19?'7–10 min':'35–40 min'}
  <g opacity={reveal}><KitchenOven heat={1} door={open} {setting} {timing}>
    {#if push===1}<g transform="translate(160 96) scale(.61)">{@render ovenCase(step,cook)}</g>{/if}
  </KitchenOven></g>
  {#if push<1}<g transform="translate(160 {mix(124,96,push)}) scale({mix(1,.61,push)})">{@render ovenCase(step,0)}</g>{/if}
{:else if step===20 || step===25}
  {@const lower=step===20}
  {@const unload=ease(p,.18,.51)}
  {@const set=ease(p,.56,.90)}
  {@const close=1-ease(p,.52,.65)}
  {@const ox=lower?-29*unload:0}
  {@const os=lower?1-.13*unload:1}
  {@const dx=mix(160,lower?215:158,unload)}
  {@const dy=mix(96,lower?144:123,unload)}
  {@const ds=mix(.61,lower?.75:1,unload)}
  {@const setting=lower?`${Math.round(200-10*set)}°C`:'190°C'}
  {#if lower || unload<1}<g transform="translate({ox} {lower?2*unload:0}) scale({os})" opacity={lower?1:1-unload}>
    <KitchenOven heat={1-(lower?.15*set:0)} door={close} {setting} fanSetting={lower?`${Math.round(180-10*set)}°C`:undefined} timing={lower?undefined:'35–40 min'}>
      {#if unload===0}<g transform="translate(160 96) scale(.61)">{@render ovenCase(lower?19:24,1)}</g>{/if}
    </KitchenOven>
  </g>{/if}
  {#if unload>0}
    <g transform="translate({lower?214:158} {lower?156:136}) scale({lower?.70:.90} {lower?.61:.75}) translate(-160 -120)" opacity={unload}>{@render board()}</g>
    <g transform="translate({dx} {dy-13*Math.sin(Math.PI*unload)}) scale({ds})">
      {@render ovenCase(lower?19:24,1)}
      <g opacity={unload*(1-set)*.8}>{@render steam(1,-29,p)}</g>
    </g>
  {/if}
  {#if !lower && unload>.85}<g opacity={ease(unload,.85,1)}>{@render clock(74,54,'10 min',part(p,.51,.95))}</g>{/if}
{:else if step===26}
  {@const lift=ease(p,.04,.30)}
  {@const move=ease(p,.30,.57)}
  {@const lower=ease(p,.50,.70)}
  {@const slide=ease(p,.70,.85)}
  {@const finish=ease(p,.85,.98)}
  {@const cx=158+40*move-38*finish}
  {@const cy=123-45*lift+41*lower}
  {@const size=1-.10*move+.10*finish}
  {@const frame=`translate(${158-98*move} ${123+12*lift-47*move}) scale(${1-.48*move})`}
  <defs>
    <mask id="{id}-ring" maskUnits="userSpaceOnUse" x="-114" y="-49" width="228" height="115">
      <rect x="-114" y="-49" width="228" height="115" fill="white" stroke="none" />
      <ellipse cy="3" rx="80" ry="22" fill="black" stroke="none" />
    </mask>
  </defs>
  {#if move<1}<g transform="translate(158 136) scale(.90 .75) translate(-160 -120)" opacity={1-move}>{@render board()}</g>{/if}
  {#if move>0}<g transform="translate({198-38*finish} {139+5*finish}) scale({1.66+.15*finish} {1.52+.14*finish})" opacity={move}>{@render plate()}</g>{/if}
  {#if finish<1}
    <g transform={frame} mask="url(#{id}-ring)" opacity={1-finish}>{@render tin()}</g>
    <g transform="translate({cx-101*slide} {cy+21-96*slide}) scale({size-.40*slide})" opacity={1-finish}>
      <ellipse rx="89" ry="29" fill="#a7babd" stroke="#62787e" stroke-width="2" />
    </g>
  {/if}
  <g transform="translate({cx} {cy}) scale({size})">{@render shell(1,1,piercings.length,1,1)}</g>
  {#if finish<1}<g transform={frame} opacity={1-finish}>{@render tinFront()}</g>{/if}
{/if}
