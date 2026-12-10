<svelte:options namespace="svg" />

<script module lang="ts">
  import { tomato } from "./RatatouilleFood.svelte";
  export { liver, tissue, cherry, cutFace, tomatoHalf };
  // The big lobe sits to the left of the central notch; this is also the probe site.
  const outline =
    "M-38 -1 C-39 -12 -32 -23 -21 -24 C-10 -25 -3 -20 2 -12 Q4 -8 7 -14 C13 -22 25 -17 32 -10 C42 -1 39 5 31 8 C21 11 16 22 8 19 Q0 16 -1 8 Q-1 5 -4 10 C-10 20 -24 23 -31 17 Q-39 11 -38 -1Z";
</script>

{#snippet liver(cooked: number, wet = 0)}
  <path
    d={outline}
    fill="hsl({348 + 37 * cooked} {43 - 10 * cooked}% {37 - 2 * cooked}%)"
    stroke="hsl({346 + 37 * cooked} 31% 25%)"
    stroke-width="1.8"
  />
  <path
    d="M-36 3 C-32 15 -21 19 -11 13 Q-3 7 0 -3 Q-2 12 -9 16 C-22 26 -38 18 -36 3Z M4 0 Q10 13 20 9 Q30 4 36 -1 Q36 4 30 7 Q22 10 17 16 Q8 25 3 12Z"
    fill="#462730"
    opacity=".37"
    stroke="none"
  />
  <path
    d="M-31 -6 Q-26 -21 -14 -18 M11 -12 Q17 -15 24 -9"
    fill="none"
    stroke="hsl({350 + 32 * cooked} {45 - 12 * cooked}% {62 - 6 * cooked}%)"
    stroke-width={2.2 - 0.8 * cooked}
    opacity={0.88 - 0.53 * cooked}
  />
  <path
    d="M-33 -3 q4 -4 7 -2 l-4 3Z M-21 -12 q4 -3 8 -1 l-7 3Z M17 0 q5 -2 9 -1 l-6 3Z"
    fill="#f2bdbe"
    stroke="none"
    opacity={wet * 0.9}
  />
  <g stroke="none" fill="#583725" opacity={cooked}>
    <path
      d="M-29 -6 q5 -6 11 -5 l-1 3 -6 2 -2 3Z M-19 6 l3 -2 3 1 -2 3 -4 1Z M9 -3 q4 -4 8 -2 l-3 3 -4 1Z M18 7 l7 -5 3 1 -6 5Z"
    />
    <path
      d="m-31 6 3 -1 1 2 -3 1Z m17 -24 4 1 -1 2 -4 -1Z m28 21 3 -2 1 2 -3 2Z"
      fill="#dab287"
    />
  </g>
{/snippet}

{#snippet tissue()}
  <path
    d="M-28 -8 Q-20 -9 -12 -14 Q-7 -18 -3 -13 Q2 -12 7 -17 Q13 -20 16 -16 L23 -10 Q13 -12 9 -5 Q6 -2 2 -3 Q-5 -6 -11 -3 Q-21 0 -28 -8Z"
    fill="#dbb9ad"
    stroke="#b68a84"
    stroke-width="1.3"
  />
  <path
    d="M-24 -7 Q-15 -4 -8 -9 Q-3 -12 3 -8 L18 -13 M-8 -9 l-3 -4 M3 -8 l4 -6"
    stroke="#aa777f"
    fill="none"
    stroke-width="2"
  />
  <path
    d="M-20 -8 q5 1 9 -2 M3 -11 l6 -4"
    stroke="#f6e1d0"
    fill="none"
    stroke-width="1.35"
  />
{/snippet}

{#snippet cherry()}
  <g transform="scale(.5 .63)">{@render tomato(0)}</g>
  <path
    d="M-3 -10 q2 -3 5 -1 l-2 2Z"
    fill="#959158"
    stroke="#88683c"
    stroke-width=".65"
  />
{/snippet}

{#snippet cutFace(open: number, side: number)}
  {#if open > 0}
    <g transform="scale({side * open} 1)">
      <ellipse
        rx="7.8"
        ry="12.7"
        fill="#f19666"
        stroke="#af4934"
        stroke-width="1.2"
      />
      <path
        d="M-.6 -9.7 Q-7 -9 -5 0 Q-3.1 3 -1 -.2Z M1.4 1.5 Q2 -3.4 5 -3 Q8 5 2 9.1 Q-.1 10 1.4 1.5Z"
        fill="#c75838"
        stroke="none"
      />
      <path
        d="M-3.3 -6 l-.5 2 m.7 2 -.5 1.5 M3.8 1.4 l-.5 1.6 m.4 2 -1 1.6"
        stroke="#ffcf80"
        fill="none"
        stroke-width="1.35"
      />
    </g>
  {/if}
{/snippet}

{#snippet tomatoHalf()}
  <path
    d="M-1 -12 C7 -14 15 -9 15 0 C15 9 10 15 -1 13 Q-5 0 -1 -12Z"
    fill="#ca503b"
    stroke="#9f4935"
    stroke-width="1.2"
  />
  {@render cutFace(1, 1)}
{/snippet}
