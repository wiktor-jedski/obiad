<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { mash } from "./PierogiFood.svelte";
  import { onionDie } from "./ZucchiniKitchen.svelte";
  import { piece } from "./ChickenParmentierFood.svelte";
  import { pancetta } from "./CarbonaraFood.svelte";
  export { pod, strip, ingredient, mound, bacon };
  export type Vegetable = "onion" | "garlic" | "bean";
  export const kinds: Vegetable[] = ["onion", "garlic", "bean"];
  const counts = { onion: 26, garlic: 11, bean: 36 };
  export const vegetables = kinds
    .flatMap((kind, k) =>
      sites(counts[kind]).map((s) => {
        const a = 1.71 * k;
        return {
          ...s,
          kind,
          key: kind + s.i,
          x: s.x * Math.cos(a) - s.y * Math.sin(a),
          y: s.x * Math.sin(a) + s.y * Math.cos(a),
          order: s.i / (counts[kind] - 1),
        };
      }),
    )
    .sort((a, b) => a.y - b.y);
  export const beans = vegetables.filter((s) => s.kind === "bean");
  export const potatoes = sites(10).sort((a, b) => a.y - b.y);
  export const shreds = sites(39);
  export const lardons = sites(18);
  const flecks = sites(16);
</script>

<!-- Broad, flat pod with a raised seam and the outline of its developing seeds. -->
{#snippet pod()}
  <path
    d="M-59 -1 l-7 -4 -2 2 6 6 Q-55 12 -36 12 Q-20 15 -2 9 Q17 5 28 5 Q46 6 57 -1 L66 -8 Q56 -7 48 -8 Q32 -12 10 -7 Q-13 -2 -32 -3 Q-45 -6 -59 -1Z"
    fill="#6e9e4b"
    stroke="#3e673b"
    stroke-width="1.7"
  />
  <path
    d="M-57 2 Q-39 9 -20 7 Q2 5 17 0 Q38 -4 54 -4"
    stroke="#acbf66"
    stroke-width="1.7"
    fill="none"
  />
  <path
    d="M-47 -1q5 -2 9 1 m12 .5 q5 -2 9 0 m12 -2q5 -3 9 -2 m12 -2q5 -3 9 -1"
    stroke="#91b962"
    stroke-width="2.3"
    fill="none"
  />
{/snippet}

{#snippet strip(i: number, cooked = 1)}
  <path
    d="M-8 3 Q-2 -.8 4 -5 L8 -4 Q4 1 -3 5 L-8 6Z"
    fill={`hsl(${100 + (i % 4) * 2} 37% ${47 - 8 * cooked + (i % 3) * 2}%)`}
    stroke="#406a35"
    stroke-width=".95"
  />
  <path
    d="M-5 3.8 4.7 -3"
    fill="none"
    stroke={cooked ? "#b3c97c" : "#b8d68b"}
    stroke-width="1.25"
  />
{/snippet}
{#snippet ingredient(kind: Vegetable, i: number, soft = 1)}
  {#if kind === "bean"}{@render strip(i, soft)}
  {:else if kind === "onion"}<g
      opacity={1 - 0.43 * soft}
      transform="scale({0.88 - 0.18 * soft})">{@render onionDie()}</g
    >
  {:else}<g transform="scale(1.03)">{@render piece("garlic")}</g>{/if}
{/snippet}
{#snippet mound(greens = 1)}
  {@render mash()}
  {#if greens > 0}<g opacity={greens}>
      {#each flecks as s (s.i)}
        <g
          transform="translate({27 * s.x} {9 * s.y - 2}) rotate({s.angle +
            13}) scale(.44 .48)">{@render strip(s.i)}</g
        >
      {/each}
    </g>{/if}
{/snippet}
{#snippet bacon(crisp: number)}
  <g transform="scale({1 - 0.1 * crisp})"
    >{@render pancetta(crisp)}
    <path
      d="M-6.5 2 l4.2 1.7 4.8 1.2 v1.6 L-7 3.9Z M4 3.6l3.6 -3v2.3L4 6.1Z"
      fill="#8b4c29"
      opacity={crisp * 0.9}
      stroke="none"
    />
    <path
      d="M-4 -4.5 l3.6 -2.3 4 1"
      stroke="#f2bd78"
      fill="none"
      opacity={crisp}
      stroke-width="1.4"
    />
  </g>
{/snippet}
