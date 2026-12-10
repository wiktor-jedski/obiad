<svelte:options namespace="svg" />

<script module lang="ts">
  import { strip } from "./BeefStroganoffFood.svelte";
  import { crown } from "./BroccoliCreamSoupFood.svelte";
  import { bowl as mediumBowl, mix } from "./ZucchiniKitchen.svelte";
  import { bowl as smallBowl } from "./KitchenWok.svelte";
  import { sites } from "./MejadraKitchen.svelte";

  // Twelve strips in three staggered rows leave room for searing without moving them.
  export const beef = [
    [-49, -11, -6],
    [-17, -13, 1],
    [16, -13, -5],
    [49, -10, 5],
    [-63, 1, 1],
    [-28, -0.5, -4],
    [7, 0, 6],
    [44, 1, -7],
    [-48, 12, -2],
    [-16, 12, 5],
    [16, 12, -4],
    [49, 11, -4],
  ];
  export const greens = [
    [-52, -3, -30],
    [-25, -10, 12],
    [13, -9, -11],
    [51, -5, 24],
    [-19, 10, -16],
    [31, 8, 18],
  ];
  export const crumbs = sites(24);
  export const soy = "#593927",
    sherry = "#c69250",
    oyster = "#51301f",
    stock = "#d7b573",
    sauce = "#80502e",
    slurry = "#e5e3d2",
    water = "#b3d2d2";
  export { sirloin, broccoli, marinadeDish, sauceDish, slurryDish, chip };
</script>

{#snippet sirloin(cooked: number, glazed: number)}
  {@render strip(cooked)}
  {#if glazed > 0}
    <g opacity={glazed}>
      <path
        d="M-14 -.6 Q-9 -4 -3 -3 Q3 -1.7 12 -3 L14 -1 Q10 2.5 2 2.8 Q-6 4 -12 3Z"
        fill={cooked > 0.55 ? "#d29866" : "#754025"}
        stroke="none"
        opacity=".8"
      />
      <path
        d="M-9 .7 q4 .7 8 -.4 m7 -.9 3.4 -.8"
        stroke={cooked > 0.55 ? "#f3c593" : "#e8b786"}
        stroke-width="1.45"
        fill="none"
      />
    </g>
  {/if}
{/snippet}

{#snippet broccoli(cooked: number, glazed = 0)}
  {@render crown(cooked)}
  {#if glazed > 0}<g opacity={glazed}>
      <path
        d="M-13 -6 q3 2 5 .4 q3 2.4 6 1.5 M4 -4.5 q4 1.3 7 -1.4 M-2 2.2 q3 .6 5 -1.4"
        fill="none"
        stroke="#866033"
        stroke-width="2.7"
      />
      <path
        d="M-12 -7 l3.6 .8 M5 -6 l3 -.4"
        fill="none"
        stroke="#e3c587"
        stroke-width="1.25"
      />
    </g>{/if}
{/snippet}

{#snippet chip(i: number)}
  <path
    d="m-2.6 -.8 2 -1.6 3.2 1.2 -.5 2.1 -3.2 .6Z"
    transform="rotate({i * 37})"
    fill={i % 3 ? "#ead6a1" : "#d7c08b"}
    stroke="#aa8c63"
    stroke-width=".65"
  />
{/snippet}

{#snippet marinadeDish(amount: number)}
  {@render mediumBowl()}
  {#if amount > 0}<ellipse
      rx={56 * Math.sqrt(amount)}
      ry={10.8 * Math.sqrt(amount)}
      fill="#845c40"
      stroke="#69452f"
      stroke-width="1.2"
    />{/if}
{/snippet}

{#snippet sauceDish(amount: number, mixed = 1)}
  <g transform="scale(1.65 1.78)"
    >{@render smallBowl(mixed > 0.5 ? sauce : oyster, amount)}</g
  >
{/snippet}

{#snippet slurryDish(amount: number, mixed = 1)}
  <g transform="scale(.60 .64)">
    {@render mediumBowl()}
    {#if amount > 0}<ellipse
        rx={56 * Math.sqrt(amount)}
        ry={11.8 * Math.sqrt(amount)}
        fill={`rgb(${mix(176, 229, mixed)} ${mix(209, 227, mixed)} ${mix(210, 210, mixed)})`}
        stroke="none"
      />{/if}
  </g>
{/snippet}
