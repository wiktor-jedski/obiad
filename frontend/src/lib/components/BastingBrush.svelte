<svelte:options namespace="svg" />

<script module lang="ts">
  export { brushHead };
</script>

{#snippet brushHead()}
  <path
    d="M-7 -16 L3 -59 Q4 -66 10 -65 Q16 -64 14 -57 L4 -13Z"
    fill="#bb8b5b"
    stroke="#765139"
  />
  <path d="M-10 -19 L7 -15 L9 -7 L-12 -10Z" fill="#adc0be" stroke="#5d7170" />
  <path
    d="M-12 -11 L9 -7 L9 5 L5 7 L4 3 L1 7 L-2 5 L-5 6 L-10 4 L-13 4Z"
    fill="#dec384"
    stroke="#997848"
  />
  <path
    d="M-8 -8 l0 10 M-3 -7 l0 11 M3 -5 l-1 9"
    fill="none"
    stroke="#b99557"
    stroke-width="1.3"
  />
{/snippet}
