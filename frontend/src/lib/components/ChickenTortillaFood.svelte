<svelte:options namespace="svg" />

<script module lang="ts">
  import { chickenStrip } from "./GyrosWithPastaAndVegetablesFood.svelte";
  import { pepperRibbon } from "./PaprikaCreamPorkStewFood.svelte";
  import { onionDie } from "./ZucchiniKitchen.svelte";
  import { bite } from "./StuffedPepperFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";

  export { ingredient, fillingBase, filling, tortilla, rolled };
  export const groups = [0, 1, 2, 3];
  export const panCenter = (g: number) => [
    109 + (g % 2) * 74,
    109 + Math.floor(g / 2) * 20,
  ];
  export const tortillaCenter = (g: number) => [
    83 + (g % 2) * 154,
    96 + Math.floor(g / 2) * 65,
  ];
  type Kind = "chicken" | "pepper" | "onion" | "garlic" | "tomato";
  const layout: [Kind, number, number, number][] = [
    ["chicken", -2, 0, -5],
    ["pepper", 12, 7, 9],
    ["pepper", -12, -8, -14],
    ["onion", -25, 2, 18],
    ["onion", 13, 5, -12],
    ["onion", 6, -8, 24],
    ["onion", -16, -6, 16],
    ["garlic", -19, 4, -21],
    ["garlic", 16, 0, 9],
    ["garlic", 3, -5, 13],
    ["tomato", -21, 0, 12],
    ["tomato", 19, -5, -11],
    ["tomato", -5, 6, 24],
    ["tomato", 23, 4, -3],
  ];
  export const portions = groups.map((g) =>
    layout.map(([kind, x, y, angle], i) => ({
      kind,
      i,
      g,
      x: (g % 2 ? -1 : 1) * x,
      y: (g < 2 ? 1 : -1) * y,
      angle: (g % 2 ? -1 : 1) * angle,
    })),
  );
  portions[3].splice(1, 0, {
    kind: "chicken",
    i: 14,
    g: 3,
    x: 1,
    y: 6,
    angle: 4,
  });
  export type Piece = (typeof portions)[number][number];
  const scorch = sites(20);
</script>

{#snippet ingredient(
  b: Piece,
  id: string,
  cooked: number,
  salt = 0,
  pepper = 0,
)}
  {#if b.kind === "chicken"}
    <g transform="scale(.60 .78)"
      >{@render chickenStrip(id, b.i === 14 ? 4 : b.g, 0, cooked)}</g
    >
    <path
      d="m-9 -.8 1.4 -.8 m13 2 1.5 -.4"
      fill="none"
      stroke="#fff6d8"
      stroke-width="1.6"
      opacity={salt}
    />
    <path
      d="m-3 -1.6 1.4 -.4 m11 .6 1 .3"
      fill="none"
      stroke="#594031"
      stroke-width="1.6"
      opacity={pepper}
    />
  {:else if b.kind === "pepper"}
    <g transform="scale(.81 .70)">{@render pepperRibbon(b.i + b.g)}</g>
  {:else if b.kind === "onion"}
    <g transform="scale(.68 .58)" opacity={1 - 0.24 * cooked}
      >{@render onionDie()}</g
    >
  {:else if b.kind === "garlic"}
    <path
      d="m-2 -1.1 2.6 -1.1 2.1 1.9 -2.4 2.2 -2.6 -.8Z"
      fill="#f2e3b8"
      stroke="#b09870"
      stroke-width=".8"
    />
  {:else}
    <g transform="scale(.83 .68)">{@render bite("tomato")}</g>
  {/if}
{/snippet}

{#snippet fillingBase()}
  <path
    d="M-34 2 Q-34 -4 -26 -4 Q-23 -8 -15 -5 Q-11 -10 -4 -7 Q3 -11 9 -6 Q16 -8 21 -5 Q29 -7 33 -1 Q36 4 28 6 Q19 9 10 7 Q2 11 -6 8 Q-14 10 -21 7 Q-31 9 -34 2Z"
    fill="#ae4932"
    stroke="#843b2d"
    stroke-width="1.35"
  />
{/snippet}

{#snippet filling(g: number, id: string)}
  {@render fillingBase()}
  {#each portions[g] as b (b.i)}<g
      transform="translate({b.x} {b.y * 0.56}) rotate({b.angle *
        0.7}) scale(.89 .71)">{@render ingredient(b, id, 1, 1, 1)}</g
    >{/each}
{/snippet}

{#snippet tortilla(g: number)}
  <path
    d="M-55 1 C-56 -10 -49 -16 -35 -21 Q-24 -28 -10 -27 C3 -31 14 -28 24 -26 Q37 -25 44 -18 Q58 -12 57 1 Q59 10 47 17 Q38 25 22 27 Q6 32 -9 29 Q-26 30 -39 21 Q-53 16 -55 6Z"
    fill="#f3d9a1"
    stroke="#af8657"
    stroke-width="1.5"
  />
  <path
    d="M-51 -5 Q-47 -16 -35 -18 M-32 21 Q-12 30 3 26 M30 -20 q10 2 16 8"
    fill="none"
    stroke="#ffebbf"
    stroke-width="2.6"
  />
  {#each scorch as s (s.i)}<g
      transform="translate({(g % 2 ? -1 : 1) * 48 * s.x} {22 *
        s.y}) rotate({s.angle}) scale({0.55 + (s.i % 4) * 0.19})"
    >
      <path
        d={s.i % 2
          ? "M-3.8 1q-1-2 2-2.7l3 .5 1.1 1.7-3.2 1.3Z"
          : "M-3 -.5q1-2 4-1.6l1.5 1.3-2.8 1.6Z"}
        fill={s.i % 3 ? "#d9b37c" : "#bc915e"}
        stroke="none"
      />
    </g>{/each}
{/snippet}

{#snippet rolled(g: number, exposed = 1)}
  <path
    d="M-44 -9 C-50 -9 -52 4 -46 8 Q-42 12 -35 11 L41 9 Q50 8 49 -2 Q48 -10 42 -11 Q0 -15 -44 -9Z"
    fill="#eacb8f"
    stroke="#9c744b"
    stroke-width="1.65"
  />
  <path
    d="M-44 -8 Q-5 -14 41 -10 Q33 -7 32 -3 Q-3 -3 -46 4 Q-49 -2 -44 -8Z"
    fill="#f8e2b2"
    stroke="#c49f6f"
    stroke-width="1.15"
  />
  <path
    d="M-37 7 Q-13 2 9 2 M-39 -6 q9 -2 17 -2"
    fill="none"
    stroke="#fff1cd"
    stroke-width="1.5"
  />
  <path
    d="m-31 -4 3 -1 2 .7 -2 1.4Z m17 7 3 -1 2 1 -3 1Z m9 -10 3 -1 1 1 -2 1Z m13 6 3 -1 2 1 -2 1.6Z m11 -8 4 1 -2 1 -3 -.5Z"
    fill="#c79b61"
    stroke="none"
  />
  <ellipse
    cx="43"
    cy="-.5"
    rx="6.4"
    ry="9.6"
    fill="#eed29c"
    stroke="#be925e"
    stroke-width="2"
  />
  {#if exposed < 1}<path
      d="M41 6q-5-7 0-13q5-2 5 5q0 6-4 5q-2-2 0-5"
      fill="none"
      stroke="#b48b5d"
      stroke-width="1.2"
    />{/if}
  {#if exposed > 0}
    <g opacity={exposed}>
      <ellipse
        cx="43"
        cy="-.5"
        rx="5.6"
        ry="8.7"
        fill="#a84e33"
        stroke="none"
      />
      <path
        d="m39 -5 3 -2 4 3 -2 2 -4 .6Z m3 8 3 -2 1 2 -2 3 -3 -.4Z"
        fill="#d4a47b"
        stroke="#986443"
        stroke-width=".75"
      />
      <path
        d="M39 2q2-4 5-2l-.4 2-4 2Z"
        fill="#d96845"
        stroke="#984333"
        stroke-width=".65"
      />
      <ellipse
        cx="43.5"
        cy={g % 2 ? 4 : -5.5}
        rx="1.8"
        ry="1.2"
        fill="#ebdbb3"
        stroke="none"
      />
    </g>
  {/if}
{/snippet}
