<svelte:options namespace="svg" />

<script lang="ts">
  import { board, ease, part, mix } from "./ZucchiniKitchen.svelte";
  import { plate } from "./PierogiFood.svelte";
  import { mushroomSection } from "./SoupPrep.svelte";
  import { burner, fat } from "./CarbonaraFood.svelte";
  import { steam } from "./ChickenCouscousTools.svelte";
  import { brushHead } from "./StuffedPeppers.svelte";
  import { tongs, shaker } from "./KatsuCoating.svelte";
  import { timer } from "./PadThai.svelte";
  import { fridge } from "./BreadOmeletteLeftovers.svelte";
  import Skillet from "./Skillet.svelte";
  import {
    fillet,
    hamBed,
    hamSlice,
    hamRoll,
    duxelles,
    filmSheet,
    filmWrap,
    spreader,
  } from "./BeefWellingtonFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const chunks = Array.from({ length: 13 }, (_, i) => ({
    x: ((i * 23) % 74) - 37,
    y: ((i * 17) % 30) - 15,
    angle: ((i * 47) % 180) - 90,
  }));
  const grains = Array.from({ length: 14 }, (_, i) => ({
    x: ((i * 17) % 24) - 12,
    offset: i / 15,
  }));
</script>

{#snippet season(t: number, left: number, right: number, target: number)}
  <g opacity={1 - ease(t, 0.79, 1)}>
    {@render shaker(left, false, t)}{@render shaker(right, true, t)}
    {#if t > 0.05 && t < 0.85}{#each [left, right] as x, i (x)}{#each grains as g (g)}
          {@const fall = (t * 2.6 + g.offset) % 1}<circle
            cx={x + g.x * fall}
            cy={mix(63, target, fall)}
            r="1.15"
            fill={i ? "#42372b" : "#fffae9"}
            stroke="none"
          />
        {/each}{/each}{/if}
  </g>
{/snippet}
{#snippet processor()}
  {@const salt = part(p, 0, 0.24)}{@const closed = ease(
    p,
    0.15,
    0.37,
  )}{@const grind = ease(p, 0.36, 0.91)}{@const pulse = Math.sin(
    Math.PI * part(p, 0.36, 0.91) * 8,
  )}
  <g transform="translate({159 + 0.8 * pulse} 113)">
    <path d="M-59 16 L53 16 63 48 Q18 61 -63 48Z" fill="#82999a" /><rect
      x="-47"
      y="32"
      width="21"
      height="8"
      rx="4"
      fill="#50686a"
    /><circle
      cx="35"
      cy="38"
      r="8"
      fill={Math.abs(pulse) > 0.35 ? "#d7a24f" : "#c6cbbb"}
    />
    <path
      d="M50 -31 Q77 -35 74 -8 Q72 4 54 3 L54 -3 Q66 -4 66 -16 Q66 -23 53 -23Z"
      fill="#a3b8b8"
    />
    <path
      d="M-58 -40 L-50 17 Q0 32 51 18 L57 -40Z"
      fill="#d5e4dd"
      fill-opacity=".86"
      stroke="#879d9c"
    />
    <g transform="translate(0 6) scale(.8 .55)"
      ><g opacity={grind}>{@render duxelles(0)}</g></g
    >
    {#if grind < 1}{#each chunks as c (c)}<g
          transform="translate({c.x + 4 * pulse} {2 +
            c.y -
            3 * Math.abs(pulse)}) rotate({c.angle + 14 * pulse}) scale({0.37 *
            (1 - grind)})">{@render mushroomSection()}</g
        >{/each}{/if}
    <path
      d="M-2 -2 Q14 {6 *
        pulse} 34 -4 Q22 10 5 7 L0 7 Q-22 14 -35 4 Q-14 3 -2 -2Z"
      fill="#a1b1b2"
      stroke="#596f70"
      stroke-width="1.3"
    />
    <path d="M-5 -17 Q-1 -21 5 -17 L6 5 Q0 8 -6 5Z" fill="#d2d7cc" />
    <path d="M-53 -32 l4 32 m91 -29 -3 24" stroke="#f2f7e9" stroke-width="3" />
    <g
      transform="translate({-96 * (1 - closed)} {-32 *
        (1 - closed)}) rotate({-14 * (1 - closed)})"
      ><rect
        x="-60"
        y="-46"
        width="120"
        height="11"
        rx="5"
        fill="#6f8887"
      /><path d="M-22 -46 l4 -19 h28 l3 19Z" fill="#bacac3" /><rect
        x="-19"
        y="-69"
        width="31"
        height="7"
        rx="2"
        fill="#788f8c"
      /></g
    >
  </g>
  {#if salt < 1}{@render season(salt, 138, 178, 109)}{/if}
{/snippet}
{#snippet panMushrooms()}
  {@const dry = ease(p, 0.07, 0.94)}{@const lob = Math.pow(
    Math.max(0, Math.sin(p * Math.PI * 8)),
    2,
  )}
  {@render burner(146, 177, 1)}
  <g transform="rotate({-6 * lob} 212 129) translate(0 {-2 * lob})"
    ><Skillet />
    {#if dry < 1}<ellipse
        cx="145"
        cy="120"
        rx={78 * (1 - 0.38 * dry)}
        ry={24 * (1 - 0.4 * dry)}
        fill="#ac9980"
        stroke="#c2b49a"
        opacity={1 - dry}
      />{/if}
    <g
      transform="translate({146 - 3 * lob} {119 - 13 * lob}) scale({1.11 -
        0.12 * dry} {0.57 - 0.09 * dry}) rotate({-5 * lob})"
      >{@render duxelles(dry)}</g
    >
    {#if dry < 1}<g opacity={0.88 * (1 - dry)}>{@render steam(141, 90, p)}</g
      >{/if}
  </g>
  {@render timer("≈10 min", dry)}
{/snippet}
{#snippet coolPaste()}
  {@const spread = ease(p, 0.12, 0.66)}<g
    transform="translate(158 125) scale(1.43 1.35)">{@render plate()}</g
  >
  <g
    transform="translate(158 123) scale({0.63 + 0.69 * spread} {0.53 -
      0.07 * spread})">{@render duxelles()}</g
  >
  {#if p < 0.85}<g
      transform="translate({139 +
        spread * 54 * Math.sin(spread * Math.PI * 3)} {115 +
        spread * 4 * Math.cos(spread * Math.PI * 4) -
        32 * ease(p, 0.66, 0.85)})"
      opacity={1 - ease(p, 0.69, 0.85)}>{@render spreader()}</g
    >{/if}
  <g opacity={1 - ease(p, 0.22, 0.93)}>{@render steam(156, 99, p)}</g>
{/snippet}
{#snippet searBeef()}
  {@const salt = part(p, 0, 0.22)}{@const into = ease(
    p,
    0.18,
    0.39,
  )}{@const roll = part(p, 0.4, 0.91)}{@const flip =
    Math.sin(Math.PI * 2 * roll) ** 2}{@const browned = ease(p, 0.4, 0.94)}
  {@render burner(146, 177, 1)}<Skillet />{@render fat(0.91)}
  <g
    transform="translate({142 + 4 * into} {84 +
      34 * into -
      8 * flip}) rotate({4 - 4 * into + 4 * flip}) scale(1 {1 - 0.23 * flip})"
    >{@render fillet(browned, 0, id)}</g
  >
  {#if salt < 1}<g transform="translate(0 -20)"
      >{@render season(salt, 117, 166, 96)}</g
    >{/if}
  {#if p > 0.17 && p < 0.95}<g
      transform="translate({165 + 5 * flip} {82 +
        32 * into -
        8 * flip}) rotate({-8 + 12 * flip}) scale(.83)"
      opacity={ease(p, 0.17, 0.27) - ease(p, 0.89, 0.95)}
      >{@render tongs(1 - into + 0.23 * flip)}</g
    >{/if}
  {#if p > 0.28}<g opacity={ease(p, 0.28, 0.4)}
      >{@render timer("30 s / side", browned)}</g
    >{/if}
{/snippet}
{#snippet mustard()}
  {@const land = ease(p, 0, 0.21)}{@const paint = ease(
    p,
    0.4,
    0.9,
  )}{@render board()}
  <g transform="translate({146 + 14 * land} {89 + 28 * land})"
    >{@render fillet(1, paint, id)}</g
  >
  {#if land < 1}<g
      transform="translate({165 + 14 * land} {88 + 28 * land}) scale(.83)"
      >{@render tongs(0.14)}</g
    >{/if}
  {#if p < 0.45}<g opacity={1 - ease(p, 0.15, 0.45)}
      >{@render steam(153, 89, p)}</g
    >{/if}
  <g transform="translate(57 91)"
    ><path d="M-17 0 Q0 -5 17 0 L15 24 Q0 29 -15 24Z" fill="#d9c075" /><ellipse
      cy="-1"
      rx="17"
      ry="6"
      fill="#d9ae3d"
      stroke="#b28a37"
    /></g
  >
  {#if p < 1}{@const dip = ease(p, 0.24, 0.4)}<g
      transform="translate({mix(57, 95, dip) + 130 * paint} {mix(88, 108, dip) +
        9 * Math.sin(paint * 7 * Math.PI) -
        39 * ease(p, 0.9, 1)}) rotate(19) scale(.84)"
      opacity={1 - ease(p, 0.92, 1)}>{@render brushHead()}</g
    >{/if}
{/snippet}
{#snippet layHam()}
  {@render board()}
  <g transform="translate(160 118)"
    >{@render filmSheet()}{@render hamBed(ease(p, 0.04, 0.94) * 6)}</g
  >
  {@const left = 6 - Math.ceil(ease(p, 0.04, 0.94) * 6)}
  {#if left > 0}<g transform="translate(221 55) scale(.63)"
      >{@render plate()}{#each Array(left) as _, i (i)}<g
          transform="translate({-i * 0.7} {-2 - i * 1.3}) scale(1 .65)"
          >{@render hamSlice()}</g
        >{/each}</g
    >{/if}
{/snippet}
{#snippet layer()}
  {@const spread = ease(p, 0.19, 0.91)}{@const drop = ease(
    p,
    0.025,
    0.24,
  )}{@render board()}
  <g transform="translate(160 118)"
    >{@render filmSheet()}{@render hamBed(6)}
    {#if drop > 0}<g
        transform="translate({-24 * (1 - spread)} 0) scale({(0.28 +
          0.74 * spread) *
          drop} {(0.28 + 0.71 * spread) * drop})">{@render duxelles()}</g
      >{/if}
  </g>
  {#if drop < 1}<g
      transform="translate({100 - 40 * drop} {64 -
        7 * drop}) scale(.64) rotate({16 * drop})"
      >{@render plate()}<g
        transform="scale({0.79 * (1 - drop)} {0.39 * (1 - drop)})"
        >{@render duxelles()}</g
      ></g
    >{/if}
  {#if p < 1}<g
      transform="translate({mix(101, 136, drop) +
        spread * 57 * Math.sin(spread * 3.5 * Math.PI)} {mix(61, 117, drop) +
        spread * 21 * Math.cos(spread * 3 * Math.PI) -
        38 * ease(p, 0.92, 1)})"
      opacity={1 - ease(p, 0.94, 1)}>{@render spreader()}</g
    >{/if}
{/snippet}
{#snippet centre()}
  {@const move = ease(p, 0.07, 0.81)}{@render board()}
  <g transform="translate(160 118)"
    >{@render filmSheet()}{@render hamBed(6)}{@render duxelles()}</g
  >
  <g
    transform="translate({128 + 32 * move} {52 +
      66 * move -
      10 * Math.sin(move * Math.PI)}) rotate({-8 * (1 - move)})"
    >{@render fillet(1, 1, id)}</g
  >
  {#if p < 1}<g
      transform="translate({143 + 32 * move + 42 * ease(p, 0.82, 1)} {49 +
        66 * move -
        10 * Math.sin(move * Math.PI) -
        39 * ease(p, 0.82, 1)}) scale(.8)"
      opacity={1 - ease(p, 0.85, 1)}
      >{@render tongs(0.18 + 0.7 * ease(p, 0.8, 0.93))}</g
    >{/if}
{/snippet}
{#snippet wrapHam()}
  {@const curl = ease(p, 0.06, 0.7)}{@const twist = ease(p, 0.72, 0.96)}
  {@render board()}<g transform="translate(160 118)">
    {#if curl < 1}<g
        transform="scale({1 - 0.23 * curl} {1 - 0.65 * curl})"
        opacity={1 - ease(curl, 0.8, 1)}>{@render filmSheet()}</g
      >
      <g transform="scale(1 {1 - 0.59 * curl})"
        >{@render hamBed(6)}{@render duxelles()}</g
      >
    {/if}
    {@render fillet(1, 1, id)}
    <clipPath id={`${id}-roll`}
      ><rect x="-75" y={mix(24, -28, curl)} width="150" height="59" /></clipPath
    >
    <g clip-path={`url(#${id}-roll)`}>{@render hamRoll()}</g>
    {#if curl > 0 && curl < 1}<path
        d="M-75 {mix(37, -16, curl)} Q1 {mix(39, -29, curl)} 73 {mix(
          35,
          -16,
          curl,
        )} l15 2 Q-6 {mix(47, -20, curl)} -90 {mix(42, -11, curl)}Z"
        fill="#cfe4e7"
        fill-opacity=".6"
        stroke="#d5ebec"
        stroke-width="1.4"
      />{/if}
    <g opacity={ease(p, 0.57, 0.79)}>{@render filmWrap(twist)}</g>
  </g>
{/snippet}
{#snippet chill()}
  {@const slide = ease(p, 0.05, 0.67)}{@render fridge()}
  <g
    transform="translate({mix(102, 217, slide)} {mix(150, 124, slide) -
      8 * Math.sin(slide * Math.PI)}) scale({mix(0.86, 0.47, slide)})"
  >
    <g transform="translate(0 18) scale(1.38 .54)">{@render plate()}</g
    >{@render hamRoll()}{@render filmWrap(1)}
  </g>
  {@render timer("15–20 min", part(p, 0.6, 0.98))}
{/snippet}
{#if step === 1}{@render processor()}{:else if step === 2}{@render panMushrooms()}{:else if step === 3}{@render coolPaste()}{:else if step === 4}{@render searBeef()}{:else if step === 5}{@render mustard()}{:else if step === 6}{@render layHam()}{:else if step === 7}{@render layer()}{:else if step === 8}{@render centre()}{:else if step === 9}{@render wrapHam()}{:else if step === 10}{@render chill()}{/if}
