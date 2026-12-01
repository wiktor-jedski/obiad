<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { sieve, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { veg, vegetable } from './TeriyakiChickenCasseroleFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const pour=$derived(part(p,.03,.48));
  const cook=$derived(ease(p,.53,.9));
  const lid=$derived(1-ease(p,.43,.57)+ease(p,.81,.97));
</script>

{@render burner(160,170,.58)}
<g transform="translate(160 113) scale(1.05) translate(-160 -112)"><SoupVessel fill="#a4cbcd"/></g>
<g transform="translate(160 106)">
  <clipPath id="{id}-insert"><rect x="-86" y="-35" width="206" height="39"/><ellipse cy="1" rx="64" ry="19"/></clipPath>
  <g clip-path="url(#{id}-insert)">{@render sieve()}</g>
  <path d="M-48 11q47 20 95 0" fill="none" stroke="#d7dfd1" stroke-width="2"/>
</g>
<!-- The packet pivots around its open end. Only pieces which have emerged from the bag are visible. -->
{#if pour<1}
  {@const leave=ease(pour,.80,1)}
  <g transform="translate({126-94*leave} {65-48*leave}) rotate({-5+43*ease(pour,.04,.32)})" opacity={1-leave}>
    <path d="M-77 -18l5 2 4 -3 5 2 5 -2 19 3 28 -3 8 4 5 -1 -4 9 2 6 -5 5 -23 2 -30 9 -10 -3 -5 2 1 -7 -4 -6Z" fill="#adc49a" stroke="#587363"/>
    <path d="M-74 -13l4 24m61 -25 4 12 -3 8" fill="none" stroke="#dce4bb" stroke-width="2"/>
    <path d="M-60 -12q13 2 26 0l11 -2 4 17 -38 9Z" fill="#f2ead0" stroke="#809373" stroke-width="1"/>
    <g transform="translate(-49 -2) scale(.43)">{@render vegetable(0,0)}</g><g transform="translate(-37 2) scale(.46)">{@render vegetable(1,0)}</g>
    <g transform="translate(-23 -3)" fill="none" stroke="#698165" stroke-width="1.3"><path d="M-4 -1h8l-1 4h-6Z M-5 -2h10 M-2 -4q-2 -2 0 -4 M1 -4q-2 -2 0 -4"/></g>
    <path d="M-2 -12l4 -2 -1 5 3 4 -4 5 -4 2Z" fill="#717b60" stroke="#627154" stroke-width="1"/>
  </g>
{/if}
{#each veg as s (s.i)}
  {@const fall=part(pour,.16+s.i*.024,.41+s.i*.024)}
  {#if fall>0}<g transform="translate({mix(125,160+48*s.x,fall)} {mix(65,103+11*s.y+2*cook,fall*fall)}) rotate({s.angle*.47+31*(1-fall)}) scale({.75-.04*cook})">{@render vegetable(s.i,cook)}</g>{/if}
{/each}
<g opacity={.35+.46*cook}>{@render steam(141,90-10*(1-lid),p)}{@render steam(181,88-13*(1-lid),p+.2)}</g>
<g transform="translate(160 104) scale(.72 .58) translate(-146 -120)">{@render cover(lid,cook)}</g>
