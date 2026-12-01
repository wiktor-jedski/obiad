<svelte:options namespace="svg" />

<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { cube } from './BeefStewFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { pot } from './OssobucoFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { beef, panMarks } from './CarbonadaCriollaFood.svelte';
  let {progress:p}: {progress:number} = $props();
  const pan = [[78,108],[105,108],[130,109],[92,119],[119,120]];
  const loads = [0,1];
  const time = $derived(2*part(p,.018,.965));
  const batch = $derived(Math.min(1,Math.floor(time)));
  const f = $derived(time-batch);
  const tilt = $derived(21*(ease(f,.01,.12)-ease(f,.25,.34)));
  const rad = $derived(tilt*Math.PI/180);
  const plateGone = $derived(ease(time,1.27,1.39));
  const browned = $derived(ease(f,.275,.495));
  function liftPhase(group:number) { return part(f, group ? .742 : .51, group ? .993 : .736); }
  function spoonX(group:number,travel:number) {return mix(group ? 114 : 91, group ? 264 : 223, travel);}
  function spoonY(group:number,travel:number) {return mix(group ? 117 : 110, 117+batch*11,travel)-42*Math.sin(Math.PI*travel);}
</script>

<g transform="translate(106 113) scale(.71) translate(-160 -93)">
  {@render burner(160,177,.9)}{@render pot('#aa8563')}{@render panMarks((batch+browned)/2)}
</g>
<g transform="translate(247 125) scale(.88 .92)">{@render plate()}</g>
{#if plateGone<1}
  <g transform="translate({107-122*plateGone} {47-8*plateGone}) rotate({tilt}) scale(.81 .78) translate(-61 0)">{@render plate()}</g>
{/if}
{#each loads as group (group)}
  {@const q = liftPhase(group)}
  {@const travel = ease(q,.27,.76)}
  {#if q>0 && q<1}
    <g transform="translate({spoonX(group,travel)} {spoonY(group,travel)+4-21*(1-ease(q,0,.18))-9*ease(q,.88,1)}) rotate({-5-13*ease(q,.76,.93)}) scale(.86)" opacity={ease(q,0,.13)-ease(q,.91,1)}>{@render slotted()}</g>
  {/if}
{/each}
{#each beef as item,i (item)}
  {@const j = i%5}
  {@const b = Math.floor(i/5)}
  {@const same = b===batch}
  {@const group = j<2?0:1}
  {@const q = b<batch?1:same?liftPhase(group):0}
  {@const gather = ease(q,.07,.27)}
  {@const travel = ease(q,.27,.76)}
  {@const settle = ease(q,.76,.97)}
  {@const slide = b<batch?1:same?ease(f,.03+j*.018,.106+j*.021):0}
  {@const fall = b<batch?1:same?ease(f,.106+j*.021,.184+j*.021):0}
  {@const dx = .81*(-61+(j-2)*18)*(1-slide)}
  {@const dy = .78*(-6+b*10+(j%2)*2)*(1-slide)}
  {@const x = mix(107+dx*Math.cos(rad)-dy*Math.sin(rad),pan[j][0],fall)}
  {@const y = mix(47+dx*Math.sin(rad)+dy*Math.cos(rad),pan[j][1],fall*fall)}
  {@const slot = (group ? j-3 : j-.5)*12}
  {@const px = 247+(j-2)*17}
  {@const py = 119+b*12+(j%2)*2}
  <g transform="translate({mix(mix(x,spoonX(group,travel)+slot,gather),px,settle)} {mix(mix(y,spoonY(group,travel)+(j%2)*2,gather),py,settle)}) rotate({mix((j-2)*3+tilt*(1-fall),item.angle,settle)}) scale(.54 .50)">
    {@render cube(b<batch?1:same?browned:0)}
  </g>
{/each}
<g transform="translate(106 101) scale(.72)">{@render steam(p,ease(f,.26,.4)*(1-ease(f,.75,.98))*.84)}</g>
