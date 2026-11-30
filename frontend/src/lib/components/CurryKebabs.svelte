<svelte:options namespace="svg" />

<script lang="ts">
  import CurryKebabsPrep from "./CurryKebabsPrep.svelte";
  import { board, bowl, ease, part, mix } from "./ZucchiniKitchen.svelte";
  import { cube, paste, chopped } from "./ChickenCouscousFood.svelte";
  import { burner, measuringCup } from "./CarbonaraFood.svelte";
  import { tongs } from "./KatsuCoating.svelte";
  import { plate } from "./PierogiFood.svelte";
  import { chunk } from "./RatatouilleFood.svelte";
  import { thermometer } from "./ChickenCouscousTools.svelte";
  import { grain } from "./RisottoPot.svelte";
  import { onionQuarter, lettuce } from "./FalafelPitaFood.svelte";
  import { limeHalf } from "./ThaiSteamedFishFood.svelte";
  import Skillet from "./Skillet.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const rows = [82, 101, 120, 139];
  const slots = [-55, -33, -11, 11, 33, 55];
  const faces = [0, 1, 2, 3];
  const pieces = Array.from({ length: 12 }, (_, i) => ({
    i,
    a: i * 2.39996,
    r: Math.sqrt((i + 0.5) / 12),
  }));
  const rice = Array.from({ length: 37 }, (_, i) => {
    const a = i * 2.39996,
      r = Math.sqrt(i / 37);
    return {
      i,
      x: 34 * r * Math.cos(a),
      y: 10 * r * Math.sin(a) - 5 * (1 - r),
    };
  });
  const tau = Math.PI * 2;
</script>

{#snippet griddle(heat: number)}
  {@render burner(149, 179, heat * 1.03)}
  <g transform="translate(0 -38) scale(1 1.26)"
    ><Skillet metalHandle={true} />
    <clipPath id="{id}-ridges"
      ><ellipse cx="146" cy="120" rx="94" ry="30" /></clipPath
    >
    <g clip-path="url(#{id}-ridges)">
      {#each [-9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9] as n (n)}
        <path
          d="M{118 + 12 * n} 83 l38 76"
          fill="none"
          stroke="#344348"
          stroke-width="3.4"
        />
        <path
          d="M{120 + 12 * n} 83 l38 76"
          fill="none"
          stroke="#82918b"
          stroke-width="1.1"
        />
      {/each}
    </g>
  </g>
{/snippet}

{#snippet coat()}
  {@const drop = ease(p, 0.12, 0.27)}
  {@const tip = ease(p, 0.17, 0.34) - ease(p, 0.46, 0.59)}
  {@const pour = part(p, 0.28, 0.46)}
  {@const stir = ease(p, 0.44, 0.92)}
  {@const spin = tau * stir}
  <g transform="translate(155 118) scale(1.11 .98)">{@render bowl()}</g>
  <ellipse
    cx="155"
    cy="119"
    rx="67"
    ry="14"
    fill="#b36c4b"
    stroke="none"
    opacity={pour}
  />
  {#each pieces as b (b.i)}
    {@const theta = b.a + spin * 0.88}
    <g
      transform="translate({155 + 56 * b.r * Math.cos(theta)} {116 +
        10 * b.r * Math.sin(theta) -
        7 * (1 - b.r)}) rotate({22 * Math.sin(theta)}) scale(1.05)"
      >{@render cube(0, ease(p, 0.43 + 0.017 * b.i, 0.69 + 0.019 * b.i))}</g
    >
  {/each}
  {#if p < 0.48}
    <g
      transform="translate({104 - 110 * ease(p, 0.29, 0.47)} {59 -
        45 * ease(p, 0.29, 0.47)}) rotate({28 * (1 - ease(p, 0, 0.2)) +
        31 * drop}) scale(.37)">{@render bowl()}</g
    >
  {/if}
  {#if p < 0.79}<g
      transform="translate({mix(106, 141, drop) + 11 * stir} {mix(
        57,
        112,
        drop,
      ) -
        10 * Math.sin(Math.PI * drop)}) scale({1.35 *
        (1 - ease(p, 0.47, 0.79))})">{@render paste()}</g
    >{/if}
  {#if p < 0.62}
    {@const x = 215 + 111 * ease(p, 0.5, 0.62)}
    {@const y = 65 - 45 * ease(p, 0.5, 0.62)}
    {#if tip > 0.3 && pour < 1}<path
        d="M{x - 22} {y + 1} Q190 85 169 111"
        stroke="#f4edd4"
        stroke-width={1 + 4 * tip}
        fill="none"
      />{/if}
    <g transform="translate({x} {y}) rotate({-54 * tip}) scale(.7)"
      >{@render measuringCup(0.69 * (1 - pour), "#fff4d8")}</g
    >
  {/if}
  {#if p > 0.38 && p < 0.98}
    {@const down = ease(p, 0.38, 0.48) - ease(p, 0.9, 0.98)}
    <WoodenSpoon
      x={153 + 40 * Math.sin(spin)}
      y={58 + down * (58 + 6 * Math.cos(spin))}
      angle={33 + 15 * Math.sin(spin)}
    />
  {/if}
  <path
    d="M77 119 Q83 138 156 138 Q220 138 233 119"
    fill="none"
    stroke="#73a29f"
    stroke-width="3"
  />
{/snippet}

{#snippet food(row: number, n: number, cooked: number, side: number)}
  {@const veg = (row + (n - 1) / 2) % 3}
  <g transform="rotate({((n * 7 + row * 5) % 21) - 10})">
    {#if n % 2 === 0}<g transform="scale({n === 4 ? 1.18 : 1.04})"
        >{@render cube(cooked, 1)}</g
      >
    {:else if veg === 2}<g transform="rotate(-10) scale(.235 .38)"
        >{@render onionQuarter()}</g
      >
    {:else}<g transform="scale({veg === 0 ? 0.89 : 1.05} 1.04)"
        >{@render chunk(veg === 0 ? "pepper" : "zucchini", 1)}</g
      >{/if}
    {#if cooked > 0}
      <g
        transform="rotate({side % 2 ? 13 : -12})"
        fill="none"
        stroke="#613d28"
        stroke-width="1.9"
        opacity={cooked * 0.93}
      >
        <path d="M-6 -4 l9 2 M-6 0 l12 2" />{#if n % 2 === 0}<path
            d="M4 5 l3 .4"
          />{/if}
      </g>
    {/if}
  </g>
{/snippet}

{#snippet shaft(offset: number, roll: number)}
  <g transform="translate({offset} 0)">
    <path
      d="M-87 0 L-77 -1.65 L90 -1.65 Q94 0 90 1.65 L-77 1.65Z"
      fill="#d5b682"
      stroke="#886e4c"
      stroke-width="1.1"
    />
    <path
      d="M69 {Math.sin(roll)} l16 0"
      fill="none"
      stroke="#947749"
      stroke-width="1.2"
    />
  </g>
{/snippet}

{#snippet skewer(row: number, roll: number, cooked: number, insertion = 1)}
  {@render shaft((1 - insertion) * 161, roll)}
  <!-- The side faces share one axis through the shaft. Its grip, meat and vegetables lift together. -->
  {#each faces as face (face)}
    {@const a = roll + (face * Math.PI) / 2}
    {@const h = Math.cos(a)}
    {#if h > 0.002}
      <g transform="translate(0 {5.4 * Math.sin(a)}) scale(1 {h})">
        {#each slots as x, n (x)}<g transform="translate({x} 0)"
            >{@render food(row, n, cooked, face)}</g
          >{/each}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet sides()}
  <g transform="translate(43 53) scale(.86)">
    <g transform="scale(.57 .51)">{@render bowl()}</g>
    <path
      d="M-33 0 Q-29 -11 -11 -12 Q13 -16 29 -6 Q36 0 33 3 Q4 13 -33 0Z"
      fill="#eee5c6"
      stroke="#b2a384"
    />
    {#each rice as g (g.i)}<g
        transform="translate({g.x} {g.y - 2}) rotate({((g.i * 17) % 90) -
          45}) scale(.66 .48)">{@render grain(0, 1)}</g
      >
      {#if g.i % 5 === 0}<g
          transform="translate({g.x - 2} {g.y - 3}) scale(.43)"
          >{@render chopped()}</g
        >{/if}
    {/each}
  </g>
  <g transform="translate(277 53) scale(.86)">
    <g transform="scale(.57 .51)">{@render bowl()}</g>
    {#each [-20, -5, 13, 22, 6, -13] as x, i (x)}<g
        transform="translate({x} {-6 + (i % 3) * 3}) rotate({i * 28 -
          64}) scale(.36 .29)">{@render lettuce()}</g
      >{/each}
  </g>
{/snippet}

<g
  stroke="#413c32"
  stroke-width="2"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  {#if step <= 4}<CurryKebabsPrep {step} progress={p} />
  {:else if step === 5}
    {@const hot = ease(p, 0.14, 0.71)}
    {@render griddle(hot)}
    <g transform="translate(267 154)"
      ><ellipse rx="18" ry="16" fill="#8e9795" stroke="#536367" /><g
        transform="rotate({-65 + 130 * hot})"
        ><path d="M-4 4 v-14 q4 -4 8 0 v13Z" fill="#cfd9cf" /></g
      ></g
    >
    {#if hot > 0.25}<g opacity={hot} stroke="#b0aea0" fill="none">
        {#each [106, 151, 192] as x, i (x)}<path
            d="M{x} {89 + (i % 2) * 4} q-5 -7 0 -12 t0 -13"
            transform="translate(0 {-2 * Math.sin(p * 15 + i)})"
          />{/each}
      </g>{/if}
  {:else if step === 6}{@render coat()}
  {:else if step === 7}
    {@render board()}
    {#each rows as y, i (y)}
      {@const thread = ease(p, 0.01 + i * 0.22, 0.31 + i * 0.22)}
      <g transform="translate(150 {y + 8}) rotate(-3)"
        >{@render skewer(i, 0, 0, thread)}</g
      >
    {/each}
  {:else if step === 8 || step === 9}
    {@render griddle(1)}
    {#each rows as y, i (y)}
      {@const first =
        step === 8 ? ease(p, 0.07 + 0.11 * i, 0.27 + 0.11 * i) : 1}
      {@const next =
        step === 8 ? ease(p, 0.48 + 0.086 * i, 0.7 + 0.086 * i) : 1}
      {@const rolling = Math.sin(first * Math.PI) + Math.sin(next * Math.PI)}
      {@const char =
        step === 8 ? ease(p, 0.15 + 0.05 * i, 0.87 + 0.025 * i) : 1}
      <g
        transform="translate(150 {y - 5 * rolling}) rotate({-3 - 4 * rolling})"
      >
        {@render skewer(i, (first + next) * Math.PI, char)}
        {#if rolling > 0.12}<g transform="translate(80 0) scale(.4)"
            >{@render tongs(0)}</g
          >{/if}
      </g>
    {/each}
    {#if step === 9}
      <!-- The probe enters the side of the largest front piece, above rather than along the shaft. -->
      <g transform="translate(183 133) scale(.96) translate(-171 -134)"
        >{@render thermometer(0.68 + 0.32 * ease(p, 0.1, 0.76), "74°C")}</g
      >
    {/if}
  {:else}
    {@render sides()}
    <g
      transform="translate(159 {57 -
        86 * ease(p, 0.74, 0.96)}) scale(1.32 1.08)">{@render plate()}</g
    >
    {#each [80, 237] as x (x)}
      <g transform="translate({x} 134) scale(1.13 1.27)">{@render plate()}</g>
    {/each}
    {#each [80, 237] as x, i (x)}
      {#each [0, 1] as n (n)}
        {@const row = i * 2 + n}
        {@const place = ease(p, 0.02 + row * 0.16, 0.23 + row * 0.16)}
        <g
          transform="translate({mix(159, x, place)} {mix(
            42 + row * 9,
            124 + n * 18,
            place,
          ) -
            12 * Math.sin(Math.PI * place)}) rotate(-5) scale({mix(
            0.71,
            0.77,
            place,
          )})"
        >
          {@render skewer(row, 0, 1)}
          {#if place > 0 && place < 1}<g transform="translate(77 0) scale(.4)"
              >{@render tongs(0)}</g
            >{/if}
        </g>
      {/each}
      {@const raise =
        ease(p, 0.64 + 0.045 * i, 0.76 + 0.045 * i) -
        ease(p, 0.9 + 0.015 * i, 1)}
      {@const squish =
        ease(p, 0.77 + 0.045 * i, 0.82 + 0.045 * i) -
        ease(p, 0.86 + 0.045 * i, 0.91 + 0.045 * i)}
      <g
        transform="translate({x + mix(35, 0, raise)} {mix(
          148,
          90,
          raise,
        )}) rotate({14 - 39 * raise}) scale({0.59 - 0.09 * squish} .55)"
        >{@render limeHalf()}</g
      >
      {#if squish > 0.07}<path
          d="M{x + 3} 101 q-3 8 -2 {squish * 23} m5 -9 1 4"
          fill="none"
          stroke="#c5bf79"
          stroke-width="1.8"
        />{/if}
    {/each}
  {/if}
</g>
