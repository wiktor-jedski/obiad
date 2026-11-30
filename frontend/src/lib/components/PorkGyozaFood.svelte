<svelte:options namespace="svg" />

<script module lang="ts">
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";
  export { filling, wrapper, ring };
  const folds = [0.055, 0.195, 0.335, 0.475, 0.615, 0.755];
  const pieces = [
    [-8, -2],
    [-5, -6],
    [2, -3],
    [7, -5],
    [10, 0],
    [4, 2],
    [-3, 1],
  ];
  /** Finds a point along the wrapper's back rim, from left to right. */
  export function rim(t: number) {
    const a = Math.PI * t;
    return { x: -50 * Math.cos(a), y: -30 * Math.sin(a) };
  }
</script>

{#snippet ring(i: number)}
  <ellipse
    rx="3.2"
    ry="2.15"
    fill={i % 3 === 0 ? "#dce4ad" : "#82a859"}
    stroke="#4c7743"
    stroke-width=".95"
  />
  <ellipse rx="1.3" ry=".86" fill="#d5d9a1" stroke="none" />
{/snippet}

{#snippet filling()}
  <path
    d="M-15 1 q0-4 4-6 q0-4 5-4 q3-4 8-2 q4-2 7 3 q5 1 4 5 q4 3 2 6 q-4 4-10 3 q-7 2-14-1 q-6 0-6-4Z"
    fill="#c58478"
    stroke="#86594e"
    stroke-width="1.3"
  />
  {#each pieces as [x, y], i (x)}
    {#if i % 3 === 0}<path
        d="M{x - 1} {y} l1-2 3 1 -1 2Z"
        fill="#729155"
        stroke="none"
      />{:else}<path
        d="M{x - 1} {y} q1.5-2.5 3.5-.6"
        fill="none"
        stroke={i % 2 ? "#e7b6a1" : "#a96860"}
        stroke-width="1.6"
      />{/if}
  {/each}
{/snippet}

<!-- The round skin folds about its diameter. Only the near edge is gathered;
     each flap lays across its neighbor on an otherwise smooth back wall. -->
{#snippet wrapper(
  fold: number,
  wet: number,
  pleated: number,
  browned = 0,
  steamed = 0,
  filled = true,
)}
  {@const lift = ease(fold)}
  {@const seam = mix(40, -40, lift)}
  {#if fold < 1}
    <path
      d="M-50 0 A50 30 0 0 1 50 0 Q28 9 0 8 Q-31 8 -50 0Z"
      fill="#f5e4bf"
      stroke="#ab9677"
      stroke-width="1.7"
    />
    <path
      d="M-48.5 0 A48.5 28 0 0 1 48.5 0"
      pathLength="1"
      stroke-dasharray="{wet} 1"
      opacity={wet > 0 ? 0.9 : 0}
      stroke="#86acaa"
      stroke-width="3.1"
      fill="none"
    />
    {#if filled}<g transform="translate(0 1) scale(1.22)">{@render filling()}</g
      >{/if}
  {/if}
  <path
    d="M-50 0 C-47 {seam} 47 {seam} 50 0 Q40 {2 + 8 * lift} 26 {3 +
      7 * lift} Q0 {1 + 11 * lift} -26 {3 + 7 * lift} Q-41 {2 +
      8 * lift} -50 0Z"
    fill="#f2deb6"
    stroke="#9b8165"
    stroke-width="1.65"
  />
  {#if steamed > 0}<path
      d="M-50 0 C-47 -40 47 -40 50 0 Q40 10 26 10 Q0 12 -26 10 Q-41 10 -50 0Z"
      fill="#f8eaca"
      stroke="none"
      opacity={0.65 * steamed}
    />{/if}
  {#if fold > 0.55}
    <path
      d="M-45 0 Q-44 -9 -34 -16 M-24 5 Q-11 0 10 0 Q24 0 33 4"
      fill="none"
      stroke="#debf93"
      stroke-width="1.9"
      opacity={lift}
    />
    <path
      d="M-46 2 Q-32 8 -9 8 Q21 10 45 2 Q38 11 22 12 Q-24 16 -40 7Z"
      fill="#ac602f"
      stroke="#88502f"
      stroke-width="1.5"
      opacity={browned}
    />
  {/if}
  {#each folds as start, i (start)}
    {@const gather = ease(
      part(pleated, i / folds.length, (i + 1) / folds.length),
    )}
    {#if gather > 0}
      {@const a = rim(start)}
      {@const b = rim(start + 0.115)}
      {@const fx = mix(a.x, b.x + 2, gather)}
      {@const fy = mix(a.y, b.y - 1, gather)}
      <path
        d="M{a.x} {a.y + 2} Q{a.x + 5} {a.y - 4 * gather} {fx} {fy} Q{fx +
          2} {fy + 3} {fx - 3} {fy + 6} Q{a.x + 2} {a.y + 9} {a.x + 4} {a.y +
          17 * gather} Q{a.x - 3} {a.y + 9} {a.x} {a.y + 2}Z"
        fill="#ead1a8"
        stroke="#a88b67"
        stroke-width="1.45"
        opacity={Math.min(1, gather * 4)}
      />
      <path
        d="M{a.x + 2} {a.y + 2} Q{a.x + 5} {a.y - 1} {fx - 1} {fy + 1.5}"
        fill="none"
        stroke="#fff0cb"
        opacity={gather}
        stroke-width="2"
      />
    {/if}
  {/each}
{/snippet}
