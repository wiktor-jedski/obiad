<svelte:options namespace="svg" />

<script module lang="ts">
  /** Kitchen timer at (46, 42), with a recipe-specific duration and elapsed fraction. */
  export { timer };
</script>

{#snippet timer(label: string, elapsed: number)}
  <g transform="translate(46 42)">
    <rect x="-5" y="-27" width="10" height="7" rx="2" fill="#bc9776" />
    <circle r="21" fill="#d8c5a3" />
    <circle r="16.5" fill="#f6ecd2" stroke="#9d9076" stroke-width="1.4" />
    <path
      d="M0 -14 v2 M14 0 h-2 M0 14 v-2 M-14 0 h2"
      fill="none"
      stroke="#95806b"
      stroke-width="1.5"
    />
    <path
      d="M0 1 v-11"
      transform="rotate({elapsed * 270})"
      stroke="#b65d43"
      stroke-width="2.4"
    />
    <circle r="2" fill="#785645" stroke="none" />
    <text
      y="38"
      text-anchor="middle"
      fill="#eadcc1"
      stroke="none"
      font-size="12"
      font-family="sans-serif"
      font-weight="600">{label}</text
    >
  </g>
{/snippet}
