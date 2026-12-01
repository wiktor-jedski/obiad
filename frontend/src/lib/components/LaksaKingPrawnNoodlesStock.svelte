<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { kettle, water } from './BeefStewFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { stockCube } from './CreamyCornSoupRecipeFood.svelte';
  import { part, ease, mix, spoon } from './ZucchiniKitchen.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const tip=$derived(ease(p,.12,.28)-ease(p,.58,.68));
  const poured=$derived(ease(p,.31,.60));
  const drop=$derived(ease(p,.08,.23));
  const dissolve=$derived(.23*poured+.77*ease(p,.62,.92));
  const orbit=$derived(part(p,.62,.94)*4*Math.PI);
  const top=$derived(129+1.85*(19-38*.7*poured));
  const color=$derived(`rgb(${mix(160,207,dissolve)} ${mix(199,171,dissolve)} ${mix(201,102,dissolve)})`);
</script>

<g transform="translate(144 129) scale(1.85)">{@render measuringCup(.7*poured,color)}</g>
{#if p<.25}
  {@const leave=ease(p,.09,.24)}
  <g transform="translate({136-32*leave} {64-3*leave}) rotate({-18*ease(p,0,.1)}) scale(.77)" opacity={1-leave}>{@render spoon()}</g>
{/if}
{#if dissolve<1}
  <g transform="translate({mix(136,140,drop)+9*Math.sin(orbit)*dissolve} {mix(60,158,drop*drop)}) rotate({17*drop+orbit*9}) scale({1.25*(1-dissolve)})" opacity={1-.41*poured}>{@render stockCube()}</g>
{/if}
{#if p<.72}
  {@const leave=ease(p,.60,.72)}
  {@const x=202-40*tip+12*leave}
  {@const y=38+30*tip}
  {@render jet(p,.253,.54,x,y,150,top,water,4.7)}
  <g transform="translate({x} {y}) rotate({-43*tip}) scale(.67) translate(66 42)" opacity={1-leave}>{@render kettle(1-poured,1,p,`${id}-kettle`,tip)}</g>
{/if}
{#if poured>0}
  <g opacity={poured*.82}>{@render steam(141,84,p)}</g>
  <g transform="translate(144 {top+2}) scale(1 .26)" opacity={dissolve*(1-ease(p,.90,.97))} fill="none" stroke="#ac8345" stroke-width="3">
    <path d="M-24 0Q-25 -14 -3 -12Q24 -10 21 5Q17 16 -1 11T-15 0" transform="rotate({orbit*26})"/>
  </g>
{/if}
{#if p>.56 && p<.99}
  {@const dip=ease(p,.56,.63)-ease(p,.91,.99)}
  <g opacity={Math.min(1,dip*4)}><WoodenSpoon x={144+16*Math.sin(orbit)} y={top+5+3*Math.cos(orbit)-45*(1-dip)} angle={15+8*Math.sin(orbit)}/></g>
{/if}
