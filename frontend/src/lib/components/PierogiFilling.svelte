<svelte:options namespace="svg" />

<script lang="ts">
  import {
    board,
    bowl,
    sieve,
    spoon,
    onionDie,
    part,
    mix,
    ease,
  } from "./ZucchiniKitchen.svelte";
  import {
    potato,
    mash,
    curd,
    filling,
    steam,
    bubbles,
  } from "./PierogiFood.svelte";
  import { burner } from "./RisottoPot.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  import Skillet from "./Skillet.svelte";
  import OnionPrep from "./OnionPrep.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const holes = [
    [-33, -3],
    [0, -5],
    [29, 3],
  ];
  const strokes = [-21, -9, 3, 15];
  const blocks = [
    "M-48 -20 L-17 -32 L-20 -20 L-15 -12 L-24 -4 L-20 8 L-44 12Z",
    "M-17 -32 L7 -30 L4 -22 L12 -13 L5 -6 L12 3 L-20 8 L-24 -4 L-15 -12 L-20 -20Z",
    "M7 -30 L39 -19 L43 -3 L12 3 L5 -6 L12 -13 L4 -22Z",
  ];
  const bits = Array.from({ length: 32 }, (_, i) => ({
    x: Math.cos(i * 2.4) * Math.sqrt(i / 32),
    y: Math.sin(i * 2.4) * Math.sqrt(i / 32),
    angle: (i * 31) % 120,
  }));
  const curdGroups = blocks.map((_, i) => bits.slice(i * 10, i * 10 + 10));
  const seasoning = bits.slice(0, 12);
</script>

{#if step === 1}
  {@const ticks = part(p, 0.06, 0.91) * 4}
  {@const n = Math.min(3, Math.floor(ticks))}
  {@const sweep = ease(ticks - n, 0.05, 0.69)}
  {@const reset = ease(ticks - n, 0.73, 1)}
  {@render board()}
  <g transform="translate(144 115) scale(1.55)">
    {@render potato()}
    <mask id="{id}-skin"
      ><rect
        x="-38"
        y="-26"
        width="78"
        height="53"
        fill="white"
        stroke="none"
      />
      {#each strokes as y, i (y)}<rect
          x="-37"
          y={y - 6}
          width={75 * ease(ticks - i, 0.05, 0.69)}
          height={i === 3 ? 17 : 12.15}
          fill="black"
          stroke="none"
        />{/each}
    </mask>
    <g mask="url(#{id}-skin)">{@render potato(true)}</g>
    {#each strokes as y, i (y)}
      {@const strip = ease(ticks - i, 0.08, 0.69)}{@const drop = ease(
        ticks - i,
        0.69,
        0.97,
      )}
      {#if strip > 0}<g
          transform="translate({mix(-32 + 67 * strip, 45 + i * 6, drop)} {mix(
            y,
            20 + i * 3,
            drop,
          )}) rotate({-24 + drop * (30 + i * 15)})"
          ><path
            d="M0 0 q-8 9 -15 4 q-6 -5 -11 0 q-3 5 -9 5"
            fill="none"
            pathLength="1"
            stroke-dasharray="{strip} 2"
            stroke="#ac784b"
            stroke-width="3.4"
          /></g
        >{/if}
    {/each}
    <g
      transform="translate({mix(
        mix(-35, 36, sweep),
        n === 3 ? 59 : -35,
        reset,
      )} {mix(strokes[n], strokes[Math.min(3, n + 1)], reset) -
        9 * Math.sin(reset * Math.PI) -
        13 * (1 - ease(p, 0, 0.06)) -
        18 * ease(p, 0.92, 1)}) rotate(-14)"
    >
      <path
        d="M1 -8 Q11 -8 16 -2 L39 -3 Q47 -3 47 1 Q47 6 39 5 L15 4 Q10 9 2 9 L0 7 Q8 6 12 1 Q8 -4 1 -5Z"
        fill="#719b91"
      /><path d="M-1 -8 L3 -8 L3 9 L-1 9Z" fill="#c4d2cc" stroke-width="1.3" />
    </g>
  </g>
{:else if step === 2}
  {@const pour = ease(p, 0.34, 0.61)}{@const up = ease(
    p,
    0.26,
    0.45,
  )}{@const theta = pour * 0.82}
  {@const lipX = 153 + 18 * up}{@const lipY = 120 - 38 * up}
  <g transform="translate(101 170) scale(.77 .8)">{@render burner(p < 0.34)}</g>
  <g transform="translate(224 131) scale(.68)">{@render sieve()}</g>
  <g
    transform="translate({lipX} {lipY}) rotate({(theta * 180) /
      Math.PI}) scale(.83) translate(-221 -112)"
  >
    <SoupVessel fill="#9fc8c9" />{@render bubbles(p, 1 - pour)}
    <g transform="translate(160 94)">{@render steam(p, 1 - pour)}</g>
  </g>
  {#if p > 0.4 && p < 0.94}<path
      d="M{lipX + 1} {lipY + 2} Q198 {lipY + 6} 218 129"
      fill="none"
      stroke="#95c9d0"
      stroke-width={8 * (ease(p, 0.4, 0.53) - ease(p, 0.82, 0.94))}
    />{/if}
  {#each holes as [dx, dy], i (dx)}
    {@const slide = ease(p, 0.46 + i * 0.085, 0.54 + i * 0.085)}{@const fall =
      ease(p, 0.54 + i * 0.085, 0.7 + i * 0.085)}
    {@const x = (-61 + dx) * 0.83 * (1 - slide)}{@const y =
      dy * 0.83 * (1 - slide)}
    <g
      transform="translate({mix(
        lipX + x * Math.cos(theta) - y * Math.sin(theta),
        224 + dx * 0.65,
        fall,
      )} {mix(
        lipY + x * Math.sin(theta) + y * Math.cos(theta),
        126 + dy,
        fall,
      ) -
        Math.sin(fall * Math.PI) * 4}) rotate({theta * 38 +
        fall * (i - 1) * 21}) scale(.41)">{@render potato()}</g
    >
  {/each}
  {#each [202, 216, 229, 242] as x, i (x)}{@const run = part(
      p,
      0.5,
      0.99,
    )}{#if run > 0 && run < 1}<path
        d="M{x} {148 + ((run * 34 + i * 7) % 17)} v4"
        stroke="#84b7c1"
        opacity={1 - ease(p, 0.89, 0.99)}
      />{/if}{/each}
{:else if step === 3}
  {@const taps = part(p, 0.05, 0.73) * 3}{@const i = Math.min(
    2,
    Math.floor(taps),
  )}{@const cycle = taps - i}
  {@const press = ease(cycle, 0.08, 0.48) - ease(cycle, 0.56, 0.86)}{@const x =
    160 + mix(holes[i][0], holes[Math.min(2, i + 1)][0], ease(cycle, 0.8, 1))}
  <g transform="translate(160 127)">{@render bowl()}</g>
  {#each holes as [dx, dy], j (dx)}
    {@const crushed = ease(taps - j, 0.34, 0.53)}
    <g transform="translate({160 + dx} {123 + dy})"
      ><g transform="scale({0.55 + crushed * 0.14} {0.56 - crushed * 0.12})">
        {#if crushed < 1}<g
            transform="scale({1 + 0.1 * crushed} {1 - 0.38 * crushed})"
            opacity={1 - crushed}>{@render potato()}</g
          >{/if}
        {#if crushed > 0}<g opacity={crushed}>{@render mash()}</g>{/if}
      </g></g
    >
  {/each}
  <g
    transform="translate({x + 100 * ease(p, 0.74, 0.9)} {84 +
      35 * press -
      40 * ease(p, 0.74, 0.9)})"
    opacity={1 - ease(p, 0.8, 0.91)}
  >
    <path d="M-4 -46 Q0 -50 4 -46 L4 -16 L-4 -16Z" fill="#a9764a" />
    <path
      d="M0 -16 V-13 M0 -13 Q-15 -13 -17 0 M0 -13 Q15 -13 17 0"
      fill="none"
      stroke="#77888b"
      stroke-width="3"
    />
    <ellipse rx="18" ry="4.7" fill="#b7c4c2" /><path
      d="M-10 -2 l3 4 m4 -5 3 6 m4 -5 3 4"
      fill="none"
      stroke="#677778"
      stroke-width="1.5"
    />
  </g>
  <g transform="translate(156 101)"
    >{@render steam(p, 1 - ease(p, 0.64, 0.97))}</g
  >
{:else if step === 4}
  <g transform="translate(160 132)">{@render bowl()}</g>
  {#each blocks as d, i (d)}
    {@const release = 0.12 + i * 0.19}{@const split = ease(
      p,
      release - 0.09,
      release + 0.07,
    )}{@const broken = ease(p, release + 0.07, release + 0.2)}
    {#if broken < 1}<g
        transform="translate({156 + (i - 1) * split * 8} {74 +
          split * 8 +
          broken * 15}) rotate({(i - 1) * split * 6})"
        opacity={1 - broken}
      >
        <path {d} fill="#f2ead4" stroke="#b6ab8e" /><path
          d={[
            "M-40 -9 l5 1 m3 -9 l4 -2",
            "M-8 -17 l3 -2 m-9 13 l4 1",
            "M20 -17 l5 2 m5 4 l-4 3",
          ][i]}
          fill="none"
          stroke="#d5c9ab"
        />
      </g>{/if}
    {#each curdGroups[i] as b, k (b)}
      {@const fall = ease(
        p,
        release + 0.07 + k * 0.008,
        release + 0.29 + k * 0.008,
      )}
      {#if fall > 0}<g
          transform="translate({mix(
            158 + (i - 1) * 33 + b.x * 12,
            160 + b.x * 55,
            fall,
          )} {mix(
            74 + b.y * 6,
            129 + b.y * 10 - 5 * (1 - Math.abs(b.x)),
            fall,
          )}) rotate({b.angle * fall}) scale({0.65 + fall * 0.23})"
          opacity={ease(fall, 0, 0.17)}>{@render curd()}</g
        >{/if}
    {/each}
  {/each}
{:else if step === 5}
  {#if p < 0.34}<OnionPrep
      action="peel"
      progress={part(p, 0, 0.34)}
    />{:else}<OnionPrep action="dice" progress={part(p, 0.34, 1)} />{/if}
{:else if step === 6}
  {@const cook = ease(p, 0.48, 0.96)}
  <g transform="translate(146 170) scale(1 .8)">{@render burner(true)}</g
  ><Skillet />
  {@const oil = ease(p, 0.08, 0.27)}
  <ellipse
    cx="146"
    cy="122"
    rx={72 * oil}
    ry={19 * oil}
    fill="#d5ab59"
    fill-opacity=".72"
    stroke="#ccad6c"
    stroke-width="1.4"
  />
  {#if p < 0.32}<g
      transform="translate(126 {60 - 12 * ease(p, 0.24, 0.32)}) rotate({-56 *
        ease(p, 0, 0.12)})"
      opacity={1 - ease(p, 0.25, 0.32)}
      >{@render spoon()}<ellipse
        rx={12 * (1 - oil)}
        ry={4 * (1 - oil)}
        fill="#d4ae52"
        stroke="none"
      /></g
    >{/if}
  {#if p > 0.07 && p < 0.26}<path
      d="M121 67 q0 22 17 51"
      fill="none"
      stroke="#dbba61"
      stroke-width={3 * (1 - ease(p, 0.17, 0.26))}
    />{/if}
  {@const lift = ease(p, 0.16, 0.26)}
  {@const withdraw = ease(p, 0.49, 0.62)}
  {@const tip = ease(p, 0.23, 0.42)}
  {@const lipX = 108 - 160 * (1 - lift + withdraw)}
  {@const angle = 0.12 + tip * 0.45}
  <g
    transform="translate({lipX} 82) rotate({(angle * 180) /
      Math.PI}) scale(.36) translate(-277 -131)"
  >
    {@render board()}
  </g>
  {#each bits as b, i (b)}
    {@const release = 0.31 + i * 0.004}
    {@const slide = ease(p, release - 0.07, release)}
    {@const fall = ease(p, release, release + 0.16)}
    {@const dx = (-35 + b.x * 26) * (1 - slide)}
    {@const dy = (-4 + b.y * 8) * (1 - slide)}
    <g
      transform="translate({mix(
        lipX + dx * Math.cos(angle) - dy * Math.sin(angle),
        146 + b.x * 78,
        fall,
      )} {mix(
        82 + dx * Math.sin(angle) + dy * Math.cos(angle),
        119 + b.y * 24,
        fall,
      )}) rotate({b.angle})"
      opacity={1 - 0.43 * cook}
    >
      {@render onionDie()}
    </g>
  {/each}
  <g transform="translate(146 100)">{@render steam(p, cook * 0.7)}</g>
{:else}
  {@const stir = ease(p, 0.23, 0.9)}{@const angle =
    stir * 12.566}{@const blend = ease(stir, 0.05, 0.93)}
  <g transform="translate(160 127)">{@render bowl()}</g>
  <g transform="translate(136 120) scale(.95)" opacity={1 - blend}
    >{@render mash()}</g
  >
  {#each bits as b, i (b)}
    {@const x = mix(
      i % 2 ? 174 + b.x * 25 : 187 + b.x * 20,
      160 + b.x * 52,
      blend,
    )}{@const y = mix(119 + b.y * 9, 123 + b.y * 12, blend)}
    <g
      transform="translate({x +
        Math.sin(angle) * 3 * blend} {y}) rotate({b.angle})"
      opacity={1 - blend}
    >
      {#if i % 2}<g transform="scale(.7)">{@render curd()}</g>{:else}<g
          transform="scale(.65)">{@render onionDie()}</g
        >{/if}
    </g>
    <g
      transform="translate({160 + b.x * 50} {122 + b.y * 10}) scale(.69)"
      opacity={blend}>{@render filling()}</g
    >
  {/each}
  {#each [-1, 1] as side (side)}
    {@const add = part(p, side < 0 ? 0.02 : 0.12, side < 0 ? 0.23 : 0.33)}
    {#if add > 0}<g fill={side < 0 ? "#fff5db" : "#544a39"} stroke="none"
        >{#each seasoning as b, i (b)}{@const fall = ease(
            add,
            i * 0.017,
            0.55 + i * 0.028,
          )}<circle
            cx={mix(
              160 + side * 35 + b.x * 6,
              160 + side * 17 + b.x * 30,
              fall,
            )}
            cy={mix(72 + b.y * 2, 121 + b.y * 7, fall)}
            r="1.25"
            opacity={1 - blend}
          />{/each}</g
      >{/if}
    {#if add > 0 && add < 1}<g
        transform="translate({160 + side * 35} 66) rotate({-48 *
          ease(add, 0, 0.3)}) scale(.65)"
        opacity={1 - ease(add, 0.64, 1)}>{@render spoon()}</g
      >{/if}
  {/each}
  <g opacity={ease(p, 0.21, 0.31) - ease(p, 0.89, 1)}
    ><WoodenSpoon
      x={160 + 37 * Math.sin(angle)}
      y={116 - 6 * Math.cos(angle) - 17 * (1 - ease(p, 0.23, 0.3))}
      angle={22 + Math.sin(angle) * 13}
    /></g
  >
{/if}
