<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Mitts from './FrenchOnionSoupMitts.svelte';
  import { cheeseToast, crock } from './FrenchOnionSoupFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam } from './PierogiFood.svelte';
  let {p}:{p:number}=$props();
  const camera=$derived(ease(p,.02,.15)-ease(p,.63,.79));
  const zoom=$derived(mix(.48,1,camera));
  const fx=$derived(mix(85,160,camera));
  const fy=$derived(mix(55,109,camera));
  const rack=$derived(ease(p,.15,.27)-ease(p,.60,.72));
  const door=$derived(ease(p,.025,.14)-ease(p,.275,.34)+ease(p,.50,.59)-ease(p,.729,.79));
  const x=$derived(mix(154,fx,rack));
  const y=$derived(mix(118,fy,rack)-6*Math.sin(Math.PI*rack));
  const size=$derived(mix(.90,zoom*.69,rack));
  const melt=$derived(ease(p,.31,.52));
  const grip=$derived(ease(p,.07,.145)-ease(p,.272,.31)+ease(p,.539,.60)-ease(p,.725,.777));
  const move=$derived(2*part(p,.765,.99));
  const receivingX=$derived(229+13*camera);
  const receivingY=142;
  const seats=[[29,2],[77,-2]];
</script>

{#snippet crockToast()}
  {@render crock(1)}
  {#each [-15,15] as dx,i (dx)}<g transform="translate({dx} {i?1:-1}) rotate({i?12:-12}) scale(.59)">{@render cheeseToast(melt)}</g>{/each}
{/snippet}

{#snippet loadedTray()}
  <g transform="scale(1 .60) translate(-159 -112)">{@render tray()}</g>
  <g transform="translate(-49 -14) scale(.81)">{@render crockToast()}</g>
  {#each seats as xy,i (xy)}
    {#if move<=i}<g transform="translate({xy[0]} {xy[1]}) rotate({i?6:-5}) scale(.68)">{@render cheeseToast(melt)}</g>{/if}
  {/each}
  <g transform="translate(0 1) scale(1.22 1)"><Mitts {grip}/></g>
{/snippet}

<g transform="translate({fx} {fy}) scale({zoom}) translate(-160 -109)">
  <KitchenOven {door} heat={1} setting="Grill">
    {#if rack===1}<g transform="translate(160 109) scale(.69)">{@render loadedTray()}</g>{/if}
  </KitchenOven>
</g>
{#if rack<1}<g transform="translate({x} {y}) scale({size})">{@render loadedTray()}</g>{/if}

<!-- The second crock never goes under the grill: its two cheese toasts slide in after the tray comes out. -->
<g transform="translate({receivingX} {receivingY}) scale(.87)" opacity={1-camera}>
  <g transform="translate(0 40) scale(.66)">{@render plate()}</g>
  {@render crock(1)}
  <g transform="translate(0 -8)">{@render steam(p,.48)}</g>
</g>
{#each seats as xy,i (xy)}
  {@const f=part(move-i)}
  {@const carry=ease(f,.17,.75)}
  {@const gripToast=ease(f,.015,.17)-ease(f,.77,1)}
  {@const sx=mix(x+size*xy[0],receivingX+(i?13:-13),carry)}
  {@const sy=mix(y+size*xy[1],receivingY+(i?1:-1),carry)-21*Math.sin(Math.PI*carry)}
  {#if f>0}
    {#if gripToast>0}<g transform="translate({sx+9+8*(1-gripToast)} {sy+3+3*(1-gripToast)}) rotate(19) scale(.66)" opacity={gripToast}>{@render spatula()}</g>{/if}
    <g transform="translate({sx} {sy}) rotate({mix(i?6:-5,i?12:-12,carry)}) scale({mix(.68*size,.52,carry)})">{@render cheeseToast(1)}</g>
  {/if}
{/each}
{#if p>.66}<g transform="translate({x-49*size} {y-24*size})" opacity={ease(p,.66,.75)}>{@render steam(p,.67)}</g>{/if}
