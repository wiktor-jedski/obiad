<svelte:options namespace="svg" />

<script module lang="ts">
  import { bonnet, bonnetCap } from "./MangoChowFood.svelte";
  export { half, pepperHalf, pepperPlug, gloves, carrotRibbon };
  // The cut-out goes through the outer edge, not just the white patch on the face.
  export const cabbageNotch = "M-76 -55 H76 V54 H22 L0 -5 L-22 54 H-76Z";
  export const coreWedge = "M0 -5 L22 54 H-22Z";
  export const pepperNotch =
    "M-32 -19 H-9 L-6 -7 L0 4 L7 -7 L10 -19 H32 V24 H-32Z";
</script>

{#snippet half()}
  <path
    d="M-67 4 Q-72 -18 -54 -32 Q-39 -47 -17 -44 Q1 -51 21 -43 Q44 -44 58 -28 Q75 -15 67 7 Q64 28 40 37 Q22 47 0 42 Q-25 46 -42 33 Q-63 25 -67 4Z"
    fill="#8fad71"
    stroke="#5d7846"
  />
  <path
    d="M-63 0 Q-66 -17 -48 -30 Q-31 -43 -13 -39 Q6 -45 24 -37 Q47 -36 57 -21 Q69 -7 59 12 Q44 29 24 31 Q5 42 -18 33 Q-52 28 -63 0Z"
    fill="#e4e9b5"
    stroke="#a8be82"
    stroke-width="1.6"
  />
  {#each [1, 0.79, 0.58, 0.36] as k (k)}
    <g transform="translate(0 11) scale({k}) translate(0 -11)" fill="none">
      <path
        d="M-9 31 C-22 18 -38 24 -49 5 C-55 -4 -49 -13 -58 -16 M-50 -9 Q-52 -24 -34 -27 Q-22 -39 -9 -32 Q-1 -37 8 -33 M8 28 Q21 15 36 16 Q51 10 54 -4 Q49 -13 56 -17 M42 -15 Q38 -26 22 -23 Q17 -34 4 -29"
        stroke="#a0b97d"
        stroke-width="2.6"
      />
      <path
        d="M-11 24 Q-20 11 -29 12 T-45 -9 M8 18 Q12 11 22 9 T36 -9"
        stroke="#fff2cd"
        stroke-width="3.1"
      />
    </g>
  {/each}
  <path
    d="M-17 37 Q-8 20 -2 0 Q0 -7 3 0 Q8 21 18 37 Q2 49 -17 37Z"
    fill="#f2edc9"
    stroke="#bdc396"
    stroke-width="1.5"
  />
  <path
    d="M-7 34 l5 -16 m9 15 -4 -12"
    fill="none"
    stroke="#dad8ac"
    stroke-width="1.4"
  />
{/snippet}

{#snippet pepperHalf()}
  {@render bonnet()}
  <path
    d="M-5 -9 Q-16 -14 -18 -6 Q-25 -5 -23 4 Q-24 11 -15 10 Q-10 15 -5 12 Q0 16 6 12 Q14 16 17 10 Q25 10 24 2 Q26 -4 17 -6 Q11 -12 4 -8Z"
    fill="#f79446"
    stroke="#ffb765"
    stroke-width="1.3"
  />
  <path
    d="M-19 -3 Q-12 -7 -8 -2 Q-6 7 -14 9 Q-20 9 -20 4Z M9 -3 Q16 -8 19 -1 Q21 5 13 9 Q5 9 9 -3Z M-5 5 Q1 2 5 6 Q7 11 0 12 Q-6 11 -5 5Z"
    fill="#bb4829"
    stroke="#cf602e"
    stroke-width="1.2"
  />
{/snippet}
{#snippet pepperPlug()}
  <path
    d="M-8 -10 Q-3 -13 7 -10 L6 -6 Q6 -2 2 0 L0 4 Q-5 1 -5 -3Z"
    fill="#f8d282"
    stroke="#c3914e"
    stroke-width="1.15"
  />
  {#each [[-5, -7], [-2, -4], [3, -5], [-1, 0], [6, -8]] as s (s)}<ellipse
      cx={s[0]}
      cy={s[1]}
      rx="1.9"
      ry="1.2"
      fill="#fff1bb"
      stroke="#c8a05a"
      stroke-width=".6"
    />{/each}
  {@render bonnetCap()}
{/snippet}

<!-- Empty food-prep gloves: folded cuffs and open mouths, not hands holding a knife. -->
{#snippet gloves()}
  {#each [-1, 1] as side (side)}
    <g
      transform="translate({side * 10} {side * 3}) rotate({side *
        16}) scale({side * 0.9} .9)"
    >
      <path
        d="M-8 9 Q-10 2 -10 -3 L-12 -11 Q-12.5 -15 -10 -15 L-7 -8 L-9 -21 Q-9 -24 -6.5 -23 L-3 -10 L-4 -25 Q-4 -28 -1.5 -27 L1 -11 L2 -24 Q3 -26 4.7 -24 L5 -10 L8 -20 Q10 -22 11 -19 L9 -5 L15 -11 Q18 -12 17 -8 Q14 -2 10 3 L7 10 L9 16 Q2 19 -9 16Z"
        fill="#a4d8d1"
        stroke="#437f80"
        stroke-width="1.5"
      />
      <path
        d="M-10 15 Q-2 11 9 14 L9 17 Q0 20 -10 17Z"
        fill="#659d9c"
        stroke="#4b8284"
        stroke-width="1.2"
      />
      <path
        d="M-5 0 q4 1 4 6 m4 -9 -1 5"
        fill="none"
        stroke="#78b9b3"
        stroke-width="1.2"
      />
    </g>
  {/each}
{/snippet}
{#snippet carrotRibbon(i: number, wilt = 0)}
  <g transform="scale({i % 2 ? -1 : 1} {1 - 0.3 * wilt})" stroke-width=".95">
    <path
      d="M-19 0 Q-12 -7 -5 -2 Q0 2 5 -.8 Q10 -5 15 -3 L19 -1 Q13 -3 8 1.7 Q2 6 -5 2 Q-13 -2 -17 3Z"
      fill={i % 3 ? "#ed913e" : "#f1a94d"}
      stroke="#b66d32"
    />
    <path d="M-14 -.7 q4 -2 8 -.5 m14 1 4 -1.6" fill="none" stroke="#ffd18b" />
  </g>
{/snippet}
