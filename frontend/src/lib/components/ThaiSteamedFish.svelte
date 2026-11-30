<svelte:options namespace="svg" />

<script lang="ts">
  import ThaiSteamedFishPrep from "./ThaiSteamedFishPrep.svelte";
  import {
    lime,
    limeHalf,
    pakDefs,
    pakQuarter,
    aromatic,
  } from "./ThaiSteamedFishFood.svelte";
  import SalmonFillet from "./SalmonFillet.svelte";
  import ChefKnife from "./ChefKnife.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  import { bowl, ease, part, mix } from "./ZucchiniKitchen.svelte";
  import { plate } from "./PierogiFood.svelte";
  import { burner } from "./CarbonaraFood.svelte";
  import { steam, cover, thermometer } from "./ChickenCouscousTools.svelte";
  import { tongs } from "./KatsuCoating.svelte";
  import { minutes } from "./MejadraKitchen.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const flecks = Array.from({ length: 36 }, (_, i) => ({
    i,
    k: i % 4,
    x: 111 + ((i * 29) % 92),
    y: (i % 2 === 0 ? 102 : 132) - ((i * 29) % 92) * 0.091 + ((i * 11) % 9) - 3,
  }));
  // The cut quarter keeps its white stem attached; the two near-right pieces overlap the fish.
  const greens = [
    [82, 117, -32],
    [88, 92, -51],
    [111, 86, -70],
    [141, 82, -73],
    [174, 79, -78],
    [208, 85, 58],
    [234, 99, 42],
    [239, 123, 18],
    [213, 139, 70],
    [180, 145, 80],
    [130, 150, -72],
    [95, 143, -48],
  ];
  const leaves = [-17, -5, 5, 17];
</script>

{#snippet backFoil(f: number)}
  <path
    d="M{56 + 9 * f} {78 + 9 * f} L{257 - 7 * f} {64 + 17 * f} L{280 -
      14 * f} {150 - 16 * f} L{44 + 11 * f} {166 - 19 * f}Z"
    fill="#d5dedf"
    stroke="#72868c"
  />
  <path
    d="M{56 + 9 * f} {78 + 9 * f} L{257 - 7 * f} {64 + 17 * f} L245 96 L66 107Z"
    fill="#e5e9e5"
    stroke="#a0adb0"
  />
  <path
    d="M66 107 L{56 + 20 * f} {78 - 9 * f} L{257 - 15 * f} {64 -
      7 * f} L245 96Z"
    fill="#c7d2d7"
    stroke="#97a9ad"
  />
  <path
    d="M{65 + 19 * f} {83 - 7 * f} l17 9 23 -10 M{206 + 6 * f} {75 -
      9 * f} l23 9 12 -6"
    fill="none"
    stroke="#f7faf1"
  />
  <path
    d="M62 145 l19 -8 19 5 M216 144 l24 -13 14 2"
    fill="none"
    stroke="#a9b5b7"
  />
{/snippet}

{#snippet trout(cooked: boolean)}
  <!-- Trout and salmon share the tapered fillet outline. A silvery, speckled skin edge stays visible. -->
  <path
    d="M-34 -8 Q-31 -21 -16 -18 L31 -4 Q37 -3 34 3 Q19 10 -13 7 Q-35 5 -34 -8Z"
    fill="#8b9390"
    stroke="#657470"
    stroke-width="1.3"
  />
  <g style:filter={cooked ? "saturate(.55) brightness(1.13)" : "saturate(.68)"}
    ><SalmonFillet {cooked} /></g
  >
  <path
    d="M-25 4 l1 .3 m6 .7 1 .3 m8 .8 1 .1 m8 .6 1 .1 m7 -.3 1 .1"
    fill="none"
    stroke="#526866"
    stroke-width="1.3"
  />
{/snippet}

{#snippet pair(placing: number, cooked: boolean)}
  {#each [0, 1] as i (i)}
    {@const move = ease(placing, i * 0.44, 0.53 + i * 0.44)}
    {@const x = mix(106 + 102 * i, 159 - i * 2, move)}
    {@const y =
      mix(42 + i * 2, 105 + i * 29, move) - 16 * Math.sin(Math.PI * move)}
    <g
      transform="translate({x} {y}) rotate(-6) scale({mix(
        1.22,
        1.63,
        move,
      )} {mix(0.79, 0.92, move)})">{@render trout(cooked)}</g
    >
    {#if move > 0 && move < 1}<g
        transform="translate({x - 20} {y - 5}) scale(.57)">{@render tongs(0)}</g
      >{/if}
  {/each}
{/snippet}

{#snippet sprinkles(t: number)}
  {#each flecks as b (b.i)}
    {@const start = 0.06 + (0.68 * b.i) / flecks.length}
    {@const drop = part(t, start, start + 0.18)}
    {#if drop > 0}<g
        transform="translate({mix(100 + 114 * start, b.x, drop)} {mix(
          53,
          b.y,
          drop * drop,
        )}) rotate({b.i * 23}) scale(.76)">{@render aromatic(b.k)}</g
      >{/if}
  {/each}
{/snippet}

{#snippet pak(t: number)}
  {#each greens as [x, y, a], i (x)}
    {@const move = ease(t, i * 0.065, 0.21 + i * 0.065)}
    <g
      transform="translate({mix(74 + (i % 6) * 28, x, move)} {mix(
        42 + Math.floor(i / 6) * 10,
        y,
        move,
      ) -
        11 * Math.sin(Math.PI * move)}) rotate({mix(
        68,
        a,
        move,
      )}) scale(.85 .61) translate({-leaves[i % 4]} 0)"
      >{@render pakQuarter(id, i % 4)}</g
    >
  {/each}
{/snippet}

{#snippet folds(f: number)}
  {@const lift = ease(f, 0.06, 0.82)}
  {@const ends = ease(f, 0.65, 1)}
  {@const lx = mix(44, 79, lift) + 4 * ends}
  {@const ly = mix(166, 71, lift) - 2 * ends}
  {@const rx = mix(280, 242, lift) - 4 * ends}
  {@const ry = mix(150, 59, lift) - 2 * ends}
  {#if lift > 0}
    <path
      d="M58 148 L{mix(55, 57, lift)} {mix(
        145,
        86,
        lift,
      )} L{lx} {ly}Z M263 134 L{mix(261, 258, lift)} {mix(
        132,
        75,
        lift,
      )} L{rx} {ry}Z"
      fill="#c6d2d3"
      stroke="#8c9ca1"
    />
  {/if}
  <path
    d="M58 148 L263 134 L{rx} {ry} L{lx} {ly}Z"
    fill="#b7c5c9"
    stroke="#8c9ca1"
  />
  <path
    d="M58 148 L{lx} {ly} L{85 + 19 * lift} {147 -
      15 * lift}Z M263 134 L{rx} {ry} L{244 - 17 * lift} {135 - 10 * lift}Z"
    fill="#d6dfe0"
    stroke="#a3b2b7"
  />
  <path
    d="M{lx + 4} {ly + 2} L{rx - 3} {ry + 2} l-1 4 L{lx + 5} {ly + 6}Z"
    fill="#e9eeeb"
    stroke="#9aa8ad"
    stroke-width="1.1"
  />
  <path
    d="M{lx + 20} {ly + 3} L{lx + 36} {mix(156, 91, lift)} l8 -3 M{rx -
      60} {ry + 5} l8 4 6 -4"
    stroke="#f4f6ed"
    fill="none"
  />
{/snippet}

{#snippet squeezed(t: number)}
  {@const close = ease(t, 0.06, 0.2)}
  {@const split = ease(t, 0.2, 0.34)}
  {@const exit = ease(t, 0.88, 1)}
  {#each [-1, 1] as side, i (side)}
    {@const press =
      ease(t, 0.37 + 0.22 * i, 0.47 + 0.22 * i) -
      ease(t, 0.52 + 0.22 * i, 0.6 + 0.22 * i)}
    {@const x = 158 + side * 30 * split}
    {@const y = 46 - 75 * exit}
    <g transform="translate({x} {y}) scale(.79)">
      {#if t < 0.201}
        <clipPath id="{id}-lime-{i}"
          ><rect
            x={side === -1 ? -31 : 0}
            y="-30"
            width="31"
            height="58"
          /></clipPath
        >
        <g clip-path="url(#{id}-lime-{i})">{@render lime(1)}</g>
      {:else}<g
          transform="rotate({side * (68 - 98 * split)}) scale({0.73 -
            0.11 * press} {0.78 + 0.08 * press})">{@render limeHalf(true)}</g
        >{/if}
    </g>
    {#if press > 0.08}<path
        d="M{x + side * 4} {y + 12} Q{x + side * 7} {y + 29} {x} {y +
          17 +
          press * (50 + 20 * i)}"
        fill="none"
        stroke="#d7ce80"
        stroke-width="2.3"
      />{/if}
  {/each}
  {#if t < 0.33}<ChefKnife
      transform={`translate(161 ${40 - 25 * (1 - close) - 55 * ease(t, 0.2, 0.32)}) rotate(-93) scale(.64)`}
    />{/if}
{/snippet}

{#snippet soy(t: number)}
  {@const sweep = ease(t, 0.19, 0.74)}
  {@const tip = ease(t, 0.04, 0.19) - ease(t, 0.74, 0.87)}
  {@const leave = ease(t, 0.86, 1)}
  {@const x = 99 + 120 * sweep}
  {#if tip > 0.1}<path
      d="M{x} 58 Q{x - 2} 72 {x + 3} {61 + tip * 53}"
      fill="none"
      stroke="#77513a"
      stroke-width="3"
    />{/if}
  {#if leave < 1}<g
      transform="translate({x + 12} {47 - 91 * leave}) rotate({-46 *
        tip}) scale(.34)"
      >{@render bowl()}<ellipse
        rx="60"
        ry="12"
        fill="#624331"
        stroke="none"
      /></g
    >{/if}
{/snippet}

{#snippet juices(t: number, soySauce: boolean)}
  {#each [0, 1, 2, 3, 4, 5] as i (i)}
    <path
      d="M{97 + i * 22} {soySauce
        ? 104 + (i % 3) * 13
        : 113 + (i % 2) * 17} q6 -3 12 -1"
      fill="none"
      stroke={soySauce ? "#81563b" : "#f3d9a1"}
      stroke-width={soySauce ? 2.3 : 1.9}
      opacity={ease(t, i * 0.09 + 0.26, i * 0.09 + 0.47) * 0.76}
    />
  {/each}
{/snippet}

{#snippet sealedParcel()}{@render backFoil(1)}{@render folds(1)}{/snippet}

<g
  stroke="#414338"
  stroke-width="1.9"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step <= 3}<ThaiSteamedFishPrep {step} progress={p} />
  {:else if step === 10}
    {@const lower = ease(p, 0.02, 0.29)}
    {@const lid = ease(p, 0.32, 0.49)}
    {@render burner(160, 177, 0.57)}
    <g transform="translate(0 11)"><SoupVessel fill="#98c9ce" /></g>
    {#each [107, 120, 199, 210] as x, i (x)}<ellipse
        cx={x}
        cy={123 + 3 * Math.sin(p * 15 + i)}
        rx="2.2"
        ry="1.2"
        fill="#c9e6db"
        stroke="#78a6af"
        stroke-width=".8"
      />{/each}
    <!-- Perforated basket sits on the rim, clear of the water below. -->
    <path
      d="M95 104 Q159 128 225 104 L222 117 Q159 142 98 117Z"
      fill="#a3b2b5"
      stroke="#617779"
    />
    {#each [105, 118, 131, 144, 157, 170, 183, 196, 209] as x (x)}<circle
        cx={x}
        cy={113 + 9 * (1 - ((x - 160) / 64) ** 2)}
        r="1.5"
        fill="#667e82"
        stroke="none"
      />{/each}
    <ellipse
      cx="160"
      cy="104"
      rx="65"
      ry="16"
      fill="#c2cdce"
      stroke="#84999c"
    />
    <g
      transform="translate(160 {mix(
        51,
        105,
        lower,
      )}) scale(.49 .59) translate(-160 -135)">{@render sealedParcel()}</g
    >
    <g transform="translate(160 104) scale(.69 .72) translate(-146 -120)"
      >{@render cover(1 - lid, ease(p, 0.49, 0.95))}</g
    >
    {#if lid > 0.7}{@render steam(221, 96, p)}<g opacity={ease(p, 0.48, 0.66)}
        >{@render minutes(15, 267, 55)}</g
      >{/if}
  {:else}
    {@render pakDefs(id)}
    {@const f = step === 9 ? p : step === 11 ? 1 - ease(p, 0.03, 0.35) : 0}
    {#if step === 4}<g transform="translate(159 45) scale(1.85 .85)"
        >{@render plate()}</g
      >{/if}
    {#if step === 11}<g transform="translate(159 128) scale(1.86 1.65)"
        >{@render plate()}</g
      >{/if}
    {@render backFoil(f)}
    {#if f < 1}
      {@render pair(step === 4 ? p : 1, step === 11)}
      {#if step >= 5}{@render sprinkles(step === 5 ? p : 1)}{/if}
      {#if step >= 6}{@render juices(step === 6 ? p : 1, false)}{/if}
      {#if step >= 7}{@render pak(step === 7 ? p : 1)}{/if}
      {#if step >= 8}{@render juices(step === 8 ? p : 1, true)}{/if}
    {/if}
    {@render folds(f)}
    {#if step === 5 && p < 0.95}
      <g
        transform="translate({107 + 79 * p} {46 -
          55 * ease(p, 0.8, 0.95)}) rotate({-41 *
          (ease(p, 0, 0.1) - ease(p, 0.74, 0.85))}) scale(.31)"
        >{@render bowl()}<g opacity={1 - ease(p, 0.1, 0.79)}
          >{#each [0, 1, 2, 3] as i (i)}<g
              transform="translate({-21 + 14 * i} -2) scale(2)"
              >{@render aromatic(i)}</g
            >{/each}</g
        ></g
      >
    {:else if step === 6}{@render squeezed(p)}
    {:else if step === 8}{@render soy(p)}
    {:else if step === 11}
      {#if p > 0.09 && p < 0.5}<g
          opacity={ease(p, 0.09, 0.19) - ease(p, 0.37, 0.5)}
          >{@render steam(142, 78, p)}</g
        >{/if}
      <!-- Check each thick shoulder, withdrawing the probe before moving to the second fillet. -->
      {@const second = p >= 0.68}
      {@const check = second
        ? part(p, 0.68, 0.94)
        : Math.min(part(p, 0.33, 0.51), 1 - part(p, 0.58, 0.67))}
      <g
        transform="translate(122 {second
          ? 132
          : 104}) scale(.85) translate(-171 -134)"
        >{@render thermometer(0.68 + 0.32 * check, "63°C")}</g
      >
    {/if}
  {/if}
</g>
