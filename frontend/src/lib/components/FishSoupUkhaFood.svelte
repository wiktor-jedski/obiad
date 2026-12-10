<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { crescent } from "./BakedWhiteSausageWithOnionAndApplesFood.svelte";
  import { coin } from "./BeefStewFood.svelte";
  import { potatoCube } from "./PaprikaCreamPorkStewFood.svelte";
  import { bay } from "./OssobucoFood.svelte";

  function scatter(count: number, angle: number) {
    return sites(count).map((s) => ({
      ...s,
      x: s.x * Math.cos(angle) - s.y * Math.sin(angle),
      y: s.x * Math.sin(angle) + s.y * Math.cos(angle),
    }));
  }
  export const groups = {
    onion: scatter(16, 0.4),
    carrot: scatter(16, 2.4),
    potato: scatter(12, -0.8),
    pepper: scatter(10, 0.9),
    millet: scatter(73, -1.9),
    fish: scatter(12, 2.9),
    bay: scatter(3, -1.4),
  };
  export type Kind = keyof typeof groups;
  export type Site = (typeof groups.fish)[number];
  export const kinds = [
    "onion",
    "carrot",
    "potato",
    "pepper",
    "millet",
    "fish",
    "bay",
  ] as const;
  export const atX = (s: Site) => 160 + 82 * s.x;
  export const atY = (s: Site) => 93 + 16 * s.y;
  export const broth = "#e0b766";
  export { fishCube, bit, serving };
</script>

{#snippet fishCube(salmon: boolean, cooked = 0)}
  <g stroke={salmon ? "#a56b53" : "#939089"} stroke-width="1.15">
    <path
      d="M-10 -5 L.5 -9 11 -5 10 5 1 9 -10 5Z"
      fill={salmon
        ? `hsl(16 62% ${65 + 11 * cooked}%)`
        : `hsl(43 ${14 + 12 * cooked}% ${73 + 14 * cooked}%)`}
    />
    <path
      d="M-10 -5 L.5 -9 11 -5 1 0Z"
      fill={salmon
        ? `hsl(19 80% ${75 + 9 * cooked}%)`
        : `hsl(45 37% ${84 + 11 * cooked}%)`}
    />
    <path d="M1 0 v8" stroke-width=".8" />
    <path
      d="M-7 -5 q2 2 4 2 l-.2 6 M-1 -7 q2 2 5 2"
      fill="none"
      stroke={salmon ? "#ffe5cf" : "#f9f8e9"}
      stroke-width="1.5"
    />
    {#if cooked > 0}<path
        d="M4 4 q3 -.2 6 -4 m-18 2 4 2"
        fill="none"
        stroke={salmon ? "#bd8b69" : "#bcb8a8"}
        stroke-width="1.2"
        opacity={cooked}
      />{/if}
  </g>
{/snippet}

{#snippet bit(kind: Kind, i: number, soft = 1, cooked = 1)}
  {#if kind === "onion"}<g transform="scale(.82 .73)"
      >{@render crescent(soft, 0.92 * soft)}</g
    >
  {:else if kind === "carrot"}<g
      transform="scale({0.55 + 0.1 * (i % 3)} {0.57 - 0.14 * soft})"
      >{@render coin()}</g
    >
  {:else if kind === "potato"}<g transform="scale(.67 .57)"
      >{@render potatoCube(soft > 0.8 ? 1 : 0)}</g
    >
  {:else if kind === "bay"}<g transform="scale(.87)">{@render bay()}</g>
  {:else if kind === "pepper"}<circle
      r="2.05"
      fill="#49403a"
      stroke="#342f29"
      stroke-width=".7"
    /><circle cx="-.65" cy="-.68" r=".53" fill="#b2a08c" stroke="none" />
  {:else if kind === "millet"}<ellipse
      rx={1.42 + 0.5 * soft}
      ry={1.18 + 0.26 * soft}
      fill={i % 3 ? "#f7dfa1" : "#f4ce79"}
      stroke="#b49553"
      stroke-width=".65"
    />
  {:else if kind === "fish"}<g
      transform="scale({i === 0 ? 1 : 0.78} {i === 0 ? 0.85 : 0.7})"
      >{@render fishCube(i % 2 === 1, cooked)}</g
    >{/if}
{/snippet}

{#snippet serving()}
  <ellipse rx="94.3" ry="23.5" fill={broth} stroke="none" />
  {#each kinds as kind (kind)}
    {#if kind !== "bay"}
      {#each groups[kind] as s (s.i)}
        <g
          transform="translate({82 * s.x} {16 * s.y}) rotate({s.angle * 0.33})"
          opacity={kind === "onion" ? 0.53 : kind === "pepper" ? 0.68 : 1}
        >
          {@render bit(kind, s.i)}
        </g>
      {/each}
    {/if}
  {/each}
  <path
    d="M-72 7 q6 2 11 1 M41 -13 q7 -2 14 -.3 M20 11 q8 1 13 -.5"
    stroke="#fff0bf"
    stroke-width="1.4"
    fill="none"
    opacity=".8"
  />
{/snippet}
