<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { pot, jet, swirl } from './LaksaKingPrawnNoodlesFood.svelte';
  import { timer } from './PadThai.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { broth, sides, layers, prawnStage, morsel, surface, bubbling } from './ThaiCurryNoodleSoupFood.svelte';

  let { step, progress: p }: {step: number; progress: number} = $props();
  const id = $props.id();
  const oil = $derived(step===4 ? ease(p,.115,.39) : 1);
  const spread = $derived(step===4 ? 0 : step===5 ? ease(p,.35,.85) : 1);
  const stir = $derived(step===5 ? ease(p,.33,.92) : step===6 ? ease(p,.59,.94) : 0);
  const milk = $derived(step===7 ? part(p,0,.32) : Number(step>7));
  const stock = $derived(step===7 ? part(p,.32,.66) : Number(step>7));
  const cream = $derived(ease(milk,.31,.76));
  const dilute = $derived(ease(stock,.33,.81));
  const softened = $derived(step<6 ? 0 : step===6 ? .34*ease(p,.61,.96) : step<9 ? .34 : .34+.66*ease(p,.20,.93));
  const cooked = $derived(step<6 ? 0 : step===6 ? .74*ease(p,.59,.92) : step<9 ? .74 : .74+.26*ease(p,.12,.87));
  const rolling = $derived(step===8 ? ease(p,.10,.91) : step===9 ? 1-ease(p,.02,.40) : 0);
  const heat = $derived(step===4 ? .62*ease(p,.03,.35) : step===8 ? .62+.38*ease(p,.02,.38) : step===9 ? 1-.70*ease(p,.02,.35) : .62);
  const vegLoad = $derived(step===6 ? part(p,0,.32) : 1);
  const shrimpLoad = $derived(step===6 ? part(p,.29,.60) : 1);
  const noodleLoad = $derived(step===7 ? part(p,.66,1) : 1);
  const lipX = 149, lipY = 62, rim = 44;
</script>

{#snippet greenPaste()}
  <path d="M-15 2 Q-19 -3 -12 -6 Q-9 -11 -4 -8 Q1 -13 7 -8 Q13 -9 14 -5 Q21 -1 15 3 Q7 7 -3 5 Q-11 7 -15 2Z" fill="#71843f" stroke="#536338" stroke-width="1.5"/>
  <path d="M-11 -3 q4 -4 9 -3 m5 -1 6 2 m-13 6 6 -.5" fill="none" stroke="#adc170" stroke-width="1.8"/>
  <path d="m-8 1 1 -1 m13 -2 1.7 .6 m-6 -4 1.2 -1" stroke="#4c6737" stroke-width="1.3"/>
{/snippet}

{#snippet spoonful()}
  {@const approach = ease(p,.02,.19)}
  {@const tilt = ease(p,.14,.26)}
  {@const drop = part(p,.21,.31)}
  {@const out = ease(p,.28,.40)}
  {@const x = 145+20*approach}
  {@const y = 55+14*approach}
  {#if out<1}<g transform="translate({x+32*out} {y-23*out}) rotate({-48*tilt}) scale(.89)" opacity={1-out}>{@render spoon()}</g>{/if}
  {#if spread<1}
    <g transform="translate({x-4*tilt+14*spread*Math.sin(stir*Math.PI*4)} {mix(y-3,110,drop*drop)}) rotate({-22*tilt*(1-drop)}) scale({.77+.59*spread} {.78-.54*spread})" opacity={1-spread}>{@render greenPaste()}</g>
  {/if}
{/snippet}

{#snippet cookingSurface()}
  {@render burner(160,182,heat)}
  {@render pot('#897665')}
  {#if oil>0}
    <g transform="translate(159 112) scale({Math.sqrt(oil)})">
      <path d="M-57 -2 Q-47 -12 -16 -11 Q1 -14 27 -10 Q50 -11 60 -3 Q67 3 48 8 Q19 15 -7 12 Q-24 13 -46 8 Q-61 7 -57 -2Z" fill="#d5b561" stroke="#b99750" stroke-width="1.2"/>
      {#if step===4 || spread<1}
        <path d="M-46 -2 Q-36 -7 -28 -6 M6 8 Q17 10 29 6 M33 -7 l9 2" fill="none" stroke="#f9df92" stroke-width="1.65" transform="translate({2*Math.sin(p*15)} 0)" opacity={.5+.24*Math.sin(p*19)}/>
      {/if}
    </g>
  {/if}
  {#if spread>0}
    {@render surface(mix(161,160,spread),111,61*Math.sqrt(spread),13.3*Math.sqrt(spread),'#919343',spread)}
  {/if}
  {#if cream>0}
    {@const rx = (73+4*dilute)*Math.sqrt(cream)}
    {@const ry = (16.7+2.7*dilute)*Math.sqrt(cream)}
    {@const liquid = dilute===1 ? broth : `rgb(${mix(228,217,dilute)} ${mix(228,217,dilute)} ${mix(183,158,dilute)})`}
    {@render surface(mix(166,160,cream),112.3-2.3*dilute,rx,ry,liquid,cream)}
    {#if step===7 && milk>.28 && milk<.95}
      <clipPath id="{id}-pool"><ellipse cx={mix(166,160,cream)} cy="112.3" {rx} {ry}/></clipPath>
      <g clip-path="url(#{id}-pool)">{@render swirl(cream*.55,'#fff4d8',1-ease(milk,.71,.95),165,112)}</g>
    {/if}
    {#if step===7 && stock>.28 && stock<.96}
      {@render swirl(dilute*.38,'#d7b575',.77*(ease(stock,.28,.44)-ease(stock,.73,.96)))}
    {/if}
  {/if}
{/snippet}

{#snippet feedDish(t: number, enter = 1)}
  {#if t<1}<g transform={tipPose(t,lipX,lipY,rim,71)} opacity={enter*(1-ease(t,.83,.98))}>{@render bowl()}</g>{/if}
{/snippet}

{#snippet ingredients()}
  {#if step===6}
    {#if p<.32}{@render feedDish(vegLoad)}{/if}
    {#if p>=.29 && p<.60}{@render feedDish(shrimpLoad,ease(p,.29,.32))}{/if}
  {:else if step===7 && p>=.66}
    {@render feedDish(noodleLoad,ease(p,.66,.68))}
  {/if}
  {#each sides as side,j (side)}
    {#each layers as {piece,i} (piece)}
      {@const noodle = piece.kind==='noodles'}
      {@const shrimp = piece.kind==='prawn'}
      {@const t = noodle ? noodleLoad : shrimp ? shrimpLoad : vegLoad}
      {@const entry = noodle && step===7 ? ease(p,.66,.68) : shrimp && step===6 ? ease(p,.29,.32) : 1}
      {@const a = Math.PI*2*(step===6 ? stir : 0)}
      {@const dx = side*(34+piece.x)}
      {@const dy = piece.y}
      {@const bob = (step>=8 ? rolling*Math.sin(p*37+i*1.7+j)*1.8 : 0)}
      {@const tx = 160 + dx*Math.cos(a)-dy*4.8*Math.sin(a)}
      {@const ty = 110 + dx/4.8*Math.sin(a)+dy*Math.cos(a)+bob}
      {@const order = noodle ? .22+.54*j : shrimp ? (2*(i-7)+j)/5 : (2*(i-1)+j)/11}
      {#if (!noodle || step>=7) && entry>0}
        <g transform={feedPose(t,lipX,lipY,rim,dx/67,dy/10,order,tx,ty)} opacity={entry}>
          <g transform="rotate({(1-ease(t,.35,.87))*26}) scale({noodle && step===7 ? .70+.30*ease(t,.29,.85) : 1})">{@render morsel(id,piece,i,side,softened)}</g>
        </g>
      {/if}
    {/each}
  {/each}
{/snippet}

{#if step>=6}{@render prawnStage(id,cooked)}{/if}
{@render cookingSurface()}
{#if step>=6}{@render ingredients()}{/if}
{#if step===4}
  <g transform="translate(0 -8)">{@render oilBottle(.32*part(p,0,.58))}</g>
{:else if step===5}
  {@render spoonful()}
{:else if step===7}
  {#if p<.32}
    {@const tip = ease(milk,.03,.21)-ease(milk,.68,.88)}
    {@const leave = ease(milk,.76,.98)}
    {@render jet(milk,.22,.66,172,54,166,112,'#fff4dc',6.5)}
    <g transform="translate({172+41*leave} {54-13*leave}) rotate({-105*tip}) scale(.87) translate(18 0)" opacity={1-leave}>{@render tin('coconut',1-ease(milk,.22,.72))}</g>
  {:else if p<.66}
    <g opacity={ease(stock,0,.09)}>{@render pour(stock,174,61,110,'#d6b371',.89)}</g>
  {/if}
{/if}
{#if step===5 || step===6}
  {@const start = step===5 ? .32 : .58}
  {@const reach = ease(p,start,start+.045)-ease(p,.93,.99)}
  {#if reach>0}
    {#if step===5}{@render swirl(stir, '#c2b85c', .79*Math.sin(Math.PI*stir))}{/if}
    <g opacity={Math.min(1,reach*3)}><WoodenSpoon x={160+39*Math.sin(stir*4*Math.PI)+18*(1-reach)} y={111-7*Math.cos(stir*4*Math.PI)-32*(1-reach)} angle={22+16*Math.sin(stir*4*Math.PI)}/></g>
  {/if}
  {#if p>start}<g opacity={ease(p,start,start+.055)}>{@render timer(step===5 ? '1 min' : '3 min',part(p,start,.96))}</g>{/if}
{:else if step===8 || step===9}
  {@const simmer = step===8 ? ease(p,.06,.36) : 1}
  {@render bubbling(step===8 ? p*4.2 : 4.2+p*2.2,rolling,simmer)}
  <g opacity={simmer*(.46+.54*rolling)}>{@render steam(131,89,p)}{@render steam(188,85,p+.27)}</g>
  {#if step===9}<g opacity={ease(p,.11,.25)}>{@render timer('5 min',part(p,.20,.96))}</g>{/if}
{/if}
