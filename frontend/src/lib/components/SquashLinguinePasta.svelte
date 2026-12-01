<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import StickBlender from './CannelloniWithPumpkinAndBechamelBlender.svelte';
  import { burner, ripples, stream } from './CarbonaraFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { ribbons, water, waterMeasure, sauceJug } from './SquashLinguineFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#if step===7}
  {@const lower=ease(p,.04,.32)}
  {@const soften=ease(p,.24,.87)}
  <g transform="translate(160 118) scale(1.16) translate(-160 -112)">
    {@render burner(160,168,.85)}<SoupVessel fill={water}/>
    <g transform="translate(160 {90+22*lower}) scale(.89)">{@render ribbons(soften)}</g>
    <g transform="translate(160 112)">{@render ripples(p,.88)}</g>
    <g transform="translate(187 102)">{@render steam(p,.82)}</g>
  </g>
{:else if step===8}
  {@const dip=ease(p,.02,.15)-ease(p,.215,.34)}
  {@const fill=ease(p,.15,.22)}
  {@const move=ease(p,.33,.51)}
  {@const tilt=ease(p,.50,.61)-ease(p,.84,.96)}
  {@const angle=42*tilt}
  {@const rad=angle*Math.PI/180}
  {@const clear=ease(p,.85,.98)}
  {@const x=mix(160,84,move)-54*clear}
  {@const y=mix(118,65,move)-24*clear}
  {@const scale=mix(1.16,.71,move)}
  {@const lipX=x+60*scale*Math.cos(rad)}
  {@const lipY=y+60*scale*Math.sin(rad)}
  {@const empty=ease(p,.605,.83)}
  {@const slide=ease(p,.53,.66)}
  {@const fall=ease(p,.64,.82)}
  {@const nx=mix(x+39*scale*slide*Math.cos(rad),159,fall)}
  {@const ny=mix(y+39*scale*slide*Math.sin(rad),119,fall*fall)}
  <defs>
    <clipPath id="{id}-pot"><ellipse cx="160" cy="112" rx="61" ry="15"/></clipPath>
    <clipPath id="{id}-dip"><path d="M0 0 H320 V200 H235 V118 C235 140 85 140 85 118 V200 H0Z"/></clipPath>
  </defs>
  {#if move>0}
    <g opacity={move}>
      <g transform="translate(152 166) scale(.71 1) translate(-160 -162)">{@render basin()}</g>
      {#each [-27,-14,0,14,27] as dx,i (dx)}{@render stream(`M${159+dx} ${148-Math.abs(dx)*.14}q0 11 ${dx*.10} 20`,.67+.013*i,.94-.017*i,p,water,2.1)}{/each}
      <g transform="translate(159 119) scale(.84)">{@render colander()}</g>
    </g>
  {/if}
  {#if move<1}<g transform="translate(160 118) scale(1.16) translate(-160 -112)" opacity={1-move}>{@render burner(160,168,0)}</g>{/if}
  {#if clear<1}
    <g transform="translate({x} {y}) rotate({angle}) scale({scale}) translate(-160 -112)" opacity={1-clear}>
      <SoupVessel fill="#917b6d"/>
      <g clip-path="url(#{id}-pot)"><rect x={98+124*empty} y="96" width="124" height="34" fill={water} stroke="none"/></g>
    </g>
  {/if}
  {@render stream(`M${lipX} ${lipY} Q${lipX+10} ${lipY+6} 154 118`,.585,.855,p,water,7)}
  <g transform="translate({nx} {ny}) rotate({angle*(1-fall)}) scale({mix(.89*scale,.82,fall)} {mix(.89*scale,.85,fall)+.43*Math.sin(fall*Math.PI)})">{@render ribbons()}</g>
  <g clip-path={p<.33?`url(#${id}-dip)`:undefined}>
    <g transform="translate({mix(218,267,move)-54*dip} {mix(65,154,move)+70*dip}) rotate({-37*dip}) scale(.84)">{@render waterMeasure(.94*fill,fill*(1-dip))}</g>
  </g>
{:else if step===9}
  {@const tilt=ease(p,.015,.11)-ease(p,.265,.36)}
  {@const pour=ease(p,.125,.29)}
  {@const leave=ease(p,.285,.405)}
  {@const dip=ease(p,.355,.49)-ease(p,.83,.96)}
  {@const blend=ease(p,.475,.835)}
  {@const spin=part(p,.475,.835)*Math.PI*5}
  {@const bx=150+4*Math.sin(spin)}
  {@const by=52+73*dip+4*dip*Math.sin(spin*1.6)}
  {@const top=135+1.30*(32-48-12*pour)}
  {@const shaft=`translate(${bx} ${by}) rotate(${8+4*Math.sin(spin)}) scale(.95)`}
  <g transform="translate(151 135) scale(1.3)">{@render sauceJug(id,1,blend,spin,0,pour)}</g>
  {#if leave<1}
    <g transform="translate({179+52*leave} {59-19*leave}) rotate({-57*tilt}) scale(.82) translate(27 25)" opacity={1-leave}>{@render waterMeasure(.94*(1-pour),(1-pour)*(1-tilt))}</g>
    {@render stream(`M179 59Q175 69 162 ${top}`,.092,.31,p,water,5)}
  {/if}
  {#if p>.35 && p<.975}
    <defs>
      <clipPath id="{id}-over"><rect width="320" height={top+2}/></clipPath>
      <clipPath id="{id}-below"><rect x="118" y={top+2} width="60" height="65"/></clipPath>
    </defs>
    <g opacity={ease(p,.35,.42)-ease(p,.90,.975)}>
      <g clip-path="url(#{id}-over)"><g transform={shaft}><StickBlender/></g></g>
      <g clip-path="url(#{id}-below)" opacity=".38"><g transform={shaft}><StickBlender/></g></g>
    </g>
  {/if}
{/if}
