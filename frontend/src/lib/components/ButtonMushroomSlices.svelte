<svelte:options namespace="svg" />

<script module lang="ts">
  /** Sliced button mushroom, centered on its exposed cap and stem. */
  export { mushroom };
  /** Cross-section of a button mushroom with its stem base at the local origin. */
  export { section as mushroomSection };
</script>

{#snippet mushroom()}
  <path
    d="M-13 1 C-13 -5 -7 -11 0 -11 S13 -6 13 1 Q10 5 4 2 L5 9 Q1 12 -5 9 L-3 2 Q-9 5 -13 1Z"
    fill="#edd0a8"
  />
  <path
    d="M-12 -1 Q0 -6 12 -1 M-9 1 L-6 -1 M7 -1 L10 1"
    fill="none"
    stroke="#965d3b"
    stroke-width="1.7"
  />
{/snippet}

{#snippet section()}
  <path
    d="M-23 -21 C-22 -33 -11 -42 1 -42 C14 -42 24 -32 25 -20 Q23 -15 8 -17 L11 -4 Q8 0 -1 0 Q-10 0 -10 -4 L-7 -17 Q-20 -14 -23 -21Z"
    fill="#fbecd4"
  />
  <path
    d="M-23 -21 C-20 -34 -9 -42 2 -41 Q18 -41 24 -23"
    fill="none"
    stroke="#bb936d"
    stroke-width="2.8"
  />
  <path
    d="M-20 -22 Q-13 -25 -7 -22 L-7 -17 Q-16 -15 -20 -22Z M9 -22 Q16 -26 22 -22 Q19 -17 8 -17Z"
    fill="#8b6555"
    stroke-width="1.1"
  />
  <path
    d="M-2 -14 L-3 -4 M-14 -22 l1 4 M16 -22 l-2 4"
    fill="none"
    stroke="#c6a581"
    stroke-width="1.2"
  />
{/snippet}
