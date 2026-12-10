<svelte:options namespace="svg" />

<script module lang="ts">
  export { mallet, masher };
</script>

<!-- The serrated striking face from KatsuCoating, with the teeth at the origin. -->
{#snippet mallet()}
  <path d="M-4 -20 L32 -62 q5 -6 11 -1 q3 4 -1 9 L9 -13Z" fill="#b0865e" />
  <path d="M-21 -23 l29 -5 15 11 -3 17 -31 5 -13 -10Z" fill="#9ca8a7" />
  <path d="M-12 -9 L19 -15 L20 0 -11 5Z" fill="#c6ceca" />
  <path
    d="M-10 4 l4 -3 3 2 4 -3 3 2 4 -3 4 2"
    fill="none"
    stroke="#697573"
    stroke-width="1.5"
  />
{/snippet}

<!-- The perforated masher from PierogiFilling, centred on its foot. -->
{#snippet masher()}
  <path d="M-4 -46 Q0 -50 4 -46 L4 -16 L-4 -16Z" fill="#a9764a" />
  <path
    d="M0 -16 V-13 M0 -13 Q-15 -13 -17 0 M0 -13 Q15 -13 17 0"
    fill="none"
    stroke="#77888b"
    stroke-width="3"
  />
  <ellipse rx="18" ry="4.7" fill="#b7c4c2" />
  <path
    d="M-10 -2 l3 4 m4 -5 3 6 m4 -5 3 4"
    fill="none"
    stroke="#677778"
    stroke-width="1.5"
  />
{/snippet}
