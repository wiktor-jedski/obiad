<svelte:options namespace="svg" />
<script lang="ts">
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { crustyBread } from './CarbonadaCriollaFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { wok } from './KitchenWok.svelte';
  import { foodDefs } from './MediterraneanPastaSaladFood.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { dressingBowl, greens, mixedPasta } from './ChilliPrawnLinguineFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet dressLeaves()}
  {@const tilt=ease(p,.02,.155)-ease(p,.80,.92)}
  {@const amount=part(p,.16,.80)}
  {@const sweep=part(amount,.07,.82)}
  {@const exit=ease(p,.87,1)}
  {@const targetX=160+(-47+94*sweep)*1.24}
  {@const targetY=125+3.5*Math.sin(5*Math.PI*sweep)}
  {@const lx=targetX-6}
  {@const ly=68-5*Math.sin(Math.PI*sweep)}
  <g transform="translate(160 128) scale(1.38 1.32)">{@render plate()}</g>
  <g transform="translate(160 126) scale(1.24 1.1)">{@render greens(amount)}</g>
  {@render stream(`M${lx} ${ly} Q${lx+4} ${ly+17} ${targetX} ${targetY}`,.115,.834,p,'#f1e8bd',3.3)}
  {#if exit<1}<g transform="translate({lx+77*exit} {ly-41*exit}) rotate({38*tilt}) scale(.79) translate(-56.8 0)" opacity={1-exit}>
    {@render dressingBowl(1,1,1,1-amount)}
  </g>{/if}
{/snippet}

{#snippet serving()}
  {@const scoop=ease(p,.085,.43)}
  {@const panOut=ease(p,.40,.58)}
  {@const reach=ease(p,0,.085)-ease(p,.44,.55)}
  {@const px=mix(80,134,scoop)}
  {@const py=mix(76,132,scoop)-43*Math.sin(Math.PI*scoop)}
  {@const size=mix(.63,1.10,scoop)}
  {@const tilt=ease(p,.47,.61)}
  {@const slide=ease(p,.55,.65)}
  {@const land=ease(p,.63,.79)}
  {@const saladOut=ease(p,.78,.9)}
  {@const bread=ease(p,.79,.98)}
  {@render foodDefs(id)}
  <g transform="translate(160 136) scale(1.50 1.63)">{@render plate()}</g>
  {#if panOut<1}<g transform="translate({80-123*panOut} {76-46*panOut}) scale(.63)" opacity={1-panOut}>{@render wok(1)}</g>{/if}
  {#if saladOut<1}<g transform="translate({237+115*saladOut} {66-21*saladOut}) rotate({-36*tilt}) scale(.68)" opacity={1-saladOut}>{@render plate()}</g>{/if}
  <g transform="translate({mix(237-40*slide,231,land)} {mix(66+24*slide,132,land*land)}) rotate({-36*tilt*(1-land)}) scale({mix(.65,.57,land)})">{@render greens(1)}</g>
  <g transform="translate({px} {py}) rotate({6*Math.sin(Math.PI*scoop)}) scale({size} {size*(1+.34*Math.sin(Math.PI*scoop))})">{@render mixedPasta(id,true)}</g>
  {#if reach>0}<g transform="translate({px+18*(1-reach)} {py-1-49*(1-reach)}) rotate(-8) scale(.86)" opacity={Math.min(1,4*reach)}>{@render tongs(1-reach+.57*ease(p,.425,.447))}</g>{/if}
  {#if bread>0}<g transform="translate({mix(372,231,bread)} {mix(77,81,bread)})">
    <g transform="scale(.59 .82)">{@render plate()}</g><g transform="translate(-1 -5) rotate(-8) scale(.96)">{@render crustyBread()}</g>
    <g transform="translate(7 -20)">{@render steam(p,.57)}</g>
  </g>{/if}
  <g transform="translate({px+12} {py-16})">{@render steam(p,.62)}</g>
{/snippet}

{#if step===16}{@render dressLeaves()}{:else if step===17}{@render serving()}{/if}
