<svelte:options namespace="svg" />

<script lang="ts">
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import Skillet from "./Skillet.svelte";
  import { burner } from "./RisottoPot.svelte";
  import {
    board,
    bowl,
    ease,
    mix,
    part,
    spoon,
  } from "./ZucchiniKitchen.svelte";
  import Food, { bread, plate, probe, steam } from "./BreadOmeletteFood.svelte";
  import Leftovers from "./BreadOmeletteLeftovers.svelte";

  let { step, progress: t }: { step: number; progress: number } = $props();
  const grains = [-6, 2, -3, 5, 0, -4, 4];
</script>

{#snippet heat()}
  <g transform="translate(146 170) scale(1.12 .92)">{@render burner(true)}</g>
{/snippet}

{#snippet mixing()}
  {@const saltTilt = ease(t, 0.02, 0.1)}
  {@const whiskDown = ease(t, 0.2, 0.31) - ease(t, 0.86, 0.98)}
  {@const lap = part(t, 0.31, 0.87) * Math.PI * 6}
  {@const wx = 160 - 23 * Math.cos(lap)}
  {@const wy = 90 + 33 * whiskDown + 3.8 * Math.sin(lap)}
  {@const beaten = ease(t, 0.41, 0.85)}
  <g transform="translate(160 124) scale(1.12)">{@render bowl()}</g>
  <ellipse
    cx="160"
    cy="124"
    rx="68"
    ry="13.5"
    fill="#f2ead0"
    stroke="#bcb899"
    stroke-width="1.2"
  />
  <ellipse
    cx="160"
    cy="124"
    rx="68"
    ry="13.5"
    fill="#f4c450"
    stroke="none"
    opacity={beaten}
  />
  {#each [-23, 23] as x, i (x)}
    {@const broken = ease(t, 0.31 + i * 0.094, 0.42 + i * 0.094)}
    <g transform="translate({160 + x} 123)" opacity={1 - beaten}>
      <path
        d="M-34 2 q-3 -8 16 -9 q12 -4 27 1 q13 -2 17 4 q1 7 -21 8 q-24 4 -39 -4Z"
        fill="#fff7de"
        stroke="#d7ceae"
        stroke-width="1.1"
      />
      <ellipse
        cx="0"
        cy="-1"
        rx={14 + 8 * broken}
        ry={8 - 3 * broken}
        fill="#ec9f29"
        stroke="#cc8829"
        stroke-width="1.2"
      />
      <path
        d="M-8 -3 q4 -4 9 -3"
        fill="none"
        stroke="#ffdc80"
        opacity={1 - broken}
      />
    </g>
  {/each}
  {#if t < 0.3}
    {@const leave = ease(t, 0.18, 0.29)}
    <g
      transform="translate({118 - 35 * leave} {78 - 22 * leave}) rotate({-17 +
        66 * saltTilt}) scale(-.64 .64)"
      opacity={1 - leave}
    >
      {@render spoon()}
      <path
        d="M-10 0 q7 -9 18 -5 l1 3 q-10 5 -19 2Z"
        fill="#fffbea"
        stroke="#bdbdb0"
        stroke-width="1"
        opacity={1 - ease(t, 0.06, 0.17)}
      />
    </g>
    {#each grains as x, i (x)}
      {@const fall = part(t, 0.06 + i * 0.014, 0.14 + i * 0.014)}
      {#if fall > 0 && fall < 1}<circle
          cx={119 + 10 * fall + x}
          cy={79 + 44 * fall * fall}
          r="1.45"
          fill="#fffcef"
          stroke="#aaa89a"
          stroke-width=".45"
        />{/if}
    {/each}
  {/if}
  {#if t > 0.31 && t < 0.89}
    <g
      transform="translate({wx} 124)"
      stroke="#fff0b2"
      stroke-width="1.7"
      fill="none"
      opacity={Math.sin(part(t, 0.3, 0.9) * Math.PI)}
    >
      <path d="M-18 -3 q-12 5 1 7 m11 2 q15 1 25 -4" />
    </g>
  {/if}
  <g transform="translate({wx} {wy}) rotate({18 + 12 * Math.sin(lap)})"
    ><BalloonWhisk /></g
  >
{/snippet}

{#snippet placing()}
  {@const a = ease(t, 0.13, 0.41)}
  {@const b = ease(t, 0.6, 0.9)}
  {@const ax = mix(77, 109, a)}
  {@const ay = mix(49, 118, a) - 25 * Math.sin(a * Math.PI)}
  {@const bx = mix(80, 183, b)}
  {@const by = mix(55, 118, b) - 26 * Math.sin(b * Math.PI)}
  {@const change = ease(t, 0.44, 0.57)}
  {@const leave = ease(t, 0.92, 1)}
  {@const reach = 1 - ease(t, 0, 0.1) + leave}
  {@const tx = mix(ax, bx, change) + 32 * reach}
  {@const ty =
    mix(ay, by, change) - 18 * reach - 11 * Math.sin(change * Math.PI)}
  {@const open =
    1 -
    ease(t, 0.06, 0.13) +
    ease(t, 0.41, 0.47) -
    ease(t, 0.55, 0.6) +
    ease(t, 0.9, 0.95)}
  <g transform="translate(-5 -3) scale(.56 .46)">{@render board()}</g>
  {@render heat()}<Skillet />
  <!-- The rear tip lies behind the bread; the front tip closes over its crust. -->
  <g transform="translate({tx} {ty})" opacity={1 - leave}>
    <path
      d="M57 -39 Q59 -44 63 -40 Q66 -37 61 -33 L{31 + 4 * open} {5 +
        2 * open} q-4 4 -8 0 q-2 -3 2 -6Z"
      fill="#a5b9b8"
      stroke="#53676a"
      stroke-width="1.5"
    />
  </g>
  <g transform="translate({bx} {by})">{@render bread()}</g>
  <g transform="translate({ax} {ay})">{@render bread()}</g>
  <g transform="translate({tx} {ty})" opacity={1 - leave}>
    <path
      d="M58 -41 Q64 -44 64 -38 Q64 -36 61 -34 L{32 - 3 * open} {-5 -
        8 * open} q-2 2 -7 2 q-5 -2 -1 -6Z"
      fill="#d3ddda"
      stroke="#53676a"
      stroke-width="1.5"
    />
    <path
      d="M43 -25 l13 -14 q4 -4 6 0 l-14 17Z"
      fill="#65908a"
      stroke="#486d69"
      stroke-width="1.15"
    />
    <circle cx="60" cy="-39" r="1.6" fill="#d9e2d9" stroke="none" />
  </g>
{/snippet}

{#snippet pouring()}
  {@const sweep = ease(t, 0.4, 0.74)}
  {@const lipX = 109 + 74 * sweep}
  {@const tip = ease(t, 0.02, 0.18) - ease(t, 0.82, 0.97)}
  {@const lipY = 62 + 14 * tip}
  {@const head = part(t, 0.16, 0.24)}
  {@const tail = part(t, 0.76, 0.84)}
  {@const remaining = 1 - ease(t, 0.16, 0.76)}
  {@render heat()}<Skillet />
  <g transform="translate(146 118)"
    ><Food wet={ease(t, 0.24, 0.42)} {sweep} set={0} /></g
  >
  {#if head > tail}
    <path
      d="M{lipX + 2 * tail} {mix(lipY, 118, tail)} Q{lipX + 3.5} {mix(
        lipY,
        118,
        (tail + head) / 2,
      )} {lipX} {mix(lipY, 118, head)}"
      fill="none"
      stroke="#ce9229"
      stroke-width="6.4"
    />
    <path
      d="M{lipX + 2 * tail} {mix(lipY, 118, tail)} Q{lipX + 3.5} {mix(
        lipY,
        118,
        (tail + head) / 2,
      )} {lipX} {mix(lipY, 118, head)}"
      fill="none"
      stroke="#f9cf5b"
      stroke-width="4.2"
    />
  {/if}
  {@const leave = ease(t, 0.84, 1)}
  <g
    transform="translate({lipX - 18 * leave} {lipY - 25 * leave}) rotate({37 *
      tip}) scale(.64) translate(-69 0)"
    opacity={1 - leave}
  >
    {@render bowl()}
    {#if remaining > 0}
      {@const radius = 62 * Math.sqrt(remaining)}
      <ellipse
        cx={(67 - radius) * tip}
        cy="0"
        rx={radius}
        ry={13 * remaining}
        fill="#f4c450"
        stroke="#d9a742"
        stroke-width="1.1"
      />
    {/if}
  </g>
{/snippet}

{#snippet cooking()}
  {@const set = ease(t, 0.04, 0.72)}
  {@const insert = ease(t, 0.62, 0.8)}
  {@render heat()}<Skillet />
  <g transform="translate(146 118)"><Food {set} /></g>
  <g transform="translate(128 106)" opacity={0.75 * set}>{@render steam(t)}</g>
  {#if t > 0.52}<g
      transform="translate({146 + 22 * (1 - insert)} {118 - 22 * (1 - insert)})"
      opacity={ease(t, 0.52, 0.66)}>{@render probe(71, t >= 0.87)}</g
    >{/if}
{/snippet}

{#snippet serving()}
  {@const frame = ease(t, 0.02, 0.27)}
  {@const lift = ease(t, 0.17, 0.35)}
  {@const pour = ease(t, 0.28, 0.49) - ease(t, 0.7, 0.91)}
  {@const slide = ease(t, 0.42, 0.76)}
  {@const scale = 1 - 0.3 * frame}
  {@const cx = mix(146, 205, frame)}
  {@const cy = mix(120, 131, frame) - 35 * lift}
  {@const angle = -23 * pour}
  <g
    transform="translate({cx} {mix(170, 167, frame)}) scale({scale *
      1.12} {scale * 0.92})">{@render burner(false)}</g
  >
  <g transform="translate({mix(-78, 84, frame)} 152) scale(.89)"
    >{@render plate()}</g
  >
  <g
    transform="translate({cx} {cy}) rotate({angle}) scale({scale}) translate(-146 -120)"
    ><Skillet /></g
  >
  <g
    transform="translate({mix(cx, 84, slide)} {mix(
      cy - 2,
      149,
      slide,
    )}) rotate({angle * (1 - slide)}) scale({mix(scale, 0.84, slide)})"
  >
    <Food />
    <g transform="translate(-10 -12)" opacity=".8">{@render steam(t)}</g>
  </g>
{/snippet}

<g
  stroke="#37372d"
  stroke-width="2"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  {#if step === 1}{@render mixing()}
  {:else if step === 2}{@render placing()}
  {:else if step === 3}{@render pouring()}
  {:else if step === 4}{@render cooking()}
  {:else if step === 5}{@render serving()}
  {:else}<Leftovers {step} progress={t} />{/if}
</g>
