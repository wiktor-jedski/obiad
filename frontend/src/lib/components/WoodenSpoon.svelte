<svelte:options namespace="svg" />

<script lang="ts">
  let { x, y, angle }: { x: number; y: number; angle: number } = $props();
</script>

<g transform="translate({x} {y}) rotate({angle})" stroke-width="2.4">
  <path d="M-3 -10 L-3 -65 Q-3 -70 1 -70 Q5 -70 5 -65 L3 -10Z" fill="#b77c48" />
  <path
    d="M-3 -16 C-12 -16 -13 1 -7 4 Q0 8 7 3 C12 -3 9 -15 3 -17Z"
    fill="#c69359"
  />
  <path
    d="M-6 0 Q-8 -7 -3 -10"
    fill="none"
    stroke="#98603c"
    stroke-width="1.5"
  />
</g>
