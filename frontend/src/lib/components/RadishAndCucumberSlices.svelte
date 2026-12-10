<svelte:options namespace="svg" />

<script module lang="ts">
  import { disc } from "./FalafelPitaFood.svelte";
  export { radishSlice, cucumberSlice };
</script>

{#snippet radishSlice()}
  <ellipse
    rx="12.4"
    ry="12.8"
    fill="#d54d65"
    stroke="#9f4058"
    stroke-width="1.25"
  />
  <ellipse
    cx=".5"
    cy="-.6"
    rx="10.8"
    ry="11.2"
    fill="#fff5dd"
    stroke="#ea9ca3"
    stroke-width=".8"
  />
  <path
    d="M-7 -4 q2 -4 5 -4 m6 14 2 -2"
    fill="none"
    stroke="#eed8c1"
    stroke-width="1.05"
  />
{/snippet}

{#snippet cucumberSlice()}
  <ellipse
    rx="14.6"
    ry="15.4"
    fill="#51844d"
    stroke="#3e6d44"
    stroke-width="1.15"
  />
  {@render disc(false)}
{/snippet}
