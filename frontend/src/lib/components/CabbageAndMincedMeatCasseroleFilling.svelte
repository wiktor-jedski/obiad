<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { butter, seasoning } from './BeefStroganoffFood.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { filling, porkBeef, kidney, ribbon } from './CabbageAndMincedMeatCasseroleFood.svelte';

  let { step, progress: t }: { step: number; progress: number } = $props();
  const deg = Math.PI / 180;
</script>

{#snippet speck(i: number)}
  <path d="M-2 -.8 l.8 -1.1 1.3 .8 -.8 .8Z" fill={i%2 ? '#f6e8cd':'#42372f'} stroke="none" />
{/snippet}

{#snippet stir(x: number, y: number, span: number, time: number)}
  {@const down = ease(time,0,.12)-ease(time,.86,1)}
  {@const lap = time*Math.PI*5}
  {#if down > 0}<g opacity={Math.min(1,3*down)}><WoodenSpoon x={x+span*Math.sin(lap)*down+30*(1-down)} y={y+6*Math.cos(lap)*down-45*(1-down)} angle={22+15*Math.sin(lap)} /></g>{/if}
{/snippet}

{#if step === 5 || step === 6}
  {@const fry = step === 5}
  {@const melt = fry ? ease(t,.035,.25) : 1}
  {@const brown = fry ? ease(t,.54,.91) : 1}
  {@const beat = fry ? part(t,.49,.98) : 1}
  {@const turn = Math.sin(beat*Math.PI)}
  {@const tilt = 26 * ease(t,.22,.33)}
  {@const amount = fry ? part(t,.22,.55) : 1}
  {@render burner(146,177,.8)}<Skillet />{@render fat(melt)}
  {#if melt < 1}<g transform="translate(146 {mix(100,120,ease(t,0,.035))}) scale({1-melt})">{@render butter()}</g>{/if}
  {#if fry && amount < 1}
    {@const retreat = ease(amount,.87,1)}
    <g transform="translate({107 - 174 * retreat} {74 - 56 * retreat}) rotate({tilt}) scale(.6) translate(-71 0)">{@render bowl()}</g>
  {/if}
  {#each porkBeef as s (s.i)}
    {@const at = .14 + .48*(1-s.x)/2}
    {@const slide = ease(amount,at-.14,at)}
    {@const fall = part(amount,at,at+.24)}
    {@const lx = (-71+50*s.x)*(1-slide)*.6}
    {@const ly = 11*s.y*(1-slide)*.6}
    {@const landX = mix(139+29*s.x,146+78*s.x,brown)}
    {@const landY = mix(115+11*s.y,120+24*s.y,brown)}
    <g transform="translate({mix(107+lx*Math.cos(tilt*deg)-ly*Math.sin(tilt*deg),landX,fall) + turn*5*Math.sin(beat*13+s.i)} {mix(74+lx*Math.sin(tilt*deg)+ly*Math.cos(tilt*deg),landY,fall*fall) + turn*3*Math.cos(beat*13+s.i)}) rotate({s.angle + 23*turn}) scale({mix(.62,1,fall)})">
      {@render mince(brown)}
      {#if !fry && t > .12+.65*s.i/porkBeef.length}{@render speck(s.i)}{/if}
    </g>
  {/each}
  {#if fry}
    <g opacity={brown * .7}>{@render steam(141,94,t)}</g>
    {@render stir(146,119,51,beat)}
  {:else}
    {@render seasoning(t,111,179,120)}
  {/if}
{:else if step === 7}
  {@const lift = ease(t,.02,.22)}
  {@const retreat = ease(t,.42,.55)}
  {@const lipX = mix(48,183,lift) + 243*retreat}
  {@const lipY = mix(120,72,lift) - 74*retreat}
  {@const scale = 1-.46*lift}
  {@const tilt = -28*lift}
  {@const angle = tilt*deg}
  {@const bx = mix(407,160,lift)}
  {@const stirred = ease(t,.66,.94)}
  {@const beat = part(t,.59,.98)}
  {@const motion = Math.sin(Math.PI*beat)}
  {@const can = ease(t,.43,.54)}
  {@const away = ease(t,.72,.83)}
  {@const beanX = 129 - 169 * (1-can+away)}
  {@const beanY = 76 - 40 * (1-can+away)}
  {@const beanTip = .49*can}
  <g transform="translate({-306*lift} 0)">{@render burner(146,177,.8*(1-lift))}</g>
  <g transform="translate({bx} 125)">{@render bowl()}</g>
  {#if t > .43 && away < 1}
    <g transform="translate({beanX} {beanY}) rotate({beanTip/deg}) scale(.43) translate(-71 0)">{@render bowl()}</g>
  {/if}
  <g transform="translate({lipX} {lipY}) rotate({tilt}) scale({scale}) translate(-48 -120)"><Skillet />{@render fat(1-ease(t,.25,.42))}</g>
  {#each filling as s (s.kind + s.i)}
    {#if s.kind === 'cabbage'}
      <g transform="translate({bx + mix(-10+44*s.x,54*s.x,stirred) + 4*motion*Math.sin(beat*14+s.i)} {125+10*s.y + 2.8*motion*Math.cos(beat*14+s.i)}) rotate({s.angle*.65+16*motion}) scale(.91)">
        {@render ribbon(s.i,1)}
      </g>
    {:else if s.kind === 'meat'}
      {@const at = .23+.10*(1-s.x)/2}
      {@const slide = ease(t,at-.09,at)}
      {@const fall = part(t,at,at+.10)}
      {@const dx = (98-78*s.x)*(1-slide)*scale}
      {@const dy = -24*s.y*(1-slide)*scale}
      {@const toX = bx+mix(23+26*s.x,54*s.x,stirred)+motion*4*Math.sin(beat*14+s.i)}
      {@const toY = 125+10*s.y+motion*2.8*Math.cos(beat*14+s.i)}
      <g transform="translate({mix(lipX+dx*Math.cos(angle)-dy*Math.sin(angle),toX,fall)} {mix(lipY+dx*Math.sin(angle)+dy*Math.cos(angle),toY,fall*fall)}) rotate({s.angle+tilt*(1-fall)+15*motion}) scale({mix(scale,.9,fall)})">
        {@render mince(1)}{@render speck(s.i)}
      </g>
    {:else if t > .43}
      {@const at = .55+.09*(1-s.x)/2}
      {@const slide = ease(t,at-.057,at)}
      {@const fall = part(t,at,at+.092)}
      {@const dx = (-71+47*s.x)*(1-slide)*.43}
      {@const dy = 9*s.y*(1-slide)*.43}
      {@const toX = bx+mix(-24+22*s.x,54*s.x,stirred)+motion*3*Math.sin(beat*14+s.i)}
      <g transform="translate({mix(beanX+dx*Math.cos(beanTip)-dy*Math.sin(beanTip),toX,fall)} {mix(beanY+dx*Math.sin(beanTip)+dy*Math.cos(beanTip),125+10*s.y+motion*2.8*Math.cos(beat*14+s.i),fall*fall)}) rotate({s.angle + 16*motion}) scale({mix(.57,.9,fall)})">
        {@render kidney()}
      </g>
    {/if}
  {/each}
  {@render stir(160,124,39,beat)}
{/if}
