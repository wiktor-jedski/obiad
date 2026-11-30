<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from "./SoupVessel.svelte";
  import Skillet from "./Skillet.svelte";
  import {
    burner,
    spaghetti,
    ripples,
    measuringCup,
    stream,
    fat,
    meat,
  } from "./CarbonaraFood.svelte";
  import { bowl, sieve, ease, mix, part } from "./ZucchiniKitchen.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const salt = Array.from({ length: 16 }, (_, i) => ({
    x: ((i * 7) % 13) - 6,
    n: i,
  }));
</script>

{#snippet pot(pasta: boolean, intensity = 1)}
  <SoupVessel fill="#a8c9c4" />
  <g transform="translate(160 112)">
    {#if pasta}<g transform="scale(.87)">{@render spaghetti()}</g>{/if}
    {@render ripples(p, intensity)}
  </g>
{/snippet}

{#if step === 2}
  {@const saltTip = ease(p, 0.23, 0.36) - ease(p, 0.61, 0.8)}
  {@render burner(160, 168, 0.8)}
  {@render pot(false, 0.16 + 0.84 * ease(p, 0.08, 0.92))}
  <g
    transform="translate({203 - 7 * saltTip} {51 - 4 * saltTip}) rotate({-46 *
      saltTip}) scale(.36)"
  >
    {@render bowl()}
    <ellipse
      rx={51 * (1 - ease(p, 0.34, 0.61))}
      ry={10 * (1 - ease(p, 0.34, 0.61))}
      fill="#faf1d8"
      stroke="#b3aa99"
    />
  </g>
  {#each salt as grain (grain)}
    {@const drop = part(p, 0.325 + grain.n * 0.013, 0.48 + grain.n * 0.013)}
    {#if drop > 0 && drop < 1}
      <path
        d="M{179 + grain.x * 0.45 - 19 * drop} {62 +
          47 * drop * drop} l2 -1 1 2 -2 1z"
        fill="#fff7de"
        stroke="#ab9979"
        stroke-width=".65"
      />
    {/if}
  {/each}
{:else if step === 3}
  {@const lower = ease(p, 0.06, 0.27)}
  {@const soften = ease(p, 0.22, 0.75)}
  {@render burner(160, 168, 0.8)}
  {@render pot(false)}
  <g transform="translate(160 {88 + 24 * lower}) scale(.87)"
    >{@render spaghetti(soften)}</g
  >
  <g transform="translate(160 112)">{@render ripples(p, 0.64 * lower)}</g>
  <!-- The optional addition is a separate inset, not part of the unadorned main pot. -->
  {@const peas = ease(p, 0.61, 0.85)}
  <g transform="translate(246 22)">
    <rect
      x="-4"
      y="0"
      width="72"
      height="68"
      rx="8"
      fill="#39403d"
      stroke="#84917a"
      stroke-dasharray="3 3"
      stroke-width="1.3"
    />
    <text
      x="32"
      y="13"
      text-anchor="middle"
      fill="#f2eadc"
      stroke="none"
      font-size="10"
      font-family="sans-serif">optional</text
    >
    <g transform="translate(31 47) scale(.34) translate(-160 -112)"
      ><SoupVessel fill="#b2c7af" /></g
    >
    {#each [-9, 1, 10, -4, 5] as dx, i (dx)}
      {@const fall = ease(p, 0.61 + i * 0.035, 0.8 + i * 0.035)}
      <circle
        cx={29 + dx}
        cy={23 + (i % 2) * 4 + fall * (24 - (i % 2) * 4)}
        r="2.7"
        fill="#8eb74d"
        stroke="#456841"
        stroke-width=".8"
      />
    {/each}
    {#if peas < 1}<path
        d="M49 25v10m-3 -3 3 3 3 -3"
        fill="none"
        stroke="#ede4d3"
        stroke-width="1.2"
        opacity={1 - peas}
      />{/if}
  </g>
{:else if step === 6}
  {@const dip = ease(p, 0.05, 0.38) - ease(p, 0.58, 0.89)}
  {@const fill = ease(p, 0.35, 0.6)}
  {@render burner(160, 168, 0.8)}
  {@render pot(true)}
  <defs>
    <!-- Hide the submerged part of the measure behind the near wall of the pot. -->
    <clipPath id="{id}-pot-rim"
      ><path
        d="M0 0 H320 V200 H225 V112 C223 134 99 134 95 112 V200 H0Z"
      /></clipPath
    >
  </defs>
  <g clip-path="url(#{id}-pot-rim)">
    <g
      transform="translate({211 - 54 * dip} {65 + 61 * dip}) rotate({-30 *
        dip}) scale(.84)">{@render measuringCup(fill)}</g
    >
  </g>
{:else if step === 9}
  {@const potTip = ease(p, 0.04, 0.22) - ease(p, 0.38, 0.55)}
  {@const drain = ease(p, 0.2, 0.38)}
  {@const across = ease(p, 0.53, 0.67)}
  {@const tip = ease(p, 0.64, 0.76) - ease(p, 0.84, 0.96)}
  {@const intoPan = ease(p, 0.72, 0.86)}
  {@const zoom = ease(p, 0.865, 0.995)}
  {@const sx = 134 + 51 * across}
  {@const sy = 99 - 30 * across}
  {@const panX = mix(232, 146, zoom)}
  {@const panY = mix(148, 120, zoom)}
  {@const size = mix(0.52, 1, zoom)}
  <g transform="translate({panX} {panY}) scale({size}) translate(-146 -120)">
    {@render burner(146, 177, 0.29)}<Skillet />{@render fat(1, 1)}
  </g>
  <g opacity={1 - zoom}>
    <g transform="translate(132 157) scale(.69)"
      >{@render bowl()}<ellipse
        rx={53 * drain}
        ry="9"
        fill="#adcbc0"
        stroke="none"
      /></g
    >
    <g
      transform="translate(76 49) rotate({35 *
        potTip}) scale(.67) translate(-160 -112)"
    >
      <SoupVessel fill={drain > 0.98 ? "#907365" : "#aecac2"} />
    </g>
    {@render stream("M112 73 Q128 76 132 99", 0.175, 0.42, p, "#add5ce", 5)}
    {#each [-13, -5, 4, 12] as x, i (x)}
      {@render stream(
        `M${134 + x} ${123 - Math.abs(x) * 0.1} Q${134 + x + 1} 136 ${134 + x + 1} 155`,
        0.23 + i * 0.015,
        0.52 - i * 0.007,
        p,
        "#a8cfc8",
        1.8,
      )}
    {/each}
    <g transform="translate({sx} {sy}) rotate({42 * tip}) scale(.63)"
      >{@render sieve()}</g
    >
  </g>
  {@const lip = ease(p, 0.08, 0.2)}
  {@const startX = mix(76 + 27 * lip, 134, drain)}
  {@const startY = mix(49 + 14 * lip, 99, drain)}
  {@const px = mix(startX + 51 * across + 18 * tip, 232, intoPan)}
  {@const py = mix(startY - 30 * across + 12 * tip, 148, intoPan)}
  <g
    transform="translate({mix(px, 146, zoom)} {mix(py, 120, zoom)}) rotate({17 *
      (1 - drain) *
      potTip +
      27 * (1 - intoPan) * tip}) scale({mix(
      mix(0.59, 0.52, intoPan),
      1,
      zoom,
    )})">{@render spaghetti()}</g
  >
  <g transform="translate({panX} {panY}) scale({size})"
    >{@render meat(1, intoPan)}</g
  >
{/if}
