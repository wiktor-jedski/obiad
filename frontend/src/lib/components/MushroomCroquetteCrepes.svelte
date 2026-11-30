<svelte:options namespace="svg" />

<script lang="ts">
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import Skillet from "./Skillet.svelte";
  import ThinPancake from "./ThinPancake.svelte";
  import { bowl, spoon, mix, ease, part } from "./ZucchiniKitchen.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { measuringCup, burner, fat } from "./CarbonaraFood.svelte";
  import { oilBottle } from "./ChickenCouscousTools.svelte";
  import { eggContents, shells } from "./CrackedEgg.svelte";
  import { spatula } from "./ZucchiniFrying.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const lumps = sites(18);
</script>

{#snippet cupPour(t: number, x: number, y: number, color: string)}
  {@const tip = ease(t, 0.06, 0.24) - ease(t, 0.72, 0.9)}{@const filled =
    1 - ease(t, 0.19, 0.73)}{@const out = ease(t, 0.78, 1)}
  {@const flow = ease(t, 0.17, 0.27) - ease(t, 0.68, 0.77)}
  {#if out < 1}<g
      transform="translate({x + 78 * out} {y - 46 * out}) rotate({-64 *
        tip}) scale(.73) translate(27 25)"
      >{@render measuringCup(filled, color)}</g
    >
    {#if flow > 0}<path
        d="M{x} {y} q-7 12 -5 {55 * flow}"
        fill="none"
        stroke={color}
        stroke-width="5.1"
      />{/if}{/if}
{/snippet}
{#snippet whisk(t: number, x: number, y: number)}
  {@const enter = ease(t, 0, 0.12)}{@const leave = ease(t, 0.86, 1)}
  {#if t > 0 && t < 1}<g
      transform="translate({x + 35 * Math.sin(t * 23)} {y +
        6 * Math.cos(t * 23) -
        36 * (1 - enter + leave)}) rotate({21 + 14 * Math.sin(t * 23)})"
      opacity={enter - leave}><BalloonWhisk /></g
    >{/if}
{/snippet}
{#if step === 10 || step === 11}
  <g transform="translate(160 128)">{@render bowl()}</g>
  {#if step === 10}
    {@const milk = ease(p, 0.025, 0.18)}{@const water = ease(
      p,
      0.19,
      0.37,
    )}{@const whip = ease(p, 0.64, 0.96)}
    <ellipse
      cx="160"
      cy="127"
      rx={Math.sqrt(milk) * (50 + 13 * water)}
      ry={Math.sqrt(milk) * (9 + 4 * water)}
      fill={`hsl(47 ${41 + 11 * whip}% ${92 - 16 * whip}%)`}
      stroke="#acac8c"
      stroke-width="1"
    />
    {#if p < 0.22}{@render cupPour(part(p, 0, 0.22), 142, 69, "#f8f2d9")}{/if}
    {#if p >= 0.16 && p < 0.4}{@render cupPour(
        part(p, 0.16, 0.4),
        176,
        70,
        "#a4ced5",
      )}{/if}
    {#each [0, 1] as i (i)}
      {@const t = part(p, 0.3 + i * 0.16, 0.54 + i * 0.16)}{@const fall = ease(
        t,
        0.27,
        0.68,
      )}
      {#if t > 0 && whip < 1}
        <g
          transform="translate({145 + i * 29} {mix(
            65,
            126,
            fall * fall,
          )}) scale(.69 {0.66 - 0.21 * fall})"
          opacity={1 - whip}>{@render eggContents()}</g
        >
      {/if}
      {#if t > 0 && t < 1}<g
          transform="translate({145 +
            i * 29} 58) scale(.64) translate(-179 -58)">{@render shells(t)}</g
        >{/if}
    {/each}
    {@render whisk(part(p, 0.63, 1), 160, 126)}
  {:else}
    {@const flour = ease(p, 0.13, 0.43)}{@const smooth = ease(p, 0.36, 0.78)}
    <ellipse
      cx="160"
      cy="127"
      rx="63"
      ry="13"
      fill={`hsl(47 53% ${76 + 6 * smooth}%)`}
      stroke="#c2b080"
      stroke-width="1.2"
    />
    {#if p < 0.52}{@const out = ease(p, 0.4, 0.52)}<g
        transform="translate({103 - 103 * out} {63 - 43 * out}) rotate({25 *
          flour}) scale(.62)"
        >{@render bowl()}<path
          d="M-61 1 Q-53 -9 -39 -9 Q-12 -23 1 -18 Q19 -23 45 -9 L60 1 Q17 17 -38 9Z"
          fill="#f4ead4"
          stroke="#d7c6a9"
          transform="scale({1 - flour} {1 - flour})"
        /></g
      >{/if}
    {#if p > 0.13 && p < 0.4}<path
        d="M136 75 l20 45 -15 3Z"
        fill="#e9dbc1"
        stroke="none"
      />{/if}
    {#each lumps as s (s.i)}{@const d = ease(
        p,
        0.14 + s.i * 0.009,
        0.25 + s.i * 0.009,
      )}
      {#if d > 0 && smooth < 1}<path
          d="M-5 2 Q-6 -2 -3 -2 Q0 -7 4 -2 L6 2Z"
          transform="translate({157 + 39 * s.x} {124 + s.y * 7}) scale({d *
            (1 - smooth)})"
          fill="#f4ead6"
          stroke="#c6b491"
          stroke-width="1"
        />{/if}
    {/each}
    {@render whisk(part(p, 0.31, 0.98), 157, 126)}
    {#if p > 0.66}{@const salt = part(p, 0.66, 1)}{@const shake = ease(
        salt,
        0.13,
        0.42,
      )}{@const out = ease(salt, 0.66, 0.97)}
      <g
        transform="translate({190 + 65 * out} {78 - 38 * out}) rotate({41 *
          shake}) scale(.63)"
        opacity={1 - out}
        >{@render spoon()}{#if shake < 1}<ellipse
            cy="-3"
            rx={9 * (1 - shake)}
            ry="3"
            fill="#fff8e4"
            stroke="none"
          />{/if}</g
      >
      {#each lumps as s (s.i)}{@const f = part(
          salt,
          0.18 + s.i * 0.008,
          0.48 + s.i * 0.008,
        )}{#if f > 0 && f < 1}<circle
            cx={188 + s.x * (4 + 7 * f)}
            cy={80 + f * f * 45}
            r="1.3"
            fill="#f9f4d8"
            stroke="#c6b493"
            stroke-width=".45"
          />{/if}{/each}
    {/if}
  {/if}
{:else if step === 12}
  {@const wet = ease(p, 0.3, 0.55)}{@const spread = ease(
    p,
    0.48,
    0.94,
  )}{@const tilt =
    (ease(p, 0.49, 0.65) - ease(p, 0.65, 0.82)) * 8 -
    (ease(p, 0.71, 0.83) - ease(p, 0.84, 0.97)) * 6}
  {@render burner(146, 170, 1)}
  <g transform="rotate({tilt} 146 120)"
    ><Skillet />{@render fat(ease(p, 0.02, 0.18), 0)}
    {#if wet > 0}<g
        transform="translate({mix(126, 146, spread)} {120 -
          3 * Math.sin(spread * Math.PI)}) scale({Math.sqrt(wet) *
          mix(0.36, 1, spread)} {Math.sqrt(wet) * mix(0.4, 1, spread)})"
        ><ThinPancake brown={0} /></g
      >{/if}</g
  >
  {#if p < 0.3}{@render oilBottle(p)}{/if}
  {#if p >= 0.2 && p < 0.65}{@render cupPour(
      part(p, 0.2, 0.65),
      131,
      66,
      "#eedfae",
    )}{/if}
{:else if step === 13}
  {@const lift = ease(p, 0.16, 0.43) - ease(p, 0.55, 0.72)}{@const flip = ease(
    p,
    0.37,
    0.7,
  )}{@const spat = ease(p, 0.04, 0.22) - ease(p, 0.71, 0.86)}
  {@render burner(146, 170, 1)}<Skillet />{@render fat(1, 0)}
  {#if spat > 0}<g
      transform="translate({225 - 52 * spat} {129 -
        38 * lift -
        22 * (1 - spat)}) rotate(-13) scale(.76)">{@render spatula()}</g
    >{/if}
  <g
    transform="translate(146 {120 - 38 * lift}) rotate({-9 *
      Math.sin(flip * Math.PI)}) scale(1 {Math.cos(flip * Math.PI)})"
    ><ThinPancake brown={flip < 0.5 ? 0.24 * ease(p, 0, 0.33) : 0.75} /></g
  >
{:else if step === 14}
  {@const reframe = ease(p, 0, 0.24)}{@const lift = ease(
    p,
    0.25,
    0.44,
  )}{@const transfer = ease(p, 0.37, 0.82)}{@const out = ease(p, 0.83, 0.97)}
  <g
    transform="translate({mix(146, 89, reframe)} {mix(
      120,
      115,
      reframe,
    )}) scale({mix(1, 0.7, reframe)}) translate(-146 -120)"
  >
    {@render burner(146, 170, 1)}<Skillet />{@render fat(1, 0)}
  </g>
  <g transform="translate({mix(367, 241, reframe)} 145) scale(.81)"
    >{@render plate()}
    {#each [0, 1, 2, 3, 4, 5, 6] as i (i)}<g
        transform="translate({(i % 2) * 1.6} {-2 - i * 1.8}) scale(.81 .54)"
        ><ThinPancake brown={0.67} /></g
      >{/each}
  </g>
  {@const x = mix(mix(146, 89, reframe), 241, transfer)}{@const y =
    mix(mix(120, 115, reframe), 133, transfer) -
    20 * lift * (1 - transfer) -
    23 * Math.sin(Math.PI * transfer)}
  {#if p > 0.22 && out < 1}<g
      transform="translate({x + 18 + 62 * out} {y + 4 - 27 * out}) scale(.64)"
      opacity={1 - out}>{@render spatula()}</g
    >{/if}
  <g
    transform="translate({x} {y}) scale({mix(
      mix(1, 0.7, reframe),
      0.66,
      transfer,
    )} {mix(mix(1, 0.7, reframe), 0.44, transfer)})"
    ><ThinPancake brown={0.75} /></g
  >
{/if}
