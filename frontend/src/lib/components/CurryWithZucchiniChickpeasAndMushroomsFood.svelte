<svelte:options namespace="svg" />

<script module lang="ts">
  import { mushroomFace } from "./MushroomCroquetteFood.svelte";
  import { ring } from "./PorkGyozaFood.svelte";
  import { pea } from "./ChickenCouscousFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { onionDie } from "./ZucchiniKitchen.svelte";

  export type Ingredient =
    "onion" | "garlic" | "mushroom" | "zucchini" | "scallion" | "chickpea";
  export { morsel, halfMoon };
  export const onionSpots = sites(19);
  // Interleave the larger vegetables rather than stacking separate piles in the finished pan.
  const layout = sites(46);
  export const positions = {
    mushroom: layout.filter((s) => s.i % 5 === 0 || s.i % 11 === 1),
    zucchini: layout.filter((s) => s.i % 5 === 2 && s.i % 11 !== 1),
    chickpea: layout.filter(
      (s) => s.i % 5 !== 0 && s.i % 5 !== 2 && s.i % 11 !== 1,
    ),
    garlic: sites(12),
    scallion: sites(24),
  };
  export const drained = sites(positions.chickpea.length);
</script>

{#snippet halfMoon(brown: number)}
  <path
    d="M-11 -4 L10 -4 L12 -1 Q10 8 2 9 Q-7 9 -11 1Z"
    fill="#59834c"
    stroke="#456c40"
    stroke-width="1.1"
  />
  <path
    d="M-11 -4 Q-2 -5 10 -4 Q9 4 2 6 Q-6 7 -11 -4Z"
    fill="hsl({74 - 14 * brown} 52% {80 - 12 * brown}%)"
    stroke="#75975b"
    stroke-width="1.1"
  />
  <path
    d="M-6 -2 l2 1 m3 -1 l1 2 m3 -2 l-1 2"
    fill="none"
    stroke="#e9e9b5"
    stroke-width="1.6"
  />
  <path
    d="M-8 -3 q4 -2 6 0 l-3 2Z M3 2 q3 -4 5 -4 q-1 4 -5 5Z"
    fill="#b27c3e"
    stroke="none"
    opacity={brown}
  />
{/snippet}

{#snippet morsel(kind: Ingredient, i: number, cooked = 1)}
  {#if kind === "onion"}
    {@render onionDie()}
  {:else if kind === "garlic"}
    <path
      d="M-2.8 -1.6 l3.6 -1.2 2.5 2.4 -2.6 2.2 -3.4 -.8Z"
      fill="#f2deb0"
      stroke="#af926d"
      stroke-width=".85"
    />
  {:else if kind === "mushroom"}
    <g transform="scale({i % 2 ? 1 : -1} 1)">
      <svg
        x="-2"
        y="-12"
        width="17"
        height="25"
        viewBox="-2 -12 17 25"
        overflow="hidden">{@render mushroomFace(cooked)}</svg
      >
      <path
        d="M-2 -8.7 V6.5"
        fill="none"
        stroke={cooked > 0.5 ? "#a88260" : "#cbb499"}
        stroke-width="1.1"
      />
    </g>
  {:else if kind === "zucchini"}
    {@render halfMoon(cooked)}
  {:else if kind === "scallion"}
    <g transform="scale({1.47 - 0.21 * cooked} {1.5 - 0.42 * cooked})"
      >{@render ring(i)}</g
    >
  {:else if kind === "chickpea"}
    {@render pea()}
  {/if}
{/snippet}
