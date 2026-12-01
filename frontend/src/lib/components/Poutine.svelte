<svelte:options namespace="svg" />

<script lang="ts">
  import PoutineCut from './PoutineCut.svelte';
  import PoutineFry from './PoutineFry.svelte';
  import PoutineServing from './PoutineServing.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { burner } from './RisottoPot.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { ease, mix } from './ZucchiniKitchen.svelte';
  import { gravy } from './PoutineFood.svelte';
  let {step,progress:p}: {step:number;progress:number} = $props();
  const id = $props.id();
</script>

{#if step===1}
  <PoutineCut progress={p}/>
{:else if step===2 || step===4 || step===5}
  <PoutineFry {step} progress={p}/>
{:else if step===3}
  {@const tilt=ease(p,.02,.22)-ease(p,.42,.55)}
  {@const transfer=ease(p,.215,.44)}
  {@const leave=ease(p,.48,.65)}
  {@const heat=ease(p,.5,.9)}
  <g stroke="#43392d" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
    <g transform="translate(147 176) scale(.99 .76)">{@render burner(p>.45)}</g>
    <g transform="translate(147 118) scale(1.05)">{@render saucepan(id,transfer,gravy)}</g>
    {#if leave<1}
      {@const lx=mix(103,125,tilt)-139*leave}
      {@const ly=mix(38,60,tilt)-30*leave}
      {@render stream(lx,ly,132,119,gravy,7,ease(p,.194,.23)-ease(p,.412,.448))}
      <g transform="translate({lx} {ly}) rotate({100*tilt}) scale(.97) translate(-19 0)">
        {@render openedCan('bean',0)}
        <ellipse rx={16.6*(1-transfer)} ry={3.5*(1-transfer)} fill={gravy} stroke="none"/>
        <path d="M-18 10 Q0 16 18 10 V30 Q0 36 -18 30Z" fill="#a54736" stroke="none"/>
        <path d="M-10 22 q8 1 11 -3 l6 -2 -1 4 q-4 9 -12 7 q-3 -1 -4 -6Z M-10 23 q-7 -5 -5 -1 q1 4 6 4" fill="#ffebc5" stroke="#eed4a8" stroke-width=".8"/>
        <path d="M-8 22 q4 .6 8 -1" stroke={gravy} fill="none"/>
      </g>
    {/if}
    {#if heat>0}
      <g opacity={heat}>
        <path d="M103 119 q8 -3 15 -.8 m34 6 q11 2 21 -1 m-32 -11 q8 -2 17 0" fill="none" stroke="#b57a50"/>
        {@render steam(141,109,p)}
      </g>
    {/if}
  </g>
{:else if step>=6 && step<=8}
  <PoutineServing {step} progress={p}/>
{/if}
