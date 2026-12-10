<svelte:options namespace="svg" />

<script module lang="ts">
  import { board } from "./ZucchiniKitchen.svelte";
  import { flour } from "./PierogiFood.svelte";
  export { counter };
</script>

{#snippet counter()}
  <g transform="translate(160 109) scale(1.09 1.49) translate(-160 -119)"
    >{@render board()}</g
  >
  <g opacity=".77">{@render flour()}</g>
  <g fill="none" stroke="#c3996f" stroke-width="1.3"
    ><path
      d="M53 109 q16 -3 38 -2 t35 -1 m-62 29 q21 -2 41 1 t65 -1 m-7 -50 q22 -3 38 0 t39 0 M126 157 q28 -2 43 0"
    /></g
  >
{/snippet}
