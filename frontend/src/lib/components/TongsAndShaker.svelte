<svelte:options namespace="svg" />

<script module lang="ts">
  export { tongs };
  /** Salt or pepper shaker moving over x, with its holes at about y=63. */
  export { shaker };
</script>

{#snippet tongs(open: number)}
  <!-- The scalloped jaws meet the near edge of the food; the hinge stays together. -->
  <g fill="none" stroke-linecap="round">
    <path
      d="M{-5 - open * 7} -1 Q10 -20 38 -52 Q43 -59 47 -54 Q51 -50 44 -42 L{6 +
        open * 8} 1"
      stroke="#435052"
      stroke-width="6.3"
    />
    <path
      d="M{-5 - open * 7} -1 Q10 -20 38 -52 Q43 -59 47 -54 Q51 -50 44 -42 L{6 +
        open * 8} 1"
      stroke="#afbfbd"
      stroke-width="3.4"
    />
  </g>
  {#each [-1, 1] as s (s)}<path
      d="M-4 -1 q3 -4 7 -4 l2 6 -4 5 -4 -1Z"
      transform="translate({s * (6 + open * 7)} 0) rotate(29)"
      fill="#667875"
      stroke-width="1"
    />{/each}
{/snippet}

{#snippet shaker(x: number, pepper: boolean, t: number)}
  <g
    transform="translate({x + 5 * Math.sin(t * 7 * Math.PI)} {58 +
      3 * Math.sin(t * 9 * Math.PI)}) rotate({-14 +
      8 * Math.sin(t * 6 * Math.PI)})"
  >
    <rect
      x="-9"
      y="-24"
      width="19"
      height="25"
      rx="4"
      fill={pepper ? "#957050" : "#ede7d3"}
    /><path d="M-10 -2 h21 v7 q-10 4 -21 0Z" fill="#9caaa6" /><path
      d="M-5 4 h1 m5 0 h1"
      stroke="#535b57"
      stroke-width="1.4"
    />
  </g>
{/snippet}
