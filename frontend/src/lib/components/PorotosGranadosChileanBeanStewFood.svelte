<svelte:options namespace="svg" />

<script module lang="ts">
  import { pulp } from "./RoastedPumpkinWithFetaFood.svelte";
  export {
    squash,
    half,
    seeds,
    bananaPepper,
    pepperBit,
    basil,
    basilBit,
    kernel,
  };
  // Long solid neck on the left; only the round blossom end has a seed cavity.
  export const contour =
    "M-63 -10 Q-65 -17 -53 -19 C-34 -21 -16 -12 1 -18 C13 -22 18 -33 36 -32 C56 -33 67 -19 68 -1 C70 18 58 31 39 33 C22 35 13 27 3 21 C-13 12 -33 18 -52 17 Q-65 17 -63 6Z";
</script>

{#snippet squash(peeled: boolean)}
  <path
    d={contour}
    fill={peeled ? "#f7a43a" : "#d7ad77"}
    stroke={peeled ? "#b66a2c" : "#977044"}
  />
  <path
    d="M-54 -12 C-31 -15 -15 -5 5 -14 C16 -18 25 -27 40 -26 M-52 10 Q-19 6 -1 13 Q24 32 41 26 Q56 24 61 12"
    stroke={peeled ? "#ffcd61" : "#e9cc9d"}
    fill="none"
    stroke-width="3"
  />
  <path
    d="M-61 -6 q6 5 1 13 M26 20 q13 6 24 -3"
    fill="none"
    stroke={peeled ? "#df882b" : "#b68c60"}
    stroke-width="1.7"
  />
  {#if !peeled}<path
      d="M-63 -6 l-7 -3 -3 4 9 10 4 -1Z"
      fill="#9d8863"
      stroke="#76674c"
      stroke-width="1.4"
    />{/if}
{/snippet}
{#snippet half()}
  <path d={contour} fill="#f9b251" stroke="#c77832" stroke-width="2.5" />
  <path
    d="M-55 -13 Q-33 -16 -10 -12 M-54 9 Q-24 5 -5 10 M21 22 Q43 37 59 12"
    stroke="#ffcf77"
    stroke-width="2.6"
    fill="none"
  />
  <path
    d="M14 6 C9 -2 23 -19 37 -20 C53 -23 61 -12 60 0 Q59 16 42 21 Q27 25 14 6Z"
    fill="#df882f"
    stroke="#d38736"
    stroke-width="1.7"
  />
  <path
    d="M18 7 Q32 27 49 14"
    fill="none"
    stroke="#ffcc6a"
    stroke-width="2.4"
  />
{/snippet}
{#snippet seeds()}<g transform="scale(.86 .8)">{@render pulp()}</g>{/snippet}

{#snippet bananaPepper()}
  <path
    d="M-38 -5 C-39 -13 -25 -18 -13 -12 Q9 -4 23 -4 Q38 -4 48 -14 C44 -1 30 9 11 11 Q-9 13 -28 9 Q-39 6 -38 -5Z"
    fill="#e6d15c"
    stroke="#9f9445"
  />
  <path
    d="M-26 -8 Q-12 -11 1 -5 Q18 2 32 -2"
    fill="none"
    stroke="#fff19b"
    stroke-width="3"
  />
  <path
    d="M-38 -1 Q-42 -6 -37 -11 Q-44 -13 -46 -21 l5 -2 Q-39 -16 -32 -13 l7 1 -6 3 1 4 -5 -1Z"
    fill="#6d883d"
    stroke="#596e36"
    stroke-width="1.3"
  />
{/snippet}
{#snippet pepperBit(i: number)}
  <path
    d={i % 2
      ? "M-5 -2 Q-1 1 4 -3 L5 -.5 Q1 5 -4 3Z"
      : "M-4 -3 L4 -2 L4 2 L-2 3 L-4 1Z"}
    fill={i % 2 ? "#dfcc48" : "#f1da63"}
    stroke="#887d34"
    stroke-width="1.2"
  />
  <path
    d={i % 2 ? "M-3 -1 Q0 1 3 -1" : "M-2 -1 L2 -.5"}
    fill="none"
    stroke="#fff4a8"
    stroke-width="1.4"
  />
{/snippet}
{#snippet basil()}
  {#each [-14, 3, 17] as a (a)}
    <g transform="rotate({a})">
      <path
        d="M-40 1 Q-30 -2 -23 -11 Q-9 -21 10 -16 Q23 -14 38 -1 Q25 13 8 16 Q-12 21 -27 9Z"
        fill={a === 17 ? "#65984b" : "#4b8046"}
        stroke="#3b6338"
        stroke-width="1.6"
      />
      <path
        d="M-34 2 Q-4 -3 32 -1 M-17 0 l9 -10 M-5 0 l8 10 M6 -1 l9 -9 M19 -1 l5 5"
        fill="none"
        stroke="#abcc85"
        stroke-width="1.3"
      />
    </g>
  {/each}
{/snippet}
{#snippet basilBit(i: number)}
  <path
    d={i % 2
      ? "M-3.5 0 l2 -2.7 2.2 .9 2.6 -.8 -.5 3.5 -4 1Z"
      : "M-3 -2 l3 .8 2.8 -1.2 -1 4 -3.2 1 -2.5 -2Z"}
    fill={i % 2 ? "#588b49" : "#427642"}
    stroke="#3e6735"
    stroke-width=".7"
  />
{/snippet}
{#snippet kernel(i: number)}
  <path
    d="M-3.3 -2.2 Q-3.3 -3.4 0 -3.4 Q3.3 -3.4 3.6 -1.8 L3.2 1.8 Q.5 4.8 -2.8 2.2Z"
    fill={i % 3 === 0 ? "#ffe285" : "#f6c64e"}
    stroke="#b48935"
    stroke-width=".85"
  />
  <path
    d="M-1.6 -1.7 l2.6 -.2"
    fill="none"
    stroke="#ffebab"
    stroke-width=".95"
  />
{/snippet}
