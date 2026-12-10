<svelte:options namespace="svg" />

<script module lang="ts">
  import { mix } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { onion } from "./FrenchOnionSoupFood.svelte";
  import { ring } from "./PotatoSaladFood.svelte";

  export { udon, vegetable };
  export const vegetables = sites(30);
  export const mushrooms = sites(10);
  export const greens = sites(14);
  // Control polygons for a thick wheat strand: match each point to the same
  // point on the straight dry noodle so the bundle bends rather than dissolves.
  type Kind = "onion" | "cabbage" | "shiitake" | "green";
  export const bites = [
    ...vegetables.map((s) => ({
      ...s,
      // SAFETY: The vegetable index selects only onion or cabbage, both members of Kind.
      kind: (s.i % 3 === 0 ? "onion" : "cabbage") as Kind,
      x: s.x * 72,
      y: s.y * 14,
      order: s.i / 29,
    })),
    ...mushrooms.map((s) => ({
      ...s,
      kind: "shiitake" as const,
      x: 65 * Math.cos(s.i * 2.4),
      y: 11 * Math.sin(s.i * 2.4),
      order: s.i / 14,
    })),
    ...greens.slice(0, 7).map((s) => ({
      ...s,
      kind: "green" as const,
      x: s.x * 85,
      y: s.y * 20,
      order: (10 + s.i) / 16,
    })),
  ]
    .map((s) => ({
      ...s,
      key: s.kind + s.i,
      front: s.kind === "shiitake" ? s.i % 3 !== 0 : s.i % 3 === 1,
    }))
    .sort((a, b) => a.y - b.y);
  export type Bite = (typeof bites)[number];
  const curls = [
    [
      [-44, 3],
      [-55, -9],
      [-30, -14],
      [-16, -4],
      [-1, 8],
      [13, 13],
      [25, 4],
      [46, -11],
      [51, 6],
      [36, 9],
    ],
    [
      [-35, -9],
      [-47, -6],
      [-46, 8],
      [-29, 7],
      [-10, 7],
      [-7, -13],
      [9, -7],
      [28, -1],
      [29, 14],
      [45, 3],
    ],
    [
      [44, -4],
      [58, 8],
      [33, 13],
      [18, 4],
      [2, -9],
      [-8, -5],
      [-16, 3],
      [-29, 16],
      [-50, 9],
      [-45, -2],
    ],
    [
      [-46, -2],
      [-39, -13],
      [-20, -10],
      [-10, -1],
      [1, 8],
      [13, 9],
      [21, 1],
      [32, -10],
      [49, -7],
      [46, 1],
    ],
    [
      [-36, 4],
      [-23, 13],
      [-17, 4],
      [-6, -4],
      [3, -12],
      [21, -8],
      [27, 1],
      [34, 10],
      [44, 6],
      [48, 0],
    ],
    [
      [38, -6],
      [46, 6],
      [30, 11],
      [16, 5],
      [0, -3],
      [-6, -12],
      [-20, -6],
      [-35, 1],
      [-32, 13],
      [-44, 5],
    ],
    [
      [-42, 2],
      [-46, -9],
      [-26, -12],
      [-10, -4],
      [6, 5],
      [16, 8],
      [29, 1],
      [40, -7],
      [50, -4],
      [45, 3],
    ],
  ];
  function strand(i: number, bend: number) {
    const points = curls[i].map(
      ([x, y], j) =>
        `${mix((i - 3) * 3.9 + j * 1.6, x, bend)},${mix(-66 + j * 7.5 - (i % 3) * 1.5, y + (i - 3) * 1.8, bend)}`,
    );
    return `M${points[0]} C${points.slice(1).join(" ")}`;
  }
  const rgb = (a: number[], b: number[], t: number) =>
    `rgb(${mix(a[0], b[0], t)} ${mix(a[1], b[1], t)} ${mix(a[2], b[2], t)})`;
</script>

{#snippet udon(bend = 1, coat = 0, only = -1)}
  {@const edge = rgb([171, 157, 127], [108, 64, 39], coat)}
  {@const wheat = rgb([250, 240, 211], [197, 128, 70], coat)}
  {@const glint = rgb([255, 252, 234], [255, 205, 136], coat)}
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    {#each curls as curl, i (curl)}
      {#if only < 0 || only === i}
        {@const line = strand(i, bend)}
        <path d={line} stroke={edge} stroke-width={3.3 + 3.1 * bend} />
        <path d={line} stroke={wheat} stroke-width={1.9 + 2.6 * bend} />
        <path
          d={line}
          stroke={glint}
          stroke-width={0.6 + 0.6 * coat}
          transform="translate(0 -.7)"
          stroke-dasharray="8 17 6 25"
        />
      {/if}
    {/each}
  </g>
{/snippet}

{#snippet vegetable(
  kind: "onion" | "cabbage" | "shiitake" | "green",
  i: number,
  soft = 0,
)}
  {#if kind === "onion"}
    <g transform="scale(1.05 1.32)">{@render onion(i, soft, 0.38 * soft)}</g>
  {:else if kind === "cabbage"}
    <g transform="scale({1 - 0.1 * soft} {1 - 0.3 * soft})" stroke-width="1.05">
      <path
        d="M-14 -1 Q-10 -6 -5 -4 Q-2 -2 1 -5 L8 -7 Q11 -8 12 -5 L16 -4 Q11 1 4 2 L-2 5 Q-7 6 -9 3 L-14 4Z"
        fill={rgb(
          i % 2 ? [207, 224, 162] : [232, 234, 184],
          [195, 196, 129],
          soft,
        )}
        stroke="#91a069"
      />
      <path
        d="M-10 2 Q-6 -.8 -2 0 Q4 -2 10 -5 M-3 .1 -5 -2 M3 -2 6 -1.6"
        fill="none"
        stroke="#f5ebc3"
        stroke-width="1.65"
      />
    </g>
  {:else if kind === "shiitake"}
    <g
      transform="rotate({i % 2 ? 7 : -9}) scale({1 - 0.08 * soft})"
      stroke-width="1.15"
    >
      <path
        d="M-2 -2 Q-3 3 -6 6 Q-5 9 -1 8 Q3 6 5 1 L6 -2Z"
        fill="#d5b894"
        stroke="#80644e"
      />
      <path
        d="M-12 0 Q-10 -9 -1 -10 Q10 -11 13 -2 Q14 1 11 2.5 Q2 5 -10 3 Q-13 2 -12 0Z"
        fill={rgb([147, 101, 70], [112, 74, 49], soft)}
        stroke="#674734"
      />
      <path
        d="M-11 1 Q1 3 12 -.8 Q9 4 1 4 Q-8 4 -11 1Z"
        fill="#c3a382"
        stroke="#76553f"
        stroke-width=".8"
      />
      <path
        d="m-4 -6 3.8 1.1 3.6 -2 m-3.6 2 2.2 1.9"
        fill="none"
        stroke="#d5b28a"
        stroke-width="1.15"
      />
    </g>
  {:else}{@render ring(i)}{/if}
{/snippet}
