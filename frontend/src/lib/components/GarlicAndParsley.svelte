<svelte:options namespace="svg" />

<script module lang="ts">
  import { spoon } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { piece } from "./ChickenBasquaiseFood.svelte";
  import { garnish as parsley } from "./PotatoSaladFood.svelte";

  export { sliver, spoonful };
  export const herbs = sites(30);
  export const herbX = (i: number) => herbs[i].x * 10;
  export const herbY = (i: number) => herbs[i].y * 4.3 - herbs[i].x * 2.7;
</script>

{#snippet sliver(gold: number)}
  <g transform="rotate(84) scale(2.03 1.14)">
    {@render piece("garlic", 0)}
    {#if gold > 0}<g opacity={gold}
        ><path
          d="M-7 0 Q-6 -4 -1 -4 Q5 -5 7 -1 Q7 3 0 4 Q-6 4 -7 0Z"
          fill="#f3d48f"
          stroke="#99652e"
          stroke-width="1.4"
        /><path
          d="M-3 0q2 -2 5 -1"
          fill="none"
          stroke="#c79850"
          stroke-width=".85"
        /></g
      >{/if}
  </g>
{/snippet}

{#snippet spoonful(amount: number)}
  {@render spoon()}
  {#each herbs as h (h.i)}{#if h.i < amount * herbs.length}<g
        transform="translate({herbX(h.i)} {herbY(
          h.i,
        )}) rotate({h.angle}) scale(.50)">{@render parsley(1)}</g
      >{/if}{/each}
{/snippet}
