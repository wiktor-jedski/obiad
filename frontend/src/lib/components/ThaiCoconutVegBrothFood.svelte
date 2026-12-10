<svelte:options namespace="svg" />

<script module lang="ts">
  import NoodleNest from "./NoodleNest.svelte";
  import PadThaiBite from "./PadThaiBite.svelte";
  import { vegetable } from "./YakiUdonFood.svelte";
  import { tomatoHalf } from "./ChickenLiverWithChickpeasFood.svelte";
  import { chopped } from "./ChickenCouscousFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";

  export const broth = "#e9b377";
  export const sides = [-1, 1];
  export type Kind = "noodle" | "carrot" | "cabbage" | "sprout" | "tomato";
  type Piece = {
    kind: Kind;
    x: number;
    y: number;
    angle: number;
    order: number;
  };
  // One side of the saucepan is one ladleful. Keep each ingredient attached to
  // that portion when it is lowered into the soup, stirred, scooped and served.
  export const pieces: Piece[] = [
    { kind: "noodle", x: 0, y: 0, angle: 5, order: 0 },
    { kind: "carrot", x: -19, y: -7, angle: 8, order: 0 },
    { kind: "cabbage", x: 12, y: -7, angle: -5, order: 0.13 },
    { kind: "carrot", x: 19, y: 5, angle: -19, order: 0.26 },
    { kind: "cabbage", x: -24, y: 2, angle: 11, order: 0.38 },
    { kind: "carrot", x: -9, y: 8, angle: -12, order: 0.51 },
    { kind: "cabbage", x: 22, y: -1, angle: 18, order: 0.64 },
    { kind: "carrot", x: 3, y: -1, angle: 18, order: 0.77 },
    { kind: "cabbage", x: -1, y: 9, angle: -8, order: 0.91 },
    { kind: "tomato", x: 19, y: -8, angle: 32, order: 0.12 },
    { kind: "tomato", x: -13, y: -6, angle: -26, order: 0.24 },
    { kind: "tomato", x: 4, y: 9, angle: 47, order: 0.46 },
    { kind: "tomato", x: 28, y: 5, angle: 23, order: 0.65 },
    { kind: "tomato", x: -28, y: 2, angle: 66, order: 0.78 },
    { kind: "tomato", x: 2, y: -1, angle: -41, order: 0.96 },
    { kind: "sprout", x: 1, y: -7, angle: -16, order: 0.03 },
    { kind: "sprout", x: -22, y: 7, angle: 12, order: 0.29 },
    { kind: "sprout", x: 26, y: 2, angle: 15, order: 0.58 },
    { kind: "sprout", x: 4, y: 3, angle: -9, order: 0.82 },
  ];
  const flecks = sites(24);
  export { liquid, morsel, portion, garnish };
</script>

{#snippet liquid(
  x: number,
  y: number,
  rx: number,
  ry: number,
  color: string,
  richness = 1,
)}
  <ellipse cx={x} cy={y} {rx} {ry} fill={color} stroke="none" />
  <g stroke="none" opacity={richness}>
    {#each flecks as d (d.i)}<ellipse
        cx={x + 0.92 * rx * d.x}
        cy={y + 0.88 * ry * d.y}
        rx={0.65 + (d.i % 3) * 0.55}
        ry={0.42 + (d.i % 2) * 0.29}
        fill={d.i % 3 ? "#bf774a" : "#ffe3aa"}
      />{/each}
  </g>
{/snippet}

{#snippet morsel(piece: Piece, side: number, soft: number)}
  <g transform="rotate({side * piece.angle})">
    {#if piece.kind === "noodle"}
      <g
        transform="scale({0.71 + 0.1 * soft} {0.69 - 0.06 * soft})"
        style="filter:sepia(.26) saturate(1.7)"
        ><NoodleNest bend={0.08 + 0.92 * soft} /></g
      >
    {:else if piece.kind === "carrot"}
      <path
        d="M-12 0 L10 -2.4 L12 -.4 L-10.4 2.5Z"
        fill="#f49b4d"
        stroke="#b86c39"
        stroke-width=".95"
      /><path
        d="M-8 .2 L9 -1.5"
        fill="none"
        stroke="#ffd08b"
        stroke-width=".85"
      />
    {:else if piece.kind === "cabbage"}
      <g transform="scale(.73 .85)"
        >{@render vegetable("cabbage", Math.round(piece.order * 10), soft)}</g
      >
    {:else if piece.kind === "sprout"}
      <PadThaiBite kind="sprout" />
    {:else}
      <g transform="scale(.43 .42) translate(-3 0)">{@render tomatoHalf()}</g>
    {/if}
  </g>
{/snippet}

{#snippet portion(side: number)}
  {#each pieces as piece (piece)}<g
      transform="translate({side * piece.x} {piece.y})"
      >{@render morsel(piece, side, 1)}</g
    >{/each}
{/snippet}

{#snippet garnish(i: number)}
  {#if i % 3 === 0}
    <path
      d="M-11 0 Q-3 -.5 8 -4 L11 -3 Q-3 2 -10 2Z"
      fill={i % 2 ? "#a0bd79" : "#e0e5b3"}
      stroke="#779356"
      stroke-width=".9"
    />
  {:else if i % 3 === 1}
    <path
      d="M-12 1 Q-2 2 10 -2 L13 -1 Q-3 5 -11 3Z"
      fill="#5a914f"
      stroke="#497a45"
      stroke-width=".9"
    />
  {:else}<g transform="scale(1.18)">{@render chopped()}</g>{/if}
{/snippet}
