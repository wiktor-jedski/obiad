<svelte:options namespace="svg" />

<script module lang="ts">
  export { spatula };
</script>

{#snippet spatula()}
  <!-- Wide slotted blade, narrow bent steel neck and a riveted handle. -->
  <path d="M3 -7 L15 -21 L42 -43 L46 -38 L22 -15 L13 -2Z" fill="#c0d1ce" />
  <path
    d="M-23 5 L-7 -14 Q-4 -17 0 -16 L14 -10 Q17 -8 13 -3 L-2 13 Q-5 15 -9 13 L-22 9Z"
    fill="#c6d4d1"
  />
  <path
    d="M-15 5 l11 -13 M-10 7 l11 -13 M-5 9 l11 -13"
    fill="none"
    stroke="#667778"
    stroke-width="2.7"
  />
  <path
    d="M38 -43 L59 -65 Q64 -70 69 -64 Q71 -61 68 -58 L46 -34 Q43 -32 40 -36Z"
    fill="#a76f48"
  />
  <circle cx="61" cy="-58" r="2" fill="#efd2a4" stroke-width="1" />
{/snippet}
