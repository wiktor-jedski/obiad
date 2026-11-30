<svelte:options namespace="svg" />

<script lang="ts">
  import type { Snippet } from "svelte";

  let {
    back = 0,
    front = 0,
    left = 0,
    right = 0,
    baked = false,
    children,
  }: {
    back?: number;
    front?: number;
    left?: number;
    right?: number;
    baked?: boolean;
    children?: Snippet;
  } = $props();

  // Local coordinates run along the parcel, across it, and up from the counter.
  // Beyond each end crease the paper tapers, then actually rotates UNDER the base.
  function point(x: number, across: number, height: number) {
    const overhang = Math.max(0, Math.abs(x) - 43);
    const tuck = x < 0 ? left : right;
    const angle = Math.PI * tuck;
    const px = overhang ? Math.sign(x) * (43 + overhang * Math.cos(angle)) : x;
    const z =
      height * (1 - (overhang / 25) * (0.72 + 0.28 * tuck)) -
      overhang * (0.58 * Math.sin(angle) + 0.07 * tuck);
    return `${px - 0.17 * across},${0.64 * across - z}`;
  }

  const paper = $derived(baked ? "#ddbb89" : "#edd8b4");
  const inner = $derived(baked ? "#d3aa76" : "#e5c89e");
  const edge = $derived(baked ? "#976e48" : "#af8862");
  const sides = [-1, 1];
</script>

{#snippet base(a: number, b: number)}
  <path
    d="M{point(a, -18, 0)} L{point(b, -18, 0)} {point(b, 18, 0)} {point(
      a,
      18,
      0,
    )}Z"
    fill={paper}
    stroke="none"
  />
{/snippet}

{#snippet flap(a: number, b: number, side: number, fold: number)}
  {@const roll = Math.PI * fold}
  {@const hinge = side * 18}
  {@const knee = hinge + side * 20 * Math.cos(roll / 2)}
  {@const top = (side === -1 ? 20 : 21) * Math.sin(roll / 2)}
  {@const lip = knee + side * 30 * Math.cos(roll)}
  {@const rise = top + 30 * Math.sin(roll)}
  <path
    d="M{point(a, hinge, 0)} L{point(b, hinge, 0)} {point(b, knee, top)} {point(
      a,
      knee,
      top,
    )}Z"
    fill={fold > 0.42 ? inner : paper}
    stroke="none"
  />
  <path
    d="M{point(a, knee, top)} L{point(b, knee, top)} {point(
      b,
      lip,
      rise,
    )} {point(a, lip, rise)}Z"
    fill={paper}
    stroke="none"
  />
  <g fill="none">
    <path
      d="M{point(a, knee, top)} L{point(b, knee, top)}"
      stroke={edge}
      stroke-width="1.2"
      opacity={fold}
    />
    <path
      d="M{point(a, lip, rise)} L{point(b, lip, rise)}"
      stroke={fold > 0.2 ? "#805f47" : "#ad8d6d"}
      stroke-width="1.6"
    />
    {#each [a, b] as x (x)}
      {#if Math.abs(x) === 68 || (x === -43 && left > 0.5) || (x === 43 && right > 0.5)}
        <path
          d="M{point(x, hinge, 0)} L{point(x, knee, top)} {point(x, lip, rise)}"
          stroke={edge}
          stroke-width="1.5"
        />
      {/if}
    {/each}
  </g>
{/snippet}

<!-- Folded-under tails are painted first, so a closed parcel cannot show food or a flap through its top. -->
{#each sides as side (side)}
  {@const a = side < 0 ? -68 : 43}
  {@const b = side < 0 ? -43 : 68}
  {@render base(a, b)}
  {#if back > 0.85 && front > 0.85}
    <path
      d="M{point(side * 68, -18, 0)} L{point(side * 68, 18, 0)} {point(
        side * 68,
        18,
        20,
      )} {point(side * 68, -18, 20)}Z"
      fill="#936f50"
      stroke="none"
    />
  {/if}
  {@render flap(a, b, -1, back)}
  {@render flap(a, b, 1, front)}
  <path
    d="M{point(side * 68, -18, 0)} L{point(side * 68, 18, 0)}"
    fill="none"
    stroke={edge}
    stroke-width="1.5"
  />
{/each}
{@render base(-43, 43)}
{#if back <= 0.5}{@render flap(-43, 43, -1, back)}{/if}
{#if (back < 1 || front < 1) && children}{@render children()}{/if}
{#if back > 0.5}{@render flap(-43, 43, -1, back)}{/if}
{@render flap(-43, 43, 1, front)}

{#each sides as side (side)}
  {@const tuck = side < 0 ? left : right}
  {#if tuck > 0}
    <!-- Corner creases stay on the top face; the tongue itself disappears beneath it. -->
    <path
      d="M{point(side * 43, 14, 21)} L{point(side * 36, 4, 21)} M{point(
        side * 43,
        -10,
        21,
      )} L{point(side * 39, -4, 21)}"
      fill="none"
      stroke={edge}
      stroke-width="1.15"
      opacity={tuck}
    />
  {/if}
  {#if !baked && tuck > 0.05 && tuck < 0.95}
    <g
      transform="scale({side} 1)"
      fill="none"
      stroke="#b5d7d5"
      stroke-width="2.1"
    >
      <path d="M72 6 Q73 30 45 22 m6 -3 -6 3 4 5" />
    </g>
  {/if}
{/each}
