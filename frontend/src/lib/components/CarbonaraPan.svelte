<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from "./Skillet.svelte";
  import { bowl, spoon, ease, part, mix } from "./ZucchiniKitchen.svelte";
  import {
    burner,
    counterBase,
    panToCounter,
    measuringCup,
    fork,
    cookedDish,
    fat,
    dice,
    pancetta,
    stream,
  } from "./CarbonaraFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  // Final center and size of the skillet on the trivet (end of step 10).
  const offX = 71 + 0.77 * 146;
  const flecks = Array.from({ length: 24 }, (_, i) => ({
    x: ((i * 13) % 31) - 15,
    y: i % 4,
    n: i,
  }));
</script>

{#snippet plate()}
  <ellipse rx="76" ry="24" fill="#8b9b9b" />
  <ellipse cy="-4" rx="77" ry="23" fill="#e4e6d9" />
  <ellipse
    cy="-4"
    rx="61"
    ry="15.5"
    fill="#c8d3c7"
    stroke="#9caeaa"
    stroke-width="1.5"
  />
  <path
    d="M-61 -9 q12 -8 29 -9 M34 10 l12 -3"
    stroke="#f9f3dc"
    stroke-width="2.3"
    fill="none"
  />
{/snippet}

{#if step === 4}
  {@const tilt = ease(p, 0.08, 0.28) - ease(p, 0.61, 0.79)}
  {@const oil = ease(p, 0.3, 0.68)}
  {@render burner(146, 177, ease(p, 0.04, 0.3) * 0.95)}
  <Skillet />{@render fat(oil)}
  <g
    transform="translate(120 64) rotate({130 * tilt}) scale(.79)"
    opacity={1 - ease(p, 0.8, 0.96)}
  >
    <path d="M-6 0H6v16l9 8v33q-15 6 -30 0V24l9 -8Z" fill="#788b52" />
    <path d="M-11 27h22v24h-22Z" fill="#ded4a2" />
    <path d="M-6 43q2 -12 12 -11q0 11 -12 11" fill="#6c824c" stroke="none" />
    <path d="M-7 0H7v5H-7Z" fill="#c4b376" />
  </g>
  {@render stream("M120 64 Q121 89 136 120", 0.26, 0.68, p, "#e0c65e", 3.3)}
  <g
    fill="none"
    stroke="#f4dda1"
    stroke-width="1.3"
    opacity={ease(p, 0.67, 0.91)}
  >
    <path d="M111 118q6 -3 13 -2 M150 125q8 -1 13 -3" />
  </g>
{:else if step === 5}
  {@const tilt = ease(p, 0.03, 0.2) - ease(p, 0.42, 0.55)}
  {@const brown = ease(p, 0.46, 0.96)}
  {@render burner(146, 177, 0.95 - 0.66 * ease(p, 0.2, 0.43))}
  <Skillet />{@render fat(1, brown)}
  <g
    transform="translate(91 54) rotate({44 * tilt}) scale(.50)"
    opacity={1 - ease(p, 0.45, 0.56)}>{@render bowl()}</g
  >
  {#each dice as piece (piece)}
    {@const delay = piece.n * 0.012}
    {@const lip = ease(p, 0.055 + delay, 0.14 + delay)}
    {@const fall = ease(p, 0.14 + delay, 0.29 + delay)}
    {@const ox = mix(91 + piece.x * 0.38, 113, lip)}
    {@const oy = mix(53 + piece.y * 0.35, 75, lip)}
    <g
      transform="translate({mix(ox, 146 + piece.x, fall)} {mix(
        oy,
        120 + piece.y,
        fall * fall,
      )}) rotate({piece.a + 26 * Math.sin(fall * Math.PI)}) scale({0.52 +
        0.31 * fall})">{@render pancetta(brown)}</g
    >
  {/each}
  <g
    transform="translate(249 52)"
    opacity={ease(p, 0.46, 0.65)}
    stroke-width="1.7"
  >
    <circle r="15" fill="#e1d7bc" /><path
      d="M0 -10v10l6 3"
      fill="none"
      transform="rotate({brown * 260})"
    />
    <text
      y="28"
      fill="#f2eadc"
      stroke="none"
      font-size="11"
      text-anchor="middle"
      font-family="sans-serif">≈10 min</text
    >
  </g>
{:else if step === 10}
  {@const toss = part(p, 0.035, 0.56) * 2 * Math.PI}
  {@const lift = Math.sin(toss) ** 2}
  {@const rock = 8 * Math.sin(toss * 2)}
  {@const move = ease(p, 0.59, 0.96)}
  {@render counterBase(move, 0.29 * (1 - ease(p, 0.53, 0.69)))}
  <g transform={panToCounter(move)}>
    <g
      transform="translate({146 + 146 * move - 4 * lift} {120 -
        7 * lift -
        14 * Math.sin(Math.PI * move)}) rotate({rock})"
    >
      <g transform="translate(-146 -120)"><Skillet />{@render fat(1, 1)}</g>
      <g
        transform="translate({10 * Math.sin(toss * 2)} {-19 *
          lift}) rotate({-rock * 0.52})">{@render cookedDish(0)}</g
      >
    </g>
  </g>
{:else if step === 11}
  {@const eggTip = ease(p, 0.04, 0.14) - ease(p, 0.4, 0.52)}
  {@const egg = ease(p, 0.15, 0.43)}
  {@const waterTip = ease(p, 0.43, 0.54) - ease(p, 0.78, 0.91)}
  {@const water = ease(p, 0.55, 0.81)}
  {@const stir = ease(p, 0.09, 0.19) - ease(p, 0.86, 0.98)}
  {@const angle = part(p, 0.15, 0.89) * Math.PI * 6}
  {@const coat = ease(p, 0.2, 0.89)}
  {@render counterBase(1, 0)}
  <g transform="translate({offX} 120) scale(.77)">
    <g transform="translate(-146 -120)"><Skillet />{@render fat(1, 1)}</g>
    <g
      transform="translate({5 * Math.sin(angle) * stir} {-3 *
        Math.sin(angle) ** 2 *
        stir}) rotate({3.4 * Math.sin(angle) * stir})"
    >
      {#if egg > 0}<ellipse
          rx={63 * egg}
          ry={13 * egg}
          fill="#e8b755"
          stroke="#b08f54"
          stroke-width="1"
          opacity={1 - 0.86 * coat}
        />{/if}
      {@render cookedDish(coat)}
    </g>
  </g>
  {@render stream("M139 60 Q153 80 175 121", 0.13, 0.45, p, "#e8c66f", 6)}
  <g
    transform="translate(139 60) rotate({43 *
      eggTip}) scale(.57) translate(-71 0)"
    opacity={1 - ease(p, 0.43, 0.57)}
  >
    {@render bowl()}
    {#if egg < 1}<ellipse
        rx={57 * (1 - egg)}
        ry={11 * (1 - egg)}
        fill="#ebc36c"
        stroke="#b39352"
      />{/if}
  </g>
  {@render stream("M236 65 Q217 80 196 119", 0.525, 0.83, p, "#c7dace", 2.8)}
  <g
    transform="translate(236 65) rotate({-46 *
      waterTip}) scale(.70) translate(27 25)"
    opacity={1 - ease(p, 0.83, 0.97)}
    >{@render measuringCup(0.5 * (1 - water))}</g
  >
  <g
    transform="translate({offX + 2 + Math.sin(angle) * 23 * stir} {78 +
      42 * stir +
      2 * Math.cos(angle) * stir}) rotate({-6 +
      Math.sin(angle) * 13 * stir}) scale(.86)"
    opacity={ease(p, 0.04, 0.13) * (1 - ease(p, 0.91, 0.99))}
    >{@render fork()}</g
  >
{:else if step === 12}
  {@const tip = ease(p, 0.04, 0.15) - ease(p, 0.28, 0.4)}
  {@const peppered = ease(p, 0.21, 0.35)}
  {@const onSpoon = 1 - ease(p, 0.11, 0.25)}
  {@const flick = part(p, 0.31, 0.54) * Math.PI}
  {@const toss = Math.sin(flick) ** 2}
  {@const lift = ease(p, 0.55, 0.74)}
  {@const pour = ease(p, 0.7, 0.87)}
  {@const retreat = ease(p, 0.88, 1)}
  {@const px = mix(offX, 228, lift) + 49 * retreat}
  {@const py = mix(120, 76, lift) - 24 * retreat}
  {@const tilt = -28 * lift * (1 - retreat) + 8 * Math.sin(flick * 2)}
  <g opacity={1 - lift}>{@render counterBase(1, 0)}</g>
  <g transform="translate({mix(-84, 138, lift)} 153)">{@render plate()}</g>
  <g
    opacity={1 - retreat}
    transform="translate({px - 4 * toss} {py -
      4 * toss}) rotate({tilt}) scale(.77) translate(-146 -120)"
    ><Skillet />{@render fat(1 - pour, 1)}</g
  >
  {@const edge = ease(p, 0.61, 0.74)}
  <g
    transform="translate({mix(px - 39 * edge - 5 * toss, 138, pour)} {mix(
      py + 23 * edge - 19 * toss,
      147,
      pour,
    )}) rotate({tilt * (1 - pour)}) scale({mix(0.77, 1.03, pour)})"
    >{@render cookedDish(1, peppered, 0.24 + 0.76 * ease(p, 0.31, 0.52))}</g
  >
  <g
    transform="translate(181 69) rotate({-57 * tip}) scale(.8)"
    opacity={1 - ease(p, 0.3, 0.43)}
  >
    {@render spoon()}
    {#if onSpoon > 0}<ellipse
        rx={9 * onSpoon}
        ry={4.5 * onSpoon}
        fill="#5a5141"
        stroke="none"
      />{/if}
  </g>
  {#each flecks as f (f)}
    {@const fall = part(p, 0.11 + f.n * 0.006, 0.21 + f.n * 0.006)}
    {#if fall > 0 && fall < 1}<circle
        cx={177 + f.x * (0.2 + 0.65 * fall)}
        cy={73 + 44 * fall * fall + f.y}
        r="1.05"
        fill="#b6a48b"
        stroke="#483c33"
        stroke-width=".65"
      />{/if}
  {/each}
{/if}
