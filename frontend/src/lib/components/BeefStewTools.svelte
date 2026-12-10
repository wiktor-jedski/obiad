<svelte:options namespace="svg" />

<script module lang="ts">
  export { peeler, slotted };
</script>

<!-- Falafel pita's Y-peeler, with the cutting bar at the origin. -->
{#snippet peeler()}
  <path
    d="M-5 5 L-5 -9 Q-5 -13 -1 -15 L6 -15 Q10 -12 10 -6 L10 3"
    fill="none"
    stroke="#7c8988"
    stroke-width="2.7"
  />
  <path
    d="M-6 2 h16 v3 h-16Z"
    fill="#d5ded8"
    stroke="#627370"
    stroke-width=".95"
  />
  <rect
    x="-.5"
    y="-35"
    width="7"
    height="22"
    rx="3.2"
    fill="#bc8763"
    stroke="#785e46"
    stroke-width="1.1"
  />
{/snippet}

<!-- Pierogi boiling's slotted spoon, centered on the draining bowl. -->
{#snippet slotted()}
  <path d="M6 -5 L56 -59 Q60 -64 64 -60 Q68 -57 63 -52 L13 1Z" fill="#9cacae" />
  <ellipse rx="22" ry="10" transform="rotate(-10)" fill="#d5ded8" />
  <path
    d="M-14 -1 l4 -3 m0 8 12 -9 m-2 10 11 -8"
    stroke="#819495"
    fill="none"
    stroke-width="2.3"
  />
{/snippet}
