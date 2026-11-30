<svelte:options namespace="svg" />

<script module lang="ts">
  import { doughColor } from "./PierogiFood.svelte";
  /** Unyeasted dough at the local origin, with optional pressing and folding. */
  export { dough };
  /** Horizontal rolling pin centered on the local origin. */
  export { roller };
</script>

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import {
    board,
    bowl,
    spoon,
    part,
    mix,
    ease,
  } from "./ZucchiniKitchen.svelte";
  import { cloth, flour, sheet, steam } from "./PierogiFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const salt = Array.from({ length: 35 }, (_, i) => ({
    x: ((i * 37) % 57) - 28,
    y: ((i * 17) % 13) - 6,
  }));
  const cuts = [-16, 16];
</script>

{#snippet flourMound()}
  <path
    d="M-59 2 Q-54 -5 -44 -5 Q-40 -11 -26 -12 Q-20 -17 -11 -15 Q-4 -24 7 -22 Q16 -21 19 -16 Q34 -13 43 -5 Q54 -5 60 2 Q59 9 22 11 Q-17 16 -46 8Z"
    fill="#faf1d9"
    stroke="#b7a688"
    stroke-width="1.7"
  />
  <path
    d="M-35 -4 l9 -5 m22 -4 7 -4 6 3 M24 1 q6 -1 9 2"
    fill="none"
    stroke="#ddd0b5"
    stroke-width="1.6"
  />
{/snippet}

{#snippet dough(rough: number, press = 0, fold = 0)}
  <g transform="scale({1 + 0.13 * press} {1 - 0.23 * press})">
    <path
      d="M-48 5 C-53 {-10 - 5 * fold} {-39 + 8 * fold} {-27 -
        12 * fold} -22 {-29 - 3 * fold} Q-10 {-33 +
        4 *
          rough} 0 -31 Q19 -33 32 -22 C43 -16 51 -3 47 7 C43 16 19 19 -4 18 C-23 18 -44 16 -48 5Z"
      fill={doughColor}
    />
    <path
      d="M-29 -14 Q-18 -26 -4 -24 M22 11 q12 -2 17 -8"
      fill="none"
      stroke="#fff0c9"
      stroke-width="2.3"
    />
    <g fill="none" stroke="#bda076" stroke-width="1.8" opacity={rough}>
      <path d="M-35 -8 q8 1 11 -7 l9 2 M-9 5 l10 -8 12 1 M17 -17 l3 5 7 -1" />
    </g>
    {#if fold > 0}<path
        d="M-46 2 Q{-38 + 13 * fold} {-25 - 16 * fold} {-21 + 33 * fold} {-25 +
          18 * fold} Q{-13 + 29 * fold} {-21 + 20 * fold} {-22 +
          21 * fold} {-13 + 18 * fold} Q-29 1 -46 2Z"
        fill="#f7e5c4"
        stroke="#ba9b71"
        opacity={fold}
      />{/if}
  </g>
{/snippet}

{#snippet roller()}
  <path
    d="M-70 -4 H-93 Q-99 -4 -99 1 Q-99 6 -93 6 H-70 M70 -4 H93 Q100 -4 100 1 Q100 6 93 6 H70"
    fill="#ab754c"
  />
  <rect x="-73" y="-12" width="146" height="25" rx="8" fill="#cc9862" />
  <path
    d="M-61 -6 q31 -2 53 -1 m19 0 h47"
    fill="none"
    stroke="#e9bc85"
    stroke-width="3"
  />
  <path
    d="M-67 -6 q-3 8 0 15 M67 -6 q3 8 0 15"
    fill="none"
    stroke="#af7f51"
    stroke-width="1.6"
  />
{/snippet}

{#if step === 8 || step === 9}
  {@const saltStep = step === 8}{@const wet = saltStep
    ? 0
    : ease(p, 0.16, 0.88)}
  {@const turn = part(p, saltStep ? 0.4 : 0.12, 0.95) * Math.PI * 4}
  <g transform="translate(160 129)">{@render bowl()}</g>
  <g transform="translate(160 127)">{@render flourMound()}</g>
  {#if saltStep}
    {@const tip = ease(p, 0.04, 0.16) - ease(p, 0.31, 0.43)}
    <g
      transform="translate({126 + 8 * tip} {75 -
        25 * ease(p, 0.32, 0.5)}) rotate({-68 * tip}) scale(.9)"
      opacity={1 - ease(p, 0.35, 0.47)}
    >
      {@render spoon()}
      <path
        d="M-12 0 L6 -6 L11 -5 Q9 0 -4 2Z"
        fill="#fff"
        stroke="#bcbdb3"
        stroke-width="1"
        opacity={1 - ease(p, 0.11, 0.29)}
      />
    </g>
    {#each salt as grain, i (grain)}{@const drop = ease(
        p,
        0.12 + i * 0.0028,
        0.27 + i * 0.003,
      )}
      {#if drop > 0}<circle
          cx={mix(130 + grain.x * 0.14, 154 + grain.x, drop)}
          cy={mix(78 + grain.y * 0.15, 117 + grain.y, drop)}
          r="1.4"
          fill="#fffdf5"
          stroke="#c6c2b9"
          stroke-width=".5"
          opacity={1 - ease(p, 0.48, 0.89)}
        />{/if}
    {/each}
  {:else}
    {@const tip = ease(p, 0.02, 0.15) - ease(p, 0.77, 0.94)}
    <!-- Pivot at the spout so the stream and the lip meet all through the pour. -->
    <g
      transform="translate(117 66) rotate({35 * tip})"
      opacity={1 - ease(p, 0.83, 0.98)}
    >
      <path
        d="M-9 -15 Q3 -37 12 -14"
        transform="translate(-45 0)"
        stroke="#706d60"
        fill="none"
        stroke-width="4"
      />
      <path
        d="M-65 -12 Q-68 -26 -78 -21 Q-87 -11 -73 6 L-68 1 Q-77 -10 -73 -14 Q-71 -16 -68 -8Z"
        fill="#95745c"
      />
      <path
        d="M-66 -13 Q-50 -21 -33 -14 L-19 -5 L-2 -10 L0 0 L-17 9 Q-19 22 -41 22 Q-64 22 -68 9Z"
        fill="#8eb4ac"
      />
      <path d="M-63 -15 Q-52 -22 -35 -16 L-33 -13 H-63Z" fill="#bcd1c2" /><path
        d="M-50 -21 v-3 h5 v4"
        fill="#786a58"
      />
    </g>
    {#if p > 0.12 && p < 0.82}<path
        d="M117 66 Q133 71 143 119"
        fill="none"
        stroke="#9ac8d0"
        stroke-width={5 * (ease(p, 0.12, 0.19) - ease(p, 0.74, 0.82))}
      />{/if}
    <g transform="translate(141 107)">{@render steam(p, tip * 0.55)}</g>
    <g transform="translate(154 125) scale({0.94 * wet} {0.54 * wet})"
      >{@render dough(1)}</g
    >
    {#each salt as grain, i (grain)}{@const clump = ease(
        p,
        0.22 + i * 0.01,
        0.42 + i * 0.01,
      )}
      {#if clump > 0}<path
          d="M{152 + grain.x * 1.6} {122 + grain.y * 1.6} l-3 -3 2 -2 3 1 2 3Z"
          fill="#e2c89b"
          stroke="#c9af83"
          stroke-width=".8"
          opacity={clump}
        />{/if}
    {/each}
  {/if}
  {#if p > (saltStep ? 0.38 : 0.08)}
    <path
      d="M128 123 Q143 135 173 129"
      fill="none"
      stroke={saltStep ? "#d8cbb1" : "#c6aa81"}
      stroke-width="2.2"
      opacity={Math.abs(Math.sin(turn))}
    />
    <g
      opacity={ease(p, saltStep ? 0.38 : 0.08, saltStep ? 0.47 : 0.17) -
        ease(p, 0.94, 1)}
      ><WoodenSpoon
        x={158 + 28 * Math.sin(turn)}
        y={122 - 5 * Math.cos(turn)}
        angle={22 + 10 * Math.sin(turn)}
      /></g
    >
  {/if}
{:else if step === 10}
  {@render board()}
  {@const times = part(p, 0.02, 0.93) * 3}{@const cycle =
    times - Math.min(2, Math.floor(times))}
  {@const fold =
    ease(cycle, 0.02, 0.41) - ease(cycle, 0.49, 0.79)}{@const press =
    ease(cycle, 0.42, 0.7) - ease(cycle, 0.73, 1)}
  <g
    transform="translate({160 - 4 * fold + 4 * press} 127) rotate({-4 * fold +
      1.5 * press})"
  >
    {@render dough(1 - ease(p, 0.18, 0.94), press, fold)}
    <path
      d="M-35 -19 q8 -9 20 -10 m4 0 4 0"
      stroke="#fff0cd"
      fill="none"
      opacity={ease(p, 0.57, 0.97)}
    />
  </g>
{:else if step === 11}
  {@render board()}
  {@const time = part(p, 0, 0.49) * 2}{@const i = Math.min(
    1,
    Math.floor(time),
  )}{@const cycle = time - i}
  {@const down =
    ease(cycle, 0.07, 0.45) - ease(cycle, 0.54, 0.79)}{@const count =
    i + Number(cycle >= 0.45)}
  <g transform="translate(232 94) scale(.62)">{@render bowl()}</g>
  {#each [-51, -16, 16] as left, j (left)}
    {@const right = [-16, 16, 52][j]}
    <clipPath id="{id}-piece-{j}"
      ><rect x={left} y="-39" width={right - left} height="63" /></clipPath
    >
    {@const away = j === 0 ? 0 : ease(p, 0.5 + j * 0.044, 0.74 + j * 0.044)}
    <g
      transform="translate({160 +
        (j === 0
          ? -8 * ease(time, 0.45, 0.9)
          : j === 1
            ? 4 * ease(time, 0.45, 0.9)
            : 8 * ease(time, 1.45, 1.9)) +
        away * (j === 1 ? 62 : 56)} {127 -
        away * 31 -
        17 * Math.sin(away * Math.PI)})"
    >
      <g clip-path="url(#{id}-piece-{j})">{@render dough(0)}</g>
      {#if count > j && j < 2}<path
          d="M{right} {-28 + (j === 1 ? 0 : 1)} V16"
          stroke="#aa8c68"
          stroke-width="1.7"
        />{/if}
      {#if j > 0 && count >= j}<path
          d="M{left} -28 V16"
          stroke="#aa8c68"
          stroke-width="1.5"
        />{/if}
    </g>
  {/each}
  {#if p < 0.56}<g
      transform="translate({160 +
        mix(cuts[i], cuts[Math.min(1, i + 1)], ease(cycle, 0.8, 1))} {88 +
        54 * down}) rotate(-63) scale(.83)"
      ><ChefKnife transform="translate(48 22)" /></g
    >{/if}
  <g
    transform="translate({306 - 74 * ease(p, 0.76, 0.98)} {58 +
      40 * ease(p, 0.76, 0.98)}) scale(.71)"
    opacity={ease(p, 0.76, 0.84)}>{@render cloth()}</g
  >
{:else}
  {@render board()}{@render flour()}
  {@const run = part(p, 0.13, 0.86)}{@const distance = ease(
    run,
    0,
    1,
  )}{@const wave = Math.cos(run * 4 * Math.PI)}
  <g
    transform="translate({mix(122, 160, distance)} {mix(
      128,
      120,
      distance,
    )}) scale({mix(0.21, 1, distance)} {mix(
      0.45,
      1,
      distance,
    )}) translate(-160 -120)">{@render sheet()}</g
  >
  <g transform="translate(256 57) scale(.48)"
    >{@render bowl()}{@render cloth()}</g
  >
  <g
    transform="translate({mix(122, 160, distance) +
      54 * ease(p, 0.88, 1)} {121 -
      wave * (9 + 14 * distance) -
      17 * (1 - ease(p, 0, 0.13)) -
      37 * ease(p, 0.87, 1)}) rotate(-5) scale({0.85 + 0.1 * distance})"
    opacity={1 - ease(p, 0.92, 1)}
  >
    {@render roller()}
  </g>
{/if}
