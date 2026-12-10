<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites, rice } from "./MejadraKitchen.svelte";
  import { grain, portion } from "./RisottoTools.svelte";
  import { mince } from "./CabbageRollFood.svelte";
  import { chunk } from "./RatatouilleFood.svelte";
  import { floret } from "./TofuStirFryFood.svelte";
  import { bowl, onionDie, part, mix, ease } from "./ZucchiniKitchen.svelte";
  import { shaker } from "./TongsAndShaker.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";

  export const crumbs = sites(38);
  export const greens = sites(32);
  const flecks = sites(16);
  const clumps = [
    [-46, -4],
    [-14, -8],
    [13, 7],
    [43, -2],
  ];
  export const sauce = "#785031";
  export {
    oil,
    soyPool,
    meatBit,
    meat,
    veggies,
    riceLayer,
    portionOfDish,
    pouringBowl,
    stir,
    blackPepper,
  };

  // The receiving pan stays still. Ingredients slide to the tipped rim before dropping.
  function fromBowl(
    t: number,
    delay: number,
    sx: number,
    sy: number,
    x: number,
    y: number,
  ) {
    if (t >= 1) return `translate(${x} ${y})`;
    const slide = 1 - ease(t, 0.08 + delay, 0.37 + delay);
    const fall = ease(t, 0.37 + delay, 0.66 + delay);
    const a = (34 * ease(t, 0.02, 0.34) * Math.PI) / 180;
    const dx = (sx - 114) * slide,
      dy = (sy - 65) * slide;
    return `translate(${mix(114 + dx * Math.cos(a) - dy * Math.sin(a), x, fall)} ${mix(65 + dx * Math.sin(a) + dy * Math.cos(a), y, fall * fall)})`;
  }
</script>

{#snippet pouringBowl(t: number, raw = false)}
  {@const gone = ease(t, 0.86, 1)}
  {#if t < 1}
    <g
      transform="translate({114 - 24 * gone} {65 - 8 * gone}) rotate({34 *
        ease(t, 0.02, 0.34)}) scale(.58 .52) translate(-69 0)"
      opacity={1 - gone}
    >
      {#if raw}
        <path
          d="M-70 -2 Q-69 17 -54 23 Q-5 34 52 23 Q67 18 69 -2Z"
          fill="#9aa7ad"
        />
        <ellipse rx="69" ry="18" fill="#e1e6e4" /><ellipse
          rx="62"
          ry="12.5"
          fill="#adb9bb"
          stroke="#87989d"
        />
      {:else}{@render bowl()}{/if}
    </g>
  {/if}
{/snippet}

{#snippet oil(amount: number, heat: number, p: number)}
  {#if amount > 0}
    <g transform="translate({mix(159, 146, amount)} 120) scale({amount})">
      <path
        d="M-76 2 Q-73 -14 -40 -16 Q-13 -21 3 -14 Q25 -18 50 -11 Q80 -10 78 2 Q74 15 37 15 Q10 19 -10 15 Q-42 21 -70 11Z"
        fill="#b9a859"
        fill-opacity=".87"
        stroke="#d7c57a"
        stroke-width="1.3"
      />
      <g
        fill="none"
        stroke="#f4df99"
        stroke-width="2"
        opacity={heat}
        transform="translate({1.6 * Math.sin(p * 15)} 0)"
        ><path
          d="M-58 -5 q8 -5 22 -6 M15 10 q18 1 32 -3 M-15 -1 q5 -2 14 -1"
        /></g
      >
    </g>
  {/if}
{/snippet}

{#snippet soyPool(x: number, y: number, rx: number, ry: number, amount: number)}
  {#if amount > 0}
    <ellipse
      cx={x}
      cy={y}
      rx={rx * Math.sqrt(amount)}
      ry={ry * Math.sqrt(amount)}
      fill={sauce}
      stroke="#62412f"
      stroke-width="1.2"
    />
    <path
      d="M{x - rx * 0.76 * Math.sqrt(amount)} {y -
        ry * 0.3 * Math.sqrt(amount)} q{rx * 0.15 * amount} {-ry *
        0.4 *
        amount} {rx * 0.4 * amount} {-ry * 0.43 * amount}"
      fill="none"
      stroke="#b48558"
      stroke-width={1.6 * amount}
    />
  {/if}
{/snippet}

{#snippet meatBit(i: number, brown: number, glaze: number)}
  {@render mince(brown)}
  {#if glaze > 0}
    <g opacity={glaze}>
      <path
        d="M-6 0 Q-6 -3 -3 -3 Q-1 -5 2 -3 Q6 -5 7 -1 Q9 1 6 3 Q3 1 0 3 Q-4 5 -6 0Z"
        fill="#835535"
        stroke="none"
      />
      <path
        d="M-3 -1 q2 -2 5 -1"
        fill="none"
        stroke="#bf9263"
        stroke-width="1.2"
      />
      {#if i % 5 === 1}<path
          d="m1 1 2 -1 1 1 -2 1z"
          fill="#dfca99"
          stroke="none"
        />{/if}
    </g>
  {/if}
{/snippet}

{#snippet meat(
  load: number,
  breakup: number,
  brown: number,
  glaze: number,
  motion = 0,
)}
  {#each crumbs as s (s.i)}
    {@const group = s.i % 4}
    {@const c = clumps[group]}
    {@const fall = ease(
      load,
      0.02 + (s.i % 7) * 0.018,
      0.69 + (s.i % 7) * 0.038,
    )}
    {@const separate = ease(breakup * 4, group + 0.16, group + 0.87)}
    {@const x = mix(c[0] + s.x * 14, 81 * s.x, separate)}
    {@const y = mix(c[1] + s.y * 8, 23 * s.y, separate)}
    <g
      transform="{fromBowl(
        load,
        group * 0.035,
        74 + x * 0.39,
        62 + y * 0.4,
        146 + x + motion * Math.cos(s.i) * 6,
        119 + y + motion * Math.sin(s.i) * 3,
      )} rotate({s.angle + motion * 16}) scale({mix(0.65, 0.97, fall)})"
    >
      {@render meatBit(s.i, brown, glaze)}
    </g>
  {/each}
  {#each clumps as c, i (c)}
    {@const fall = ease(load, 0.1, 0.8)}
    {@const release = ease(breakup * 4, i + 0.13, i + 0.62)}
    {#if release < 1}
      <g
        transform="{fromBowl(
          load,
          i * 0.035,
          74 + c[0] * 0.39,
          62 + c[1] * 0.4,
          146 + c[0],
          118 + c[1],
        )} scale({mix(0.45, 1, fall)})"
        opacity={1 - release}
      >
        <path
          d="M-11 0 q-2 -5 1 -7 q4 -4 5 1 l-1 6 q1 5 4 2 l2 -9 q1 -3 4 -2 q2 1 1 5 L4 1 q0 3 2 2 l3 -7 q2 -4 5 -1"
          fill="none"
          stroke="#bd7771"
          stroke-width="4.3"
        />
        <path
          d="M-11 -1 q-1 -6 2 -6 M0 3 q1 -2 2 -8 M8 2 l3 -7"
          fill="none"
          stroke="#edaaa3"
          stroke-width="1.8"
        />
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet veggies(load: number, cooked: number, motion = 0)}
  {#each greens as s (s.i)}
    {@const fall = ease(
      load,
      0.03 + (s.i % 8) * 0.026,
      0.65 + (s.i % 8) * 0.04,
    )}
    {@const wx = s.x * 78}
    {@const wy = s.y * 23}
    {@const kind = s.i % 5}
    <g
      transform="{fromBowl(
        load,
        (s.i % 8) * 0.026,
        74 + wx * 0.39,
        62 + wy * 0.34,
        146 + wx + motion * 7 * Math.cos(s.i),
        120 + wy + motion * 3 * Math.sin(s.i),
      )} rotate({s.angle * (0.4 + fall * 0.6) + motion * 12}) scale({(kind < 2
        ? 0.53
        : kind === 2
          ? 0.71
          : 0.69) * mix(0.74, 1, fall)})"
    >
      {#if kind < 2}{@render floret()}
      {:else if kind < 4}{@render chunk("pepper", 1)}
      {:else}{@render onionDie()}{/if}
      {#if cooked > 0}<path
          d={kind < 2
            ? "M-10 -7 q3 -4 7 -3 m8 1 3 -2"
            : kind < 4
              ? "M-6 1 l5 2 3 -1"
              : "M-4 2 l5 1"}
          fill="none"
          stroke={kind < 2 ? "#3e733c" : "#b37b44"}
          stroke-width="1.7"
          opacity={cooked}
        />{/if}
    </g>
  {/each}
{/snippet}

{#snippet riceLayer(
  load: number,
  cook: number,
  water: number,
  rich: number,
  motion = 0,
)}
  {#if water > 0}
    <ellipse
      cx={mix(177, 146, water)}
      cy="119"
      rx={91 * Math.sqrt(water)}
      ry={27 * Math.sqrt(water)}
      fill="#d5b879"
      stroke="#bd9b61"
      stroke-width="1.3"
    />
    <path
      d="M92 112 q11 -8 29 -9 m51 30 q16 -1 27 -6"
      stroke="#ffe2a2"
      fill="none"
      stroke-width="2.3"
      opacity={water}
    />
  {/if}
  {#if cook > 0}
    <path
      transform="translate(146 119) scale({Math.sqrt(cook)})"
      d="M-87 1 Q-86 -10 -67 -15 Q-57 -21 -39 -21 Q-24 -28 -6 -24 Q12 -29 30 -22 Q48 -24 61 -17 Q80 -16 83 -7 Q94 -1 82 8 Q72 19 49 18 Q31 28 11 22 Q-8 29 -25 23 Q-42 25 -57 17 Q-77 18 -87 6Z"
      fill={rich > 0.38 ? "#d7b172" : "#e0c58c"}
      stroke="#b99967"
      stroke-width="1.3"
    />
  {/if}
  {#each rice as s (s.i)}
    {@const fall = ease(load, (s.i % 18) * 0.019, 0.58 + (s.i % 18) * 0.022)}
    <g
      transform="{fromBowl(
        load,
        (s.i % 18) * 0.014,
        74 + 24 * s.x,
        62 + 6 * s.y,
        146 + s.x * 84 + motion * 6 * Math.cos(s.i),
        119 + s.y * 23 + motion * 3 * Math.sin(s.i),
      )} rotate({s.angle + motion * 16}) scale({mix(0.7, 1, fall)})"
      opacity={1 - 0.2 * water}
    >
      {@render grain(rich * 0.65, cook)}
    </g>
  {/each}
{/snippet}

{#snippet portionOfDish(i: number)}
  {@render portion()}
  <g transform="translate(-13 -6) rotate({i % 2 ? -17 : 12}) scale(.57)"
    >{@render floret()}</g
  >
  <g transform="translate(14 -2) rotate(26) scale(.43)">{@render floret()}</g>
  <g transform="translate(-2 -4) scale(.72)">{@render meatBit(i, 1, 1)}</g>
  <g transform="translate(10 4) scale(.7)">{@render meatBit(i + 1, 1, 1)}</g>
  <g transform="translate(-18 2) scale(.59)">{@render chunk("pepper", 1)}</g>
  <g transform="translate(19 -5) scale(.46)">{@render chunk("pepper", 1)}</g>
  <g transform="translate(-4 5) scale(.50)">{@render onionDie()}</g>
{/snippet}

{#snippet stir(t: number, fold = false)}
  {@const enter = ease(t, 0, 0.12)}
  {@const travel = part(t, 0.12, 0.87)}
  {@const leave = ease(t, 0.87, 1)}
  {@const a = Math.PI * 2 * travel * (fold ? 1.5 : 2)}
  {#if t > 0 && t < 1}
    <g opacity={enter * (1 - leave)}
      ><WoodenSpoon
        x={146 + 55 * Math.cos(a)}
        y={117 +
          13 * Math.sin(a) -
          35 * (1 - enter + leave) -
          (fold ? 7 * Math.max(0, -Math.sin(a)) : 0)}
        angle={27 + 14 * Math.cos(a)}
      /></g
    >
  {/if}
{/snippet}

{#snippet blackPepper(t: number, x: number, keep: number)}
  {#if t > 0 && t < 1}
    <g opacity={ease(t, 0, 0.08) - ease(t, 0.86, 1)}
      >{@render shaker(x, true, t)}</g
    >
  {/if}
  {#each flecks as f (f.i)}
    {@const fall = ease(t, 0.12 + f.i * 0.028, 0.43 + f.i * 0.028)}
    {#if keep > 0 || fall > 0}
      {@const d = keep > 0 ? 1 : fall}
      <ellipse
        cx={mix(x + 5 * Math.sin(f.i), x + f.x * 35, d)}
        cy={mix(64, 118 + f.y * 13, d * d)}
        rx="1.5"
        ry="1.1"
        fill="#49392f"
        stroke="none"
      />
    {/if}
  {/each}
{/snippet}
