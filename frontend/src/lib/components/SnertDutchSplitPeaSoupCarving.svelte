<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Slices from './SnertDutchSplitPeaSoupSlices.svelte';
  import { board,part,ease,mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { pork,bone,belly,pot,peaSurface,stock,simmer } from './SnertDutchSplitPeaSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const seam=[[-35,-6],[-29,-12],[-22,-16],[-13,-19],[-5,-20],[2,-18],[11,-16],[19,-16.5],[27,-17],[34,-15],[37,-13]];
</script>

{#if step===9}
  {@const cut=10*part(p,.12,.645)}
  {@const j=Math.min(9,Math.floor(cut))}
  {@const f=cut-j}
  {@const x=mix(seam[j][0],seam[j+1][0],f)}
  {@const y=mix(seam[j][1],seam[j+1][1],f)}
  {@const take=ease(p,.708,.93)}
  {@const away=ease(p,.93,.997)}
  <g transform="translate(-7 -20) scale(1.05 1.18)">{@render board()}</g>
  <g transform="translate(153 138) scale(1.53)">
    {@render pork(1,false)}
    <g transform="translate({26*take} {-24*take-7*Math.sin(Math.PI*take)}) rotate({12*take})">{@render bone()}</g>
    <clipPath id={id+'-seam'}><rect x="-38" y="-29" width={Math.max(0,x+38)} height="29"/></clipPath>
    <path d="M-35 -6 Q-21 -23 -5 -20 Q6 -17 12 -16 Q26 -19 37 -13" clip-path="url(#{id}-seam)" stroke="#9f7761" stroke-width="1.25" fill="none" opacity={Math.min(1,cut)}/>
    {#if p<.707}<g opacity={ease(p,.005,.075)-ease(p,.65,.707)}><ChefKnife transform="translate({x} {y-23*(1-ease(p,.024,.12)+ease(p,.646,.705))}) rotate({-24+3*Math.sin(cut*3)}) scale(.55) translate(48 22)"/></g>{/if}
    {#if p>.649 && away<1}<g transform="translate({17+26*take+8*away} {-20-24*take-7*Math.sin(Math.PI*take)-21*(1-ease(p,.649,.708)+away)}) rotate(19) scale(.57)" opacity={ease(p,.649,.69)-away}>{@render tongs(1-ease(p,.68,.708)+away)}</g>{/if}
  </g>
{:else if step===10}
  {@const move=ease(p,.78,.932)}
  {@const out=ease(p,.932,.995)}
  <g transform="translate(-7 13) scale(.70 .91)">{@render board()}</g>
  <g transform="translate(104 156) scale(.91 1.27)">{@render plate()}</g>
  <g transform="translate(251 116) scale(.66) translate(-160 -112)">
    {@render pot(.34,stock)}{@render peaSurface(1)}<g transform="translate(183 109) scale(.44 .40)">{@render belly()}</g>{@render simmer(p,.19)}
  </g>
  {#if p>.74 && out<1}<g transform="translate({mix(112,108,move)+20*out} {mix(115,152,move)-17*Math.sin(Math.PI*move)-27*out}) scale(.86)" opacity={ease(p,.74,.784)-out}>{@render slotted()}</g>{/if}
  <g transform="translate(70 108) scale(1.06)"><Slices kind="chop" progress={part(p,.018,.746)} {move} toX={-2} toY={43}/></g>
{:else if step===15}
  {@const move=ease(p,.833,.956)}
  {@const out=ease(p,.956,.994)}
  <g transform="translate(-4 -26) scale(1.03 1.26)">{@render board()}</g>
  <g transform="translate(253 142) scale(.49 .62)">{@render plate()}</g>
  {#if p>.804 && out<1}<g transform="translate({mix(72,249,move)+15*out} {mix(102,143,move)-18*Math.sin(Math.PI*move)-23*out}) scale(.75)" opacity={ease(p,.805,.838)-out}>{@render slotted()}</g>{/if}
  <g transform="translate(71 99) scale(1.03)"><Slices kind="sausage" progress={part(p,.018,.417)} {move} toX={161} toY={41}/></g>
  <g transform="translate(75 146) scale(1.07)"><Slices kind="belly" progress={part(p,.423,.803)}/></g>
{/if}
