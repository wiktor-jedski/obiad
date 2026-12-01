<svelte:options namespace="svg" />
<script lang="ts">
  import { serving } from './FishSoupUkhaFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { bowl, part, ease } from './ZucchiniKitchen.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const herbs=sites(25);
  const t=$derived(part(p,.06,.94));
  const lipX=$derived(143+22*ease(t,.18,.75)+3*Math.sin(t*35)*Math.sin(Math.PI*t));
</script>

<defs><clipPath id="{id}-rim"><ellipse rx="94.4" ry="23.5"/></clipPath></defs>
<g transform="translate(160 115) scale(1.35)">
  <g transform="translate(0 43) scale(1.02 .70)">{@render plate()}</g>
  {@render bowl()}
  <g transform="scale(.676 .604)" clip-path="url(#{id}-rim)">{@render serving()}</g>
  <g transform="translate(0 -14)">{@render steam(p,.92)}</g>
</g>

{#if t<1}
  <g transform={tipPose(Math.min(t,.81),lipX,62,38,67)} opacity={1-ease(t,.81,1)}>{@render plate()}</g>
{/if}
{#each herbs as h (h.i)}
  <g transform={feedPose(t,lipX,62,38,h.x,h.y,h.i/herbs.length,160+75*h.x,115+14.5*h.y)}>
    <g transform="rotate({h.angle}) scale(.83)">{@render chopped()}</g>
  </g>
{/each}
