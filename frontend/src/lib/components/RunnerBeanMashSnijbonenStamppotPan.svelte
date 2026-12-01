<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { butter } from './RadishPieFood.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { steam, plate } from './PierogiFood.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { part, ease } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { timer } from './PadThai.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { bacon, ingredient, vegetables, kinds, lardons } from './RunnerBeanMashSnijbonenStamppotFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
</script>

{#snippet saute()}
  {@const stage=step-11}
  {@const load=part(p,.01,.43)}
  {@const stir=part(p,.37,.96)}
  {@const turn=2*Math.PI*part(stir,.1,.91)}
  {@const dip=ease(stir,0,.13)-ease(stir,.90,1)}
  {@const soft=ease(p,.40,.91)}
  {@const lipX=stage===1?162:129}
  {@const rim=stage===1?28:43}
  {@render burner(146,169,.61)}<Skillet/>
  <g opacity=".65">{@render fat(1)}</g>
  {#if load<1}<g transform={tipPose(load,lipX,62,rim,stage===2?60:67)}>
    {#if stage===2}{@render colander()}{:else}{@render plate()}{/if}
  </g>{/if}
  {#each vegetables as s (s.key)}
    {@const idx=kinds.indexOf(s.kind)}
    {#if idx<=stage}
      {@const x=146+74*(s.x*Math.cos(turn)-s.y*Math.sin(turn))}
      {@const y=120+19*(s.x*Math.sin(turn)+s.y*Math.cos(turn))}
      {@const fry=idx===stage?soft:1}
      <g transform="{idx===stage?feedPose(load,lipX,62,rim,s.x,s.y,s.order,x,y):`translate(${x} ${y})`} rotate({s.angle+turn*180/Math.PI}) scale({s.kind==='bean'?.85:.86})">
        {@render ingredient(s.kind,s.i,s.kind==='bean'?1:fry)}
      </g>
    {/if}
  {/each}
  {#if dip>0}<g opacity={Math.min(1,dip*4)}><WoodenSpoon x={146+53*Math.cos(turn)} y={122+14*Math.sin(turn)-35*(1-dip)} angle={22+16*Math.sin(turn)}/></g>{/if}
  <g transform="translate(153 95)">{@render steam(p,.17+.36*soft)}</g>
  <g transform="translate(246 0) scale(.83)" opacity={ease(p,.35,.47)}>{@render timer(['3–4 min','30 s','2–3 min'][stage],stir)}</g>
{/snippet}

{#snippet fryBacon()}
  {@const load=part(p,.012,.37)}
  {@const sear=ease(p,.30,.75)}
  {@const swirl=2*Math.PI*ease(p,.36,.67)}
  {@const reach=ease(p,.30,.38)-ease(p,.66,.74)}
  {@const tested=lardons[2]}
  {@render burner(146,169,.73)}<Skillet metalHandle/>
  {@render fat(sear,.98*sear)}
  {#if load<1}<g transform={tipPose(load,125,65,41,67)}>{@render plate()}</g>{/if}
  {#each lardons as s (s.i)}
    {@const turn=ease(p,.38+.009*s.i,.53+.009*s.i)}
    {@const x=146+73*(s.x*Math.cos(swirl)-s.y*Math.sin(swirl))}
    {@const y=119+19*(s.y*Math.cos(swirl)+s.x*Math.sin(swirl))}
    <g transform="{feedPose(load,125,65,41,s.x,s.y,s.i/(lardons.length-1),x,y)} translate(0 {-4*Math.sin(turn*Math.PI)}) rotate({s.angle*.72+180*turn}) scale({s.i===tested.i?1.13:.83} {(s.i===tested.i?1.13:.83)*(1-.42*Math.sin(turn*Math.PI))})">{@render bacon(sear)}</g>
  {/each}
  {#if reach>0}<g opacity={Math.min(1,reach*4)}><WoodenSpoon x={146+48*Math.cos(swirl)} y={119+14*Math.sin(swirl)-36*(1-reach)} angle={25+16*Math.cos(swirl)}/></g>{/if}
  <g transform="translate(137 92)">{@render steam(p,.44*sear)}</g>
  <g transform="translate({146+73*tested.x-171} {119+19*tested.y-134})">{@render thermometer(part(p,.14,1),'71°C')}</g>
{/snippet}

{#if step===10}
  {@const melt=ease(p,.08,.91)}
  {@render burner(146,169,.61)}<Skillet/>
  <g opacity=".65">{@render fat(Math.sqrt(melt))}</g>
  {#if melt<1}<g transform="translate(146 120) scale({1-melt})">{@render butter()}</g>{/if}
{:else if step>=11 && step<=13}{@render saute()}
{:else if step===20}{@render fryBacon()}{/if}
