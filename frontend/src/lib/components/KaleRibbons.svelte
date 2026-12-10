<svelte:options namespace="svg" />

<script module lang="ts">
  export { strip };
  const ribbons = [
    "M-14 3 Q-12 -1 -9 -.5 Q-7 1 -5 -1 L-3 -3 Q-1 -5 2 -2 Q4 .5 7 -3 Q9 -6 13 -5 L15 -4 L12 -1 Q10 -2 8 1 Q5 5 1 2 Q-1 0 -3 2 Q-5 5 -9 3 Q-11 2 -12 6Z",
    "M-13 0 Q-8 -5 -4 -2 Q-1 0 2 -1 Q6 -4 10 -2 Q12 -.6 15 -2 L13 1 Q11 3 8 1 Q6 0 4 2 Q0 5 -4 2 Q-7 0 -10 3Z",
    "M-13 -2 Q-10 -5 -6 -2 L-2 2 Q0 3 3 .3 Q5 -2 8 -1 L14 -3 L15 -.5 L10 2 Q7 .5 5 3 Q1 8 -4 4 L-8 0 Q-10 -1 -12 1Z",
  ];
</script>

{#snippet strip(i: number, wilt: number, dressed: number)}
  <path
    d={ribbons[i % 3]}
    fill={`hsl(${117 - 9 * wilt} ${36 - 9 * wilt}% ${37 - 9 * wilt + 3 * (i % 4) + 7 * dressed}%)`}
    stroke={`hsl(117 25% ${24 - 4 * wilt + 10 * dressed}%)`}
    stroke-width="1"
  />
  {#if i % 3 === 0}<path
      d="M-10 1.3q2 -2 5 -1.5l4 -2q2 -.8 4 1"
      stroke="#9ab27b"
      stroke-width="1.15"
      opacity={0.88 - 0.36 * wilt}
      fill="none"
    />{/if}
  {#if dressed > 0}<path
      d={i % 3 === 2 ? "M-9 -2.1q2 -1 5 2l2 2.2" : "M1 .5q2 1.5 4 -.6l3 -2"}
      fill="none"
      stroke="#e9e3b8"
      stroke-width={1.1 + 0.65 * dressed}
      opacity={dressed * 0.88}
    />{/if}
{/snippet}
