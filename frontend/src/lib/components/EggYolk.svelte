<svelte:options namespace="svg" />

<script module lang="ts">
  /** Separated egg yolk with a domed surface, centered at (x, y). */
  export { yolk };
</script>

{#snippet yolk(x: number, y: number, r: number)}
  {#if r > 0.01}
    <g transform="translate({x} {y}) scale({r})">
      <ellipse
        rx="8.5"
        ry="6.4"
        fill="#edaa37"
        stroke="#bb7e33"
        stroke-width="1.2"
      />
      <path
        d="M-5 -2q1 -2 4 -2"
        fill="none"
        stroke="#ffdf8d"
        stroke-width="2.3"
      />
    </g>
  {/if}
{/snippet}
