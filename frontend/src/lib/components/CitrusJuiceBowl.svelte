<svelte:options namespace="svg" />

<script module lang="ts">
  import { bowl } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";

  export { citrusBowl, curls };
  const curls = sites(28);
</script>

{#snippet citrusBowl(juice: number)}
  {@render bowl()}
  {#if juice > 0}
    <ellipse
      cy={5 - 5 * juice}
      rx={61 * Math.sqrt(juice)}
      ry={13 * Math.sqrt(juice)}
      fill="#efdf95"
      stroke="#c6b56f"
      stroke-width="1"
    />
    <path
      d="M-48 -2q8 -3 15 -3 m44 12q11 0 17 -2"
      fill="none"
      opacity={juice}
      stroke="#fff0bb"
      stroke-width="1.7"
    />
  {/if}
{/snippet}
