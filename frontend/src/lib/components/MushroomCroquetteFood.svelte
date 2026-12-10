<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import { mushroom } from "./ButtonMushroomSlices.svelte";
  import { chopped } from "./ChickenCouscousFood.svelte";
  import { bite } from "./StuffedPepperFood.svelte";
  const morsels = sites(39),
    crumbs = sites(72);
  /** Boiled egg and pieces keep the cooked yolk distinct from its white. */
  export { egg, eggBit, mushroomFace, filling };
  /** The same rolled crêpe receives egg, breadcrumbs and then an all-around fried crust. */
  export { roll, crumbLayer };
  export { whiteWhisk };
</script>

{#snippet whiteWhisk()}
  <g class="croquette-whisk"><BalloonWhisk /></g>
{/snippet}

{#snippet egg(shell: boolean)}
  <path
    d="M-15 3 Q-15 -9 -6 -20 Q0 -27 7 -19 Q15 -8 16 4 Q17 17 7 21 Q-4 26 -12 17 Q-16 12 -15 3Z"
    fill={shell ? "#d8a57c" : "#f9f2d9"}
    stroke={shell ? "#926b50" : "#a9a290"}
    stroke-width="1.7"
  />
  <path
    d="M-10 -2 Q-10 -9 -5 -14"
    fill="none"
    stroke={shell ? "#f4cba3" : "#fffdf2"}
    stroke-width="2.5"
  />
{/snippet}
{#snippet eggBit(i: number)}
  <path
    d="M-5 -2 L-2 -5 L4 -3 L6 1 L2 5 L-5 3Z"
    fill="#faf2d9"
    stroke="#b6a987"
    stroke-width="1"
  />
  {#if i % 3 !== 1}<path
      d="M-2 -2 L2 -3 L4 1 L1 3 L-3 1Z"
      fill="#e9b33f"
      stroke="none"
    />{/if}
{/snippet}
{#snippet mushroomFace(brown: number)}
  {@render mushroom()}
  <path
    d="M-11 -2 Q-6 -12 3 -9 Q10 -7 11 0 Q7 -3 2 -3 Q-6 -4 -11 -2Z"
    fill="#a96e46"
    opacity={brown}
    stroke="none"
  />
  <path
    d="M-2 2 l1 5 4 1"
    stroke="#bd936d"
    stroke-width="1.4"
    fill="none"
    opacity={brown}
  />
{/snippet}
{#snippet filling()}
  <path
    d="M-36 3 Q-40 -3 -32 -6 Q-25 -14 -16 -10 Q-6 -15 1 -11 Q12 -15 19 -10 Q35 -12 36 -4 Q43 3 35 6 Q17 13 -4 9 Q-27 13 -36 3Z"
    fill="#b79b70"
    stroke="#89724f"
  />
  {#each morsels as m (m.i)}<g
      transform="translate({31 * m.x} {8 * m.y -
        1}) rotate({m.angle}) scale({m.i % 4 === 0 ? 0.37 : 0.64})"
    >
      {#if m.i % 4 === 0}{@render mushroomFace(
          1,
        )}{:else if m.i % 4 === 1}{@render eggBit(
          m.i,
        )}{:else if m.i % 4 === 2}{@render chopped()}{:else}{@render bite(
          "cheese",
        )}{/if}
    </g>{/each}
{/snippet}
{#snippet crumbLayer(amount: number, brown = 0)}
  {#each crumbs as c (c.i)}{#if (c.i + 0.5) / crumbs.length <= amount}<path
        d="M-1.6 -.8 l2.2 -.8 1.4 1.1 -2.1 1.2Z"
        transform="translate({c.x * 38} {c.y * 14}) rotate({c.angle * 2})"
        fill={`hsl(${41 - 12 * brown} ${48 + 13 * brown}% ${65 + (c.i % 4) * 5 - 19 * brown}%)`}
        stroke="#ab7b45"
        stroke-width=".45"
      />{/if}{/each}
{/snippet}
{#snippet roll(wet = 0, coated = 0, brown = 0, turn = 0)}
  <path
    d="M-40 -8 Q-39 -14 -31 -15 Q-6 -18 27 -15 Q38 -15 41 -6 Q44 1 39 10 Q37 15 27 16 Q0 18 -33 15 Q-42 14 -41 5Z"
    fill={`hsl(${42 - 12 * brown} ${53 + 10 * wet + 17 * brown}% ${77 - 9 * wet - 25 * brown}%)`}
    stroke={brown > 0.5 ? "#865025" : "#a97c4b"}
    stroke-width="2"
  />
  <g fill="none" stroke="#bd925d" stroke-width="1.6" opacity={1 - 0.8 * coated}>
    <path
      d="M-31 -14 Q-37 -8 -33 4 Q-32 10 -36 13 M29 -14 Q37 -8 33 4 Q30 10 34 14"
    />
    <path
      d="M-32 {8 * Math.cos(turn)} Q4 {13 * Math.cos(turn)} 34 {5 *
        Math.cos(turn)}"
      opacity={0.45 + 0.45 * Math.cos(turn)}
    />
  </g>
  {#if wet > 0}<path
      d="M-34 -8 Q-12 -12 6 -10 M13 -9 l13 1"
      stroke="#f8e29c"
      stroke-width="2.8"
      opacity={wet * (1 - 0.88 * coated)}
      fill="none"
    />{/if}
  {@render crumbLayer(coated, brown)}
  {#if brown > 0}<path
      d="M-32 10 Q-1 16 30 10 M-37 -2 l3 -7 M35 -4 l2 6"
      stroke="#9f622d"
      stroke-width="2.8"
      fill="none"
      opacity={brown}
    />{/if}
{/snippet}

<style>
  .croquette-whisk :global(path[fill="none"]:not([stroke])) {
    stroke: white;
  }
</style>
