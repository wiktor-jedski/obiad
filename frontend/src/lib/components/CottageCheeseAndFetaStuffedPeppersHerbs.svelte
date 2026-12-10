<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { sprig } from "./ChickenCouscousFood.svelte";
  import { board, ease, mix, part } from "./ZucchiniKitchen.svelte";

  let { progress }: { progress: number } = $props();
  const id = $props.id();
  const chiveEnds = [-47, -34, -22, -10, 2, 14, 26, 38, 48];
  const parsleyEnds = [-39, -28, -17, -6, 5, 16, 27, 38];
  const bands = [-34, -12, 0, 12, 32];
  const stalks = [-12, -6, 1, 8, 15];
  const chiveCuts = $derived(7 * part(progress, 0.035, 0.405));
  const lanes = $derived(3 * part(progress, 0.43, 0.62));
  const cross = $derived(6 * part(progress, 0.642, 0.96));
</script>

{#snippet crossKnife(
  t: number,
  edges: number[],
  x: number,
  y: number,
  fade: number,
)}
  {@const n = Math.min(edges.length - 3, Math.floor(t))}
  {@const f = t - n}
  {@const bladeX = mix(
    edges[n + 1],
    edges[Math.min(n + 2, edges.length - 2)],
    ease(f, 0.77, 1),
  )}
  {@const travel = part(f, 0.08, 0.67) - ease(f, 0.72, 0.95)}
  <g opacity={fade}>
    <ChefKnife
      transform="translate({x + bladeX} {y -
        34 +
        69 * travel}) rotate(-106) scale(.60) translate(48 22)"
    />
  </g>
{/snippet}

{@render board()}
<defs>
  {#each stalks as y, r (y)}
    <g id="{id}-chive-{r}" transform="translate(0 {y})">
      <path
        d="M{-44 + (r % 3)} 0 Q-10 {-2 - (r % 2)} {44 - (r % 3)} {-3 +
          (r % 2)} Q19 {2 + (r % 2)} -8 2.2 L{-44 + (r % 3)} 3Z"
        fill={r % 2 ? "#477e47" : "#619453"}
        stroke="#3a6641"
        stroke-width="1"
      />
      <path
        d="M-40 .9 Q-13 -.7 18 -1"
        fill="none"
        stroke="#9db96b"
        stroke-width=".8"
      />
    </g>
  {/each}
  <g id="{id}-parsley">
    <g transform="translate(-5 -7) rotate(-8) scale(1.02)">{@render sprig()}</g>
    <g transform="translate(5 8) rotate(15) scale(.97)">{@render sprig()}</g>
  </g>
</defs>

<!-- Each tube splits as the knife point crosses that stalk. The last cut frees both end pieces. -->
<g transform="translate(102 122)">
  {#each chiveEnds.slice(0, -1) as left, col (left)}
    <clipPath id="{id}-tube-cut-{col}"
      ><rect
        x={left}
        y="-24"
        width={chiveEnds[col + 1] - left}
        height="50"
      /></clipPath
    >
    {#each stalks as y, r (y)}
      {@const hit = Math.min(col, 6) + 0.08 + (0.59 * (34 + y + 1)) / 69}
      {@const free = ease(chiveCuts, hit, hit + 0.17)}
      <g
        transform="translate({(col - 3.5) * 2.8 * free} {((r - 2) * 1.6 +
          (col % 2) * 1.6) *
          free})"
      >
        <use href="#{id}-chive-{r}" clip-path="url(#{id}-tube-cut-{col})" />
      </g>
    {/each}
  {/each}
</g>

<!-- Leafy parsley is chopped in two directions, rather than into lengths like the chives. -->
<g transform="translate(213 119)">
  {#each bands.slice(0, -1) as top, r (top)}
    {#each parsleyEnds.slice(0, -1) as left, col (left)}
      {@const right = parsleyEnds[col + 1]}
      {@const slit = Math.min(r, 2) + 0.08 + (0.57 * (41 - left)) / 84}
      {@const gap = (r - 1.5) * 2.7 * ease(lanes, slit, slit + 0.12)}
      {@const hit =
        Math.min(col, 5) +
        0.08 +
        (0.59 * (34 + (bands[r + 1] + top) / 2 + gap)) / 69}
      {@const loose = ease(cross, hit, hit + 0.15)}
      <clipPath id="{id}-leaf-cut-{r}-{col}"
        ><rect
          x={left}
          y={top}
          width={right - left}
          height={bands[r + 1] - top}
        /></clipPath
      >
      <g
        transform="translate({(col - 3) * 3.2 * loose} {gap +
          ((r - 1.5) * 2 + (col % 2) * 1.5) * loose})"
      >
        <use href="#{id}-parsley" clip-path="url(#{id}-leaf-cut-{r}-{col})" />
      </g>
    {/each}
  {/each}
</g>

{#if progress < 0.425}
  {@render crossKnife(
    chiveCuts,
    chiveEnds,
    102,
    122,
    1 - ease(progress, 0.405, 0.425),
  )}
{:else if progress < 0.64}
  {@const n = Math.min(2, Math.floor(lanes))}
  {@const f = lanes - n}
  {@const slide = part(f, 0.08, 0.65) - ease(f, 0.7, 0.95)}
  {@const y = mix(bands[n + 1], bands[Math.min(n + 2, 3)], ease(f, 0.71, 1))}
  <g opacity={ease(progress, 0.425, 0.43) - ease(progress, 0.62, 0.64)}>
    <ChefKnife
      transform="translate({254 - 84 * slide} {119 +
        y -
        10 *
          Math.sin(
            Math.PI * part(f, 0.7, 0.95),
          )}) rotate(-55) scale(.67) translate(48 22)"
    />
  </g>
{:else if progress < 0.99}
  {@render crossKnife(
    cross,
    parsleyEnds,
    213,
    119,
    ease(progress, 0.64, 0.65) - ease(progress, 0.96, 0.99),
  )}
{/if}
