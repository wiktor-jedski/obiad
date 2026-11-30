<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from "./Skillet.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import MejadraOnion from "./MejadraOnion.svelte";
  import { burner, grain } from "./RisottoPot.svelte";
  import { bowl, ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { plate } from "./PierogiFood.svelte";
  import { cover, steam } from "./ChickenCouscousTools.svelte";
  import {
    pulses,
    rice,
    strips,
    lentil,
    strip,
    pourWater,
    seasoning,
    minutes,
  } from "./MejadraKitchen.svelte";
  let { step, progress }: { step: number; progress: number } = $props();
  const isRice = $derived(step >= 5 && step <= 9);
  const stage = $derived(isRice ? step - 4 : step);
  const depth = $derived(isRice ? 0.62 : 1);
  const stirring = $derived(
    stage === 1 || step === 11 ? part(progress, 0.04, 0.96) : 0,
  );
  const angle = $derived(stirring * 4 * Math.PI);
  const sway = $derived(Math.sin(angle));
  const toast = $derived(stage === 1 ? ease(progress, 0.24, 0.92) : 1);
  const pour = $derived(part(progress, 0, 0.57));
  const liquid = $derived(
    stage < 3
      ? 0
      : stage === 3
        ? ease(pour, 0.2, 0.73)
        : stage === 4
          ? 1 - ease(progress, 0.18, 0.96) * (isRice ? 0.77 : 1)
          : 0.23 * (1 - ease(progress, 0.14, 0.95)),
  );
  const cooked = $derived(
    stage < 4
      ? 0
      : stage === 4
        ? ease(progress, 0.18, 0.96) * (isRice ? 0.7 : 1)
        : 0.7 + 0.3 * ease(progress, 0.12, 0.97),
  );
  const lidLift = $derived(
    stage === 3 ? 1 - ease(progress, 0.55, 0.81) : stage > 3 ? 0 : 1,
  );
  const boil = $derived(
    stage === 3
      ? ease(progress, 0.77, 0.94)
      : stage === 4
        ? (1 - 0.7 * ease(progress, 0.02, 0.22)) * Math.min(1, liquid * 5)
        : 0.3 * (1 - ease(progress, 0, 0.22)),
  );
  const flame = $derived(
    stage === 4
      ? 1 - 0.64 * ease(progress, 0.02, 0.22)
      : stage === 5
        ? 0.36 * (1 - ease(progress, 0, 0.18))
        : 1,
  );
  const folded = $derived(step === 12 ? ease(progress, 0.05, 0.92) : 1);
</script>

{#snippet ring(power: number)}
  <g transform="translate(146 170) scale(1.07 .83)">{@render burner(false)}</g>
  {#if power > 0}<g transform="translate(146 169) scale(1.04 {0.94 * power})"
      >{@render burner(true)}</g
    >{/if}
{/snippet}

{#snippet spoonStir(cx: number, cy: number, wide: number, flat: number)}
  <WoodenSpoon
    x={cx + wide * sway}
    y={cy - flat * Math.cos(angle)}
    angle={24 + sway * 17}
  />
{/snippet}

{#snippet panGrains()}
  {@render ring(flame)}
  {#if isRice}<g
      transform="translate(146 120) scale(1.47 .94) translate(-160 -112)"
      ><SoupVessel fill="#66615a" /></g
    >{:else}<Skillet />{/if}
  <g transform="translate(146 120) scale(1 {depth})">
    <ellipse
      rx="86"
      ry="25"
      fill="#b79b56"
      stroke="#dac075"
      stroke-width="1.2"
    />
    <path
      d="M-82 1 q0 6 13 9 M46 -17 q12 3 19 6"
      fill="none"
      stroke="#f1d78d"
      stroke-width="2"
    />
    {#each isRice ? rice : pulses as g (g.i)}
      {@const turn = 0.68 * sway + 0.1 * Math.sin(angle * 2)}
      {@const x = g.x * Math.cos(turn) - g.y * Math.sin(turn)}
      {@const y = g.y * Math.cos(turn) + g.x * Math.sin(turn)}
      <g
        transform="translate({x * 82} {y * 22}) rotate({g.angle +
          turn * 35}) scale(1 {1 / depth})"
      >
        {#if isRice}{@render grain(toast, cooked)}{:else}{@render lentil(
            g.i,
            toast,
            cooked,
          )}{/if}
      </g>
    {/each}
  </g>
  {#if stage >= 2}{@render seasoning(
      stage === 2 ? progress : 1,
      isRice,
      depth,
    )}{/if}
  {#if liquid > 0}
    <g
      transform="translate(146 120) scale({0.6 + 0.4 * liquid} {depth *
        (0.6 + 0.4 * liquid)})"
      opacity={Math.min(1, liquid * 3)}
    >
      <ellipse
        rx="93"
        ry="28"
        fill={isRice ? "#d8d2a4" : "#9f9e74"}
        fill-opacity={0.4 + 0.22 * liquid}
        stroke="#bed0ba"
        stroke-width="1.2"
      />
      <path
        d="M-74 7 q11 6 21 6 M50 -15 q9 2 15 6 M-23 -17 q11 -3 25 -2"
        fill="none"
        stroke="#e1e6cd"
        stroke-width="1.8"
      />
    </g>
  {/if}
  {#if stage === 1}{@render spoonStir(146, 120, 51, 9 * depth)}{/if}
  {#if stage === 3}{@render pourWater(pour, 178, 118)}{/if}
  {#if boil > 0}
    {#each pulses.slice(0, 13) as g (g.i)}
      {@const t = (progress * 4 + 0.137 * g.i) % 1}
      <ellipse
        cx={146 + g.x * 150}
        cy={120 + g.y * 39 * depth}
        rx={1.5 + 3 * t * boil}
        ry={0.9 + 1.6 * t * boil}
        fill="none"
        opacity={boil * (1 - t * 0.7)}
        stroke="#f5ebc3"
        stroke-width="1.45"
      />
    {/each}
  {/if}
  {#if lidLift < 1}
    <g
      transform="translate(146 120) scale(1 {isRice
        ? 0.65
        : 1}) translate(-146 -120)"
      >{@render cover(lidLift, stage === 5 ? 0.65 : boil)}</g
    >
    {#if boil > 0.09}<g opacity={Math.min(0.85, boil + 0.2)}
        >{@render steam(217, 96, progress)}</g
      >{/if}
  {/if}
  {#if stage === 4}{@render minutes(
      isRice ? 5 : 20,
      44,
      43,
    )}{:else if stage === 5}{@render minutes(10, 44, 43)}{/if}
{/snippet}

{#snippet crispOnions()}
  {@const brown = ease(progress, 0.18, 0.95)}
  {@render ring(1)}<Skillet />
  <ellipse
    cx="146"
    cy="120"
    rx="88"
    ry="25.5"
    fill="#a28a48"
    stroke="#d7b667"
    stroke-width="1.3"
  />
  {#each strips as s (s.i)}
    {@const a = 0.68 * sway}
    <g
      transform="translate({146 +
        74 * (s.x * Math.cos(a) - s.y * Math.sin(a))} {120 +
        22 * (s.y * Math.cos(a) + s.x * Math.sin(a))}) rotate({s.angle / 2 +
        sway * 16}) scale(.9)">{@render strip(s.i, brown)}</g
    >
  {/each}
  {@render spoonStir(146, 122, 50, 12)}
{/snippet}

{#snippet servingDish()}
  {@const turn = step === 12 ? Math.sin(folded * 4 * Math.PI) : 0}
  <g transform="translate(159 124) scale(1.42 1.16)">{@render bowl()}</g>
  <path
    d="M68 123 Q72 110 91 108 Q103 97 120 98 Q135 88 159 92 Q181 88 200 99 Q222 99 230 109 Q247 109 249 122 Q222 141 157 139 Q97 138 68 123Z"
    fill="#cbb88a"
    stroke="#96825c"
    stroke-width="1.6"
  />
  {#each pulses as s (s.i)}
    {@const x = mix(125 + s.x * 52, 159 + s.x * 83, folded) + turn * s.y * 10}
    {@const y =
      116 +
      s.y * 17 -
      Math.sin(Math.PI * folded) * Math.max(0, -turn * s.x) * 9}
    <g transform="translate({x} {y}) rotate({s.angle})"
      >{@render lentil(s.i, 1, 1)}</g
    >
  {/each}
  {#each rice.slice(0, 37) as s (s.i)}
    {@const x = mix(200 + s.x * 45, 159 + s.x * 107, folded) - turn * s.y * 9}
    {@const y =
      116 + s.y * 23 - Math.sin(Math.PI * folded) * Math.max(0, turn * s.x) * 9}
    <g transform="translate({x} {y}) rotate({s.angle + 19 * turn})"
      >{@render grain(1, 1)}</g
    >
  {/each}
  {#if step === 12}
    {@const lift = ease(progress, 0.85, 1)}
    <g opacity={1 - lift}
      ><WoodenSpoon
        x={162 + 43 * turn + 40 * lift}
        y={119 - 8 * Math.cos(folded * 4 * Math.PI) - 42 * lift}
        angle={25 + 21 * turn}
      /></g
    >
  {:else}
    {@const tip = ease(progress, 0.04, 0.21) - ease(progress, 0.77, 0.94)}
    {@const leave = ease(progress, 0.78, 1)}
    {#if leave < 1}<g
        transform="translate({107 - 125 * leave} {59 - 15 * leave}) rotate({24 *
          tip}) scale(.69)">{@render plate()}</g
      >{/if}
    {#each strips as s (s.i)}
      {@const start = 0.16 + (0.5 * s.i) / (strips.length - 1)}
      {@const slide = ease(progress, start - 0.12, start)}
      {@const drop = part(progress, start, start + 0.18)}
      {@const a = (tip * 24 * Math.PI) / 180}
      {@const lx = mix(s.x * 34, 40, slide)}
      {@const ly = mix(s.y * 7, -1, slide)}
      {@const x = 107 + lx * Math.cos(a) - ly * Math.sin(a)}
      {@const y = 58 + lx * Math.sin(a) + ly * Math.cos(a)}
      <g
        transform="translate({mix(x, 159 + s.x * 75, drop)} {mix(
          y,
          113 + s.y * 15,
          drop * drop,
        )}) rotate({s.angle + tip * 24 * (1 - drop)}) scale({mix(
          0.65,
          0.81,
          drop,
        )})">{@render strip(s.i, 1)}</g
      >
    {/each}
  {/if}
{/snippet}

<g
  stroke="#393428"
  stroke-width="2.1"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step <= 9}{@render panGrains()}{:else if step === 10}<MejadraOnion
      {progress}
    />{:else if step === 11}{@render crispOnions()}{:else}{@render servingDish()}{/if}
</g>
