<svelte:options namespace="svg" />

<script module lang="ts">
  import { lettuce } from "./FalafelPitaFood.svelte";
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";

  export {
    leaf,
    lettuceHead,
    tornLeaf,
    basket,
    wetMark,
    walnut,
    nutBit,
    orangeSegment,
    orangeBit,
    cheeseBit,
    lemonSqueeze,
    jar,
    lid,
  };
  export const leaves = sites(18);
  const seeds = sites(27);
</script>

{#snippet leaf()}
  {@render lettuce()}
  <path
    d="M-2 22 Q1 5 -3 -20 M0 12 Q-12 5 -21 4 M-1 4 Q12 -2 20 -13"
    fill="none"
    stroke="#d5e6a3"
    stroke-width="2.6"
  />
{/snippet}

{#snippet lettuceHead()}
  <g transform="rotate(-17)" stroke-width="1.7">
    <g transform="translate(-7 -2) rotate(-23) scale(.91 .86)"
      >{@render leaf()}</g
    >
    <g transform="translate(6 -4) rotate(19) scale(.82 .82)">{@render leaf()}</g
    >
    <path
      d="M-30 6 Q-9 10 5 5 Q23 2 32 -9 Q37 0 29 12 Q18 28 -3 25 Q-21 25 -30 6Z"
      fill="#d3df9c"
      stroke="#789758"
    />
    <path
      d="M-25 9 Q5 20 30 -4 M-21 13 Q7 24 28 2 M-14 16 Q3 25 24 9"
      fill="none"
      stroke="#96b66a"
      stroke-width="1.8"
    />
    <path
      d="M-6 22 l9 -10 3 12 q-7 4 -12 -2Z"
      fill="#ecedbc"
      stroke="#b6c48a"
    />
  </g>
{/snippet}

{#snippet tornLeaf(i: number)}
  <g transform="scale({i % 2 ? 1 : -1} 1)">
    <path
      d="M-14 2 Q-19 -3 -13 -6 Q-16 -12 -9 -12 Q-5 -16 -2 -12 Q4 -18 7 -12 Q14 -14 15 -8 L12 -5 L16 -3 L10 0 L12 4 L5 3 L4 8 L0 5 L-5 8 Q-9 7 -14 2Z"
      fill={["#9fc769", "#b7d677", "#87b35e"][i % 3]}
      stroke="#567b40"
      stroke-width="1.2"
    />
    <path
      d="M-10 -7 Q-4 -1 4 3 m-6 -4 5 -6"
      stroke="#d8e698"
      fill="none"
      stroke-width="1.5"
    />
  </g>
{/snippet}

{#snippet wetMark(x: number, y: number)}
  <path
    transform="translate({x} {y})"
    d="M0 -4 Q5 1 2 3 Q-4 6 -4 1Z"
    fill="#a8dfe2"
    stroke="#548f9b"
    stroke-width=".8"
  />
{/snippet}

<!-- Open slotted basket; the ribs wrap around its wall as the rotor turns. -->
{#snippet basket(turn = 0)}
  <path
    d="M-76 0 Q-72 34 -52 45 Q-3 62 52 45 Q72 34 76 0Z"
    fill="#d2dfb6"
    stroke="#667b64"
  />
  <g fill="none" stroke="#819a75" stroke-width="3.4">
    {#each [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] as i (i)}
      {@const a = turn + (i * Math.PI) / 8}
      {#if Math.sin(a) >= -0.001}<path
          d="M{73 * Math.cos(a)} {7 + 11 * Math.sin(a)} Q{70 *
            Math.cos(a)} 29 {55 * Math.cos(a)} {39 + 9 * Math.sin(a)}"
        />{/if}
    {/each}
  </g>
  <path
    d="M-68 24 Q0 54 68 24"
    stroke="#eef0d3"
    fill="none"
    stroke-width="2.1"
  />
  <ellipse rx="76" ry="19" fill="#edf0d4" stroke="#718a72" /><ellipse
    rx="70"
    ry="14"
    fill="#92aa83"
    stroke-width="1.2"
  />
{/snippet}

{#snippet walnut()}
  <path
    d="M0 -10 Q4 -16 10 -13 Q15 -12 14 -8 Q21 -8 19 -3 Q24 1 18 5 Q19 12 12 12 Q8 18 2 12 Q-2 17 -8 14 Q-16 16 -17 9 Q-24 8 -21 2 Q-24 -4 -18 -7 Q-17 -14 -11 -12 Q-5 -17 0 -10Z"
    fill="#c6945c"
    stroke="#745137"
    stroke-width="1.7"
  />
  <path
    d="M1 -10 Q-2 -5 1 -1 T1 12 M-9 -10 q4 2 1 6 l-4 2 2 5 -5 4 M7 -10 q-3 5 1 6 l5 -1 1 3 -6 4 3 5 M-19 -3 q4 -2 5 1 M-4 6 l-3 4 M16 6 l-2 2"
    stroke="#8d5c36"
    fill="none"
    stroke-width="2"
  />
  <path
    d="M-15 -8 q2 -3 4 -2 M4 -9 q1 -3 3 -2 M-6 -4 q2 -5 3 -3 M9 5 q4 -2 5 -4"
    stroke="#e9c490"
    fill="none"
    stroke-width="2.3"
  />
{/snippet}

{#snippet nutBit(i: number)}
  <path
    d="M-8 1 q-3 -5 2 -6 q0 -4 5 -3 l3 2 3 -1 2 4 -2 3 2 3 -6 2 -3 -2 q-5 3 -6 -2Z"
    fill={i % 2 ? "#c8955f" : "#dbad74"}
    stroke="#886240"
    stroke-width="1.1"
  />
  <path
    d="M-5 -3 q5 -2 3 2 l-2 2 m6 -5 2 2 -2 4"
    fill="none"
    stroke="#9b7048"
    stroke-width="1.2"
  />
{/snippet}

<!-- Naked orange segments have a thin pale membrane and visible juice sacs, not rind. -->
{#snippet orangeSegment()}
  <path
    d="M-38 -3 Q0 -11 38 -3 Q33 8 20 11 Q-3 17 -25 9 Q-35 5 -38 -3Z"
    fill="#ffa54d"
    stroke="#f7d8a6"
    stroke-width="2.1"
  />
  <path
    d="M-31 -1 l9 6 M-21 -2 l10 10 m2 -11 6 12 m6 -12 1 12 m10 -12 -3 11 m13 -11 -5 8"
    stroke="#ffd294"
    fill="none"
    stroke-width="1.6"
  />
{/snippet}

{#snippet orangeBit(i: number)}
  <path
    d="M-10 -4 L3 -7 L11 -1 L8 6 Q1 11 -7 6Z"
    fill={i % 2 ? "#ffa449" : "#f4983f"}
    stroke="#f8cc91"
    stroke-width="1.3"
  />
  <path
    d="M-6 -2 l4 6 m1 -8 4 7 m1 -6 2 3"
    fill="none"
    stroke="#ffd29b"
    stroke-width="1.3"
  />
{/snippet}

{#snippet cheeseBit()}
  <path
    d="M-8 -4 l9 -4 8 4 v8 l-9 4 -8 -4Z"
    fill="#e4dcba"
    stroke="#9b977e"
    stroke-width="1.15"
  />
  <path
    d="M-8 -4 l9 -4 8 4 -9 4Z"
    fill="#f2ead0"
    stroke="#b7b095"
    stroke-width="1"
  />
  <path
    d="M-5 -5 l3 1 1 -2 3 .5 M2 4 l2 -2 2 1"
    fill="none"
    stroke="#63918c"
    stroke-width="1.4"
  />
{/snippet}

{#snippet lemonSqueeze(
  t: number,
  x: number,
  y: number,
  targetY: number,
  size = 1,
)}
  {@const close = ease(t, 0.12, 0.43) - 0.85 * ease(t, 0.57, 0.79)}
  {@const leave = ease(t, 0.79, 1)}
  {#if t < 1}
    <g
      transform="translate({x + 64 * leave} {y -
        62 * leave}) rotate(14) scale({size * (1 - 0.27 * close)} {size *
        (1 + 0.07 * close)})"
    >
      <path
        d="M-28 -4 Q-13 -26 9 -20 Q24 -17 28 -6 Q25 4 5 9 Q-20 13 -28 -4Z"
        fill="#e7bc39"
        stroke="#937d37"
      />
      <path
        d="M-26 -5 Q-7 -16 22 -7 L27 -5 Q15 9 -2 9 Q-22 8 -26 -5Z"
        fill="#f5dc78"
        stroke="#fbf0b5"
        stroke-width="2"
      />
      <path
        d="M-18 -4 L-5 3 M-7 -8 L-2 3 M6 -9 L2 2 M18 -6 L6 2"
        fill="none"
        stroke="#fff0ad"
        stroke-width="1.7"
      />
    </g>
    {#each [0, 1, 2, 3, 4] as i (i)}
      {@const f = part(t, 0.25 + i * 0.06, 0.48 + i * 0.06)}
      {#if f > 0 && f < 1}<ellipse
          cx={x + ((i % 3) - 1) * 4 - 2 * f}
          cy={mix(y + 8 * size, targetY, f * f)}
          rx="1.8"
          ry="3.2"
          fill="#f4df85"
          stroke="#b39d4c"
          stroke-width=".7"
        />{/if}
    {/each}
  {/if}
{/snippet}

{#snippet jar(
  oil: number,
  vinegar: number,
  blended: number,
  slosh = 0,
  seasoned = 1,
)}
  {@const total = 31 * oil + 16 * vinegar}
  <path
    d="M-23 -78 H23 V-68 Q33 -63 33 -56 V-7 Q33 0 26 1 H-26 Q-33 0 -33 -7 V-56 Q-33 -63 -23 -68Z"
    fill="#c9ddda"
    fill-opacity=".82"
    stroke="#627d7b"
  />
  <ellipse
    cy="-78"
    rx="24"
    ry="4.3"
    fill="#b1c7c4"
    stroke="#678582"
    stroke-width="1.6"
  />
  {#if total > 0}
    <path
      d="M-30 {-4 - total} Q-10 {-7 - total - 2 * slosh} 0 {-4 -
        total} T30 {-4 -
        total -
        2 * slosh} V-7 Q30 -3 25 -3 H-25 Q-30 -3 -30 -7Z"
      fill="#cfb14f"
      stroke="none"
    />
    <path
      d="M-30 {-4 - 16 * vinegar} Q-9 {-7 - 16 * vinegar + 3 * slosh} 0 {-4 -
        16 * vinegar} T30 {-4 -
        16 * vinegar} V-7 Q30 -3 25 -3 H-25 Q-30 -3 -30 -7Z"
      fill="#654039"
      stroke="none"
    />
    <path
      d="M-30 {-4 - total} Q-14 {-6 - total + 3 * slosh} 2 {-4 -
        total} T30 {-4 -
        total -
        2 * slosh} V-7 Q30 -3 25 -3 H-25 Q-30 -3 -30 -7Z"
      fill="#a4733e"
      stroke="none"
      opacity={blended}
    />
    {#each seeds as s (s.i)}
      {#if seasoned > s.i / seeds.length}<ellipse
          cx={mix(-6 + s.x * 9, 26 * s.x, blended)}
          cy={-7 -
            Math.min(
              total * 0.88,
              mix((s.y + 1) * 4, (s.y + 1) * total * 0.44, blended),
            )}
          rx="1.15"
          ry=".95"
          fill={s.i % 3 ? "#e2b968" : "#4e3e32"}
          stroke="none"
        />{/if}
    {/each}
  {/if}
  <path
    d="M-26 -51 v20 M-26 -22 v5 M26 -13 v5 M-23 -72 H22"
    stroke="#eff6df"
    stroke-width="2.2"
    fill="none"
  />
{/snippet}

{#snippet lid()}
  <path
    d="M-26 -4 Q0 -8 26 -4 V3 Q0 9 -26 3Z"
    fill="#81a19b"
    stroke="#4f726e"
  />
  <ellipse
    cy="-4"
    rx="26"
    ry="5"
    fill="#acc4b7"
    stroke="#63847b"
    stroke-width="1.6"
  />
  <path
    d="M-18 -1 v4 m8 -3 v4 m10 -4 v4 m10 -4 v3 m9 -4 v4"
    fill="none"
    stroke="#5d8179"
    stroke-width="1.2"
  />
{/snippet}
