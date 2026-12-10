<svelte:options namespace="svg" />

<script module lang="ts">
  import { grain } from "./RisottoTools.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  const grains = sites(46),
    bits = sites(18);
  /** Savoy leaf with the stalk end facing the cook, and its removable raised rib. */
  export { leaf, rib };
  /** The cored head, cooked filling, and wrapped parcel retain their geometry across steps. */
  export { head, riceBed, mince, mound, roll };
</script>

{#snippet leaf(cooked = 1)}
  <path
    d="M-5 48 Q-10 42 -21 42 Q-38 49 -46 36 Q-61 36 -65 23 Q-79 20 -75 6 Q-85 -4 -75 -15 Q-75 -29 -60 -31 Q-58 -44 -43 -43 Q-34 -54 -19 -48 Q-8 -58 5 -51 Q19 -56 28 -47 Q45 -51 53 -39 Q65 -42 68 -27 Q81 -22 76 -9 Q86 5 75 13 Q78 27 62 30 Q59 40 44 39 Q38 49 23 43 Q11 43 5 49Z"
    fill={`hsl(${102 - 21 * cooked} ${34 + 2 * cooked}% ${43 + 15 * cooked}%)`}
    stroke="#466a3c"
  />
  <g fill="none" stroke={cooked ? "#d5e0a1" : "#a0c784"} stroke-linecap="round">
    <path
      d="M1 47 Q-2 14 2 -12 L-1 -44 M0 29 Q-28 25 -57 7 M0 17 Q28 15 61 -6 M0 4 Q-25 -1 -48 -24 M1 -9 Q27 -13 44 -34 M1 -20 Q-17 -25 -28 -39"
      stroke-width="2.6"
    />
    <path
      d="M-22 23 l-15 6 m1 -17 -11 -2 m17 0 -7 -12 m15 0 -4 -11 m45 24 16 6 m-6 -12 7 -10 m-6 -17 13 1 m-14 3 2 -8 m-7 -4 1 -10 m-44 37 -13 -1"
      stroke-width="1.5"
    />
  </g>
  <path
    d="M-62 -14 q5 -6 11 -3 m10 -17 q4 -4 8 -2 m16 19 q5 -6 10 -3 m21 9 q3 -4 9 -3 m29 -4 q6 -5 11 -2 M-55 19 q5 4 9 2 m55 9 q5 -4 10 -2 m23 -10 q5 2 9 -1"
    fill="none"
    stroke="#67904e"
    stroke-width="2.2"
  />
{/snippet}
{#snippet rib()}
  <path
    d="M-5 46 Q-6 28 -2 6 L1 -23 Q4 -7 4 11 Q2 35 6 46 L3 51Z"
    fill="#d5dc9b"
    stroke="#849558"
    stroke-width="1.4"
  /><path d="M-1 45 Q-3 27 1 4" fill="none" stroke="#f2efbe" stroke-width="2" />
{/snippet}
{#snippet head()}
  <path
    d="M-60 12 Q-71 -3 -59 -22 Q-58 -38 -39 -43 Q-24 -57 -4 -48 Q13 -59 30 -47 Q54 -48 60 -27 Q74 -14 64 6 Q66 27 44 36 Q29 49 7 44 Q-12 53 -30 42 Q-52 43 -60 24Z"
    fill="#779a56"
  />
  {#each [-1, 1] as side (side)}<g transform="scale({side} 1)">
      <path
        d="M-1 12 Q-36 19 -58 -4 Q-48 18 -59 16 Q-54 32 -38 33 Q-27 47 -10 39 Q6 45 18 37 Q-8 31 -1 12Z"
        fill="#98b86e"
        stroke="#527442"
      />
      <path
        d="M-1 13 Q-33 10 -44 -19 Q-32 -11 -14 -17 Q-19 -31 -39 -40 Q-8 -42 2 -16Z"
        fill="#acc67e"
        stroke="#638147"
      />
      <path
        d="M-2 10 Q-36 -2 -54 -23 M-5 17 Q-23 27 -47 26 m27 -3 -9 10 M-5 6 Q-18 -9 -18 -29"
        fill="none"
        stroke="#d7dea1"
        stroke-width="2.3"
      />
    </g>{/each}
  <ellipse rx="18" ry="11" cy="7" fill="#515d39" stroke="#6b8149" /><ellipse
    cy="8"
    rx="12"
    ry="6"
    fill="#656f41"
    stroke="none"
  />
{/snippet}
{#snippet riceBed(plump = 1)}
  {#each grains as s (s.i)}<g
      transform="translate({54 * s.x} {13 * s.y}) rotate({s.angle}) scale(.78)"
      >{@render grain(0, plump)}</g
    >{/each}
{/snippet}
{#snippet mince(done: number)}
  <path
    d="M-6 0 Q-8 -4 -4 -5 Q-2 -9 1 -6 Q6 -7 6 -4 Q11 -2 7 2 Q5 6 1 4 Q-4 7 -5 3Z"
    fill={`hsl(${4 + 23 * done} ${49 - 18 * done}% ${66 - 16 * done}%)`}
    stroke={done > 0.6 ? "#7a5a43" : "#a15e59"}
    stroke-width="1.1"
  />
  <path
    d="M-4 -1 q1 -3 4 -.6 m1 3 q2 -2 4 -1"
    stroke={done > 0.6 ? "#d1ab85" : "#edb5ac"}
    stroke-width="1.3"
    fill="none"
  />
{/snippet}
{#snippet mound()}
  <path
    d="M-37 1 Q-39 -4 -32 -6 Q-28 -13 -21 -10 Q-13 -16 -6 -11 Q1 -16 7 -12 Q20 -16 24 -8 Q35 -10 37 -2 Q42 4 33 7 Q0 16 -34 9Z"
    fill="#d5bb94"
    stroke="#96764e"
  />
  {#each grains as s (s.i)}<g
      transform="translate({34 * s.x} {9 * s.y -
        1}) rotate({s.angle}) scale(.64)">{@render grain(0, 1)}</g
    >{/each}
  {#each bits as s (s.i)}<g
      transform="translate({32 * s.x} {8 * s.y -
        2}) rotate({s.angle}) scale(.50)">{@render mince(1)}</g
    >{/each}
{/snippet}
{#snippet roll(cooked = 0)}
  <path
    d="M-39 -2 Q-39 -12 -30 -14 Q-11 -20 17 -16 Q34 -16 39 -8 Q43 -1 38 9 Q35 14 24 15 Q-1 20 -28 15 Q-37 15 -39 7Z"
    fill={`hsl(${84 - 14 * cooked} 37% ${58 - 6 * cooked}%)`}
    stroke="#596e3c"
  />
  <path
    d="M-27 -13 Q-39 -7 -31 8 Q-31 13 -24 15 M25 -14 Q35 -7 29 5 Q26 12 20 15 M-18 -15 Q-12 -6 -15 2 Q-14 8 -3 15 M-15 -1 Q-5 -3 4 -11 M-15 3 Q-4 4 7 0 M-16 7 Q-22 4 -27 4"
    fill="none"
    stroke="#d0d69b"
    stroke-width="1.8"
  />
  <path
    d="M-34 -7 Q-26 -5 -25 0 L-29 7 M33 -7 Q26 -6 24 3 l7 1"
    fill="none"
    stroke="#698348"
    stroke-width="1.8"
  />
{/snippet}
