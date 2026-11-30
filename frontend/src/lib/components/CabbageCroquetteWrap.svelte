<svelte:options namespace="svg" />

<script lang="ts">
  import type { Snippet } from "svelte";
  import { board, ease, mix, spoon } from "./ZucchiniKitchen.svelte";
  let {
    stage,
    progress: p,
    skin,
    filling,
    parcel,
  }: {
    stage: number;
    progress: number;
    skin: Snippet;
    filling: Snippet;
    parcel: Snippet;
  } = $props();
  const id = $props.id();
  const load = $derived(stage === 1 ? ease(p, 0.1, 0.54) : 1);
  const spread = $derived(stage === 1 ? ease(p, 0.49, 0.79) : 1);
  const folds = $derived(stage === 2 ? p : Number(stage > 2));
  const roll = $derived(stage === 3 ? ease(p, 0.07, 0.94) : 0);
  const front = $derived(mix(55, -57, roll));
</script>

{#snippet flap(side: number, turn: number)}
  {@const a = Math.PI * turn}
  <!-- Hinge the outer third about a fixed crease. Once the side passes vertical,
       its mirrored outer edge lies over the end of the filling. -->
  <g
    transform="translate({side * 38} 0) matrix({Math.cos(a)} {-0.28 *
      Math.sin(a) *
      side} 0 1 0 0) translate({-side * 38} 0)"
  >
    <g clip-path="url(#{id}-{side})">{@render skin()}</g>
  </g>
{/snippet}

{@render board()}
<defs>
  <clipPath id="{id}-center"
    ><rect x="-38.2" y="-60" width="76.4" height="120" /></clipPath
  >
  <clipPath id="{id}--1"
    ><rect x="-95" y="-60" width="57.2" height="120" /></clipPath
  >
  <clipPath id="{id}-1"
    ><rect x="37.8" y="-60" width="57.2" height="120" /></clipPath
  >
  <clipPath id="{id}-unrolled"
    ><rect
      x="-96"
      y="-61"
      width="192"
      height={Math.max(0, 61 + front)}
    /></clipPath
  >
</defs>
<g transform="translate(160 115)">
  {#if roll < 1}
    <g clip-path="url(#{id}-unrolled)">
      <g clip-path="url(#{id}-center)">{@render skin()}</g>
      {#if load === 1}<g
          transform="translate(0 21) scale({0.77 + 0.23 * spread} {1.1 -
            0.1 * spread})">{@render filling()}</g
        >{/if}
      {@render flap(-1, ease(folds, 0.06, 0.52))}
      {@render flap(1, ease(folds, 0.45, 0.94))}
    </g>
  {/if}
  {#if roll > 0}
    <g
      transform="translate(0 {mix(39, -34, roll)}) scale(1 {ease(
        roll,
        0,
        0.24,
      )})">{@render parcel()}</g
    >
  {/if}
  {#if stage === 1 && p < 0.96}
    {@const retreat = ease(p, 0.76, 0.96)}
    <g
      transform="translate({mix(-43, 0, load) +
        23 * spread +
        47 * retreat} {mix(-49, 25, load) - 65 * retreat}) rotate({-24 *
        load}) scale(.83)"
      opacity={1 - retreat}
    >
      {@render spoon()}
      {#if load < 1}<g transform="translate(0 -5) scale(.92)"
          >{@render filling()}</g
        >{/if}
    </g>
  {/if}
</g>
