<svelte:options namespace="svg" />

<script module lang="ts">
  export { shred };
</script>

{#snippet shred(k: number, i: number, dressed = 0)}
  {@const base =
    k === 2
      ? `hsl(339 52% ${32 + 22 * dressed + (i % 4) * 2}%)`
      : `hsl(27 84% ${51 + 16 * dressed + (i % 3) * 3}%)`}
  <path
    d={i % 2 ? "M-10 2 Q-5 3 -1 -1 Q4 -4 10 -3" : "M-9 -2 Q-5 -3 1 0 Q5 3 10 1"}
    fill="none"
    stroke={base}
    stroke-width="3.4"
  />
  <path
    d={i % 2 ? "M-8 1.5 Q-4 2 -1 -1" : "M-8 -2 Q-4 -3 .4 -.2"}
    fill="none"
    stroke={k === 2 ? "#da7c98" : "#ffd09a"}
    stroke-width=".9"
  />
{/snippet}
