<svelte:options namespace="svg" />

<script module lang="ts">
  import SoupVessel from "./SoupVessel.svelte";
  import { openedCan } from "./ChiliConCarneFood.svelte";
  import { cube, onion } from "./ChickenCouscousFood.svelte";
  import { pepperRibbon } from "./PaprikaCreamPorkStewFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  export { vessel, tin, shoot, bite, finished };
  export const curry = "#cc7143";
  export type Ingredient =
    "chicken" | "onion" | "garlic" | "ginger" | "shoot" | "pepper" | "basil";
  export const meats = [
    [-53, -4],
    [-28, -11],
    [0, -12],
    [31, -11],
    [55, -4],
    [-36, 1],
    [-9, -2],
    [18, 1],
    [43, 5],
    [-43, 9],
    [-15, 11],
    [13, 11],
  ].map(([x, y], i) => ({ x, y, i, angle: ((i * 17) % 47) - 22 }));
  function scattered(n: number, angle: number, rx: number, ry: number) {
    return sites(n).map((s) => ({
      ...s,
      x: (s.x * Math.cos(angle) - s.y * Math.sin(angle)) * rx,
      y: (s.x * Math.sin(angle) + s.y * Math.cos(angle)) * ry,
    }));
  }
  /** Drawing positions for each curry ingredient. */
  export const groups = {
    chicken: meats,
    onion: scattered(20, 0, 66, 15),
    garlic: scattered(23, 1.3, 64, 16),
    ginger: scattered(17, 2, 64, 15),
    shoot: scattered(10, 1.8, 62, 15),
    pepper: scattered(9, 0.4, 63, 14),
    basil: scattered(12, 2.4, 64, 15),
  } satisfies Record<Ingredient, typeof meats>;
  export const finishKinds = [
    "onion",
    "chicken",
    "shoot",
    "pepper",
    "basil",
  ] as const;
</script>

<!-- All pot contents are located relative to the centre of its opening. -->
{#snippet vessel(base: string)}
  <g transform="scale(1.32 1.28) translate(-160 -112)"
    ><SoupVessel fill={base} /></g
  >
{/snippet}

{#snippet shoot(i: number)}
  <path
    d={i % 3 === 0
      ? "M-14 3 Q-9 -5 11 -7 L14 -3 Q7 3 -11 7Z"
      : "M-15 2 L10 -6 Q14 -6 15 -2 L-10 7 Q-13 8 -15 5Z"}
    fill={i % 2 ? "#f4db9d" : "#ebc988"}
    stroke="#ad844f"
    stroke-width="1.25"
  />
  <path
    d="M-9 3 10 -3 M-5 4 7 0"
    fill="none"
    stroke="#fff0c0"
    stroke-width="1.2"
  />
{/snippet}

{#snippet tin(kind: "bamboo" | "coconut", level: number)}
  {@render openedCan("corn", 0)}
  <path
    d="M-18.2 9.5 Q0 15.4 18.2 9.5 V31 Q0 36.7 -18.2 31Z"
    fill={kind === "bamboo" ? "#dce4be" : "#e7eeda"}
    stroke="none"
  />
  <ellipse
    rx={16.6 * level}
    ry={3.5 * level}
    fill={kind === "bamboo" ? "#e1cfa0" : "#fff4d8"}
    stroke="none"
  />
  {#if kind === "bamboo"}
    <g transform="translate(0 23) scale(.71)">{@render shoot(0)}</g><g
      transform="translate(0 19) rotate(-17) scale(.66)">{@render shoot(1)}</g
    >
  {:else}
    <path
      d="M-11 20 Q0 13 12 20 Q10 32 -1 31 Q-10 30 -11 20Z"
      fill="#835b3e"
      stroke="#77523a"
      stroke-width="1.2"
    /><ellipse
      cy="20"
      rx="11.5"
      ry="4.6"
      fill="#fff9e6"
      stroke="#86623f"
      stroke-width="1.3"
    /><ellipse cy="20" rx="7.7" ry="1.8" fill="#d5e0d1" stroke="none" />
  {/if}
{/snippet}

{#snippet bite(kind: Ingredient, i: number, cook: number, coat = 0)}
  {#if kind === "chicken"}{@render cube(cook, coat)}
  {:else if kind === "onion"}<g
      opacity={1 - 0.31 * cook}
      transform="scale(.86 .88)">{@render onion(cook, 0.25 * cook, coat)}</g
    >
  {:else if kind === "garlic"}<path
      d="m-2.8 -1.2 1.8 -1.5 3.2 .7 .8 2 -2.3 1.8 -3.1 -.7Z"
      fill={coat > 0.4 ? "#df9f5d" : "#f8e6b7"}
      stroke="#b18c60"
      stroke-width=".7"
    />
  {:else if kind === "ginger"}<path
      d="M-4 1 Q-2 -2 .8 -.8 l3 -2"
      fill="none"
      stroke={coat > 0.4 ? "#e5a84e" : "#dfb65b"}
      stroke-width="1.9"
    />
  {:else if kind === "shoot"}<g transform="scale(.72 .8)">{@render shoot(i)}</g>
  {:else if kind === "pepper"}<g transform="scale(.63 {0.78 - 0.19 * cook})"
      >{@render pepperRibbon(i)}</g
    >
  {:else}
    <g transform="scale({1 - 0.27 * cook} {1 - 0.38 * cook})">
      <path
        d="M-12 5 Q-11 -3 -5 -7 Q3 -11 14 -8 Q11 -2 6 2 Q-1 8 -10 6Z"
        fill={`hsl(${mix(103, 97, cook)} 38% ${mix(44, 30, cook)}%)`}
        stroke="#3c613c"
        stroke-width="1.1"
      />
      <path
        d="M-14 7 Q-6 2 11 -7 M-4 1 l.5 -4 M1 -1 l5 .3"
        fill="none"
        stroke={cook ? "#9aa56b" : "#b8ce8b"}
        stroke-width="1"
      />
    </g>
  {/if}
{/snippet}

{#snippet finished(picked: (kind: Ingredient, i: number) => boolean)}
  <ellipse rx="79.5" ry="19.4" fill={curry} stroke="none" />
  {#each finishKinds as kind (kind)}
    {#each groups[kind] as s (s.i)}
      {#if !picked(kind, s.i)}<g
          transform="translate({s.x} {s.y}) rotate({s.angle *
            (kind === 'chicken' ? 0.56 : 1)}) scale({kind === 'chicken'
            ? 0.83
            : 1})">{@render bite(kind, s.i, 1, 0.65)}</g
        >{/if}
    {/each}
  {/each}
{/snippet}
