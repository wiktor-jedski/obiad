<svelte:options namespace="svg" />

<script module lang="ts">
  import { cube as chuck, coin } from "./BeefStewFood.svelte";
  import { cube as squash } from "./RoastedPumpkinWithFetaFood.svelte";
  import { potatoCube } from "./PaprikaCreamPorkStewFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  export { ingredient, panMarks, liquid, onionBit, crustyBread };
  export type Kind = "beef" | "potato" | "pumpkin" | "carrot" | "apricot";
  type Piece = {
    kind: Kind;
    x: number;
    y: number;
    angle: number;
    size: number;
    scoop: number;
  };
  function piece(
    kind: Kind,
    x: number,
    y: number,
    angle: number,
    size: number,
    scoop = -1,
  ): Piece {
    return { kind, x, y, angle, size, scoop };
  }
  // The ten chuck cubes go from raw plate to pot, to a clean plate, and back into the stew.
  export const beef = [
    piece("beef", 125, 78, -11, 0.7),
    piece("beef", 163, 85, 5, 0.83, 0),
    piece("beef", 191, 78, 8, 0.64),
    piece("beef", 230, 92, -8, 0.7),
    piece("beef", 98, 95, 5, 0.75),
    piece("beef", 198, 96, -11, 0.76),
    piece("beef", 141, 98, 8, 0.85, 1),
    piece("beef", 177, 108, 5, 0.66),
    piece("beef", 117, 106, -3, 0.72),
    piece("beef", 209, 104, 12, 0.65),
  ];
  export const vegetables = [
    piece("pumpkin", 145, 78, 3, 0.94),
    piece("carrot", 179, 77, -12, 0.72),
    piece("potato", 112, 85, 4, 0.72),
    piece("carrot", 210, 84, 10, 0.79),
    piece("potato", 145, 87, -8, 0.73, 0),
    piece("pumpkin", 185, 91, -8, 0.98, 0),
    piece("carrot", 126, 93, 15, 0.8, 1),
    piece("potato", 161, 102, 6, 0.83),
    piece("pumpkin", 220, 101, 2, 0.8),
    piece("pumpkin", 107, 101, -12, 0.88),
    piece("carrot", 141, 108, -11, 0.73),
    piece("potato", 186, 99, 9, 0.68),
  ];
  export const apricots = [
    piece("apricot", 111, 92, -19, 0.72),
    piece("apricot", 179, 86, 18, 0.75),
    piece("apricot", 151, 106, -9, 0.82, 1),
    piece("apricot", 204, 94, 5, 0.71),
  ];
  export const onions = sites(36);
  export const grains = sites(21);
  const fond = sites(23);
  const swirls = [
    "M82 95 q5 -2 9 -1",
    "M120 83 q5 -3 13 -2",
    "M150 98 q5 2 12 1",
    "M193 106 q5 2 13 -1",
    "M210 85 q5 -.8 10 1",
  ];
  export function stockColor(cooked: number) {
    return `hsl(${26 - 6 * cooked} ${48 + 3 * cooked}% ${47 - 13 * cooked}%)`;
  }
</script>

{#snippet panMarks(brown: number)}
  <g opacity={brown} fill="#794a32" stroke="none">
    {#each fond as s (s.i)}<path
        d="M-4 -.6 l2.2 -1.6 4.7 .6 .8 1.8 -4.1 .7Z"
        transform="translate({160 + 84 * s.x} {93 +
          17 * s.y}) rotate({s.angle})"
      />{/each}
  </g>
{/snippet}

{#snippet liquid(level: number, cook: number)}
  {#if level > 0}
    {@const radius = Math.sqrt(level)}
    <ellipse
      cx={mix(180, 160, radius)}
      cy={mix(94, 93, radius)}
      rx={94 * radius}
      ry={23 * radius}
      fill={stockColor(cook)}
      stroke="none"
    />
    {#each swirls as d (d)}<path
        {d}
        stroke="#f1c48b"
        opacity={level * 0.63}
        fill="none"
        stroke-width="1.25"
      />{/each}
  {/if}
{/snippet}

{#snippet onionBit(wilt: number)}
  <g opacity={1 - 0.37 * wilt}>
    <path
      d="M-5 -2 l5 -2.6 5 2.4 -.8 4.6 -4.4 1.6 -4.6 -1.8Z"
      fill={`hsl(47 68% ${84 + 3 * wilt}%)`}
      stroke="#ab956c"
      stroke-width={1.3 - 0.45 * wilt}
    />
    <path
      d="m-4.1 -1.6 4.4 2.3 4.5 -2.1 m-4.5 2.1 v2.4"
      fill="none"
      stroke="#c6b589"
      stroke-width=".95"
      opacity={1 - 0.53 * wilt}
    />
  </g>
{/snippet}

{#snippet driedApricot(cook: number)}
  <g transform="scale({1 + 0.12 * cook} {1 + 0.1 * cook})">
    <path
      d="M-12 -1 Q-12 -7 -8 -9 Q-5 -12 0 -10 L4 -11 Q9 -10 11 -6 Q14 -2 11 2 L9 6 Q7 9 2 8 Q-1 11 -5 8 Q-11 8 -12 3Z"
      fill={`hsl(${27 + 2 * cook} 79% ${47 + 4 * cook}%)`}
      stroke="#965126"
      stroke-width="1.4"
    />
    <path
      d="M-8 2 Q-10 -5 -4 -7 Q1 -6 4 -8 M-4 5 Q-1 4 1 5 Q5 7 8 1 M-3 1 Q0 -3 5 -4"
      fill="none"
      stroke="#af6129"
      stroke-width="1.4"
      opacity={1 - 0.5 * cook}
    />
    <path
      d="M-8 -3 Q-7 -7 -3 -7 M2 6 q3 .6 5 -2"
      fill="none"
      stroke="#ffc472"
      stroke-width="1.5"
    />
  </g>
{/snippet}

{#snippet ingredient(kind: Kind, cook: number, immersion = 0)}
  <svg
    x="-20"
    y="-17"
    width="40"
    height={36 - 15 * immersion}
    overflow="hidden"
  >
    <g transform="translate(20 17)">
      {#if kind === "beef"}{@render chuck(1, 0.32 * cook)}
      {:else if kind === "pumpkin"}{@render squash(0)}
      {:else if kind === "potato"}{@render potatoCube(cook > 0.58 ? 1 : 0)}
      {:else if kind === "carrot"}{@render coin()}
      {:else}{@render driedApricot(cook)}{/if}
    </g>
  </svg>
  {#if immersion > 0.45}<path
      d="M-10 {19 - 15 * immersion} q5 1.7 12 .2 t8 -.5"
      fill="none"
      stroke="#e4ab74"
      stroke-width="1.15"
      opacity={immersion}
    />{/if}
{/snippet}

{#snippet crustyBread()}
  <path
    d="M-36 4 C-39 -2 -32 -12 -24 -15 Q-4 -23 18 -15 Q30 -12 35 0 Q38 7 30 13 Q13 22 -11 17 Q-28 15 -36 4Z"
    fill="#bd7938"
    stroke="#79502e"
  />
  <path
    d="M-34 2 Q-32 -11 -17 -14 Q-1 -18 13 -13 Q-1 -3 -5 14 Q-27 13 -34 2Z"
    fill="#da9a4f"
    stroke="none"
  />
  <path
    d="M-26 -1 q3 -8 12 -11 q-6 7 -8 13Z M-13 3 q2 -9 14 -16 q-8 9 -9 17Z"
    fill="#9d5d30"
    stroke="#f2c57f"
    stroke-width="1.6"
  />
  <path
    d="M-3 12 Q-3 -1 8 -9 Q15 -15 22 -11 Q34 -6 34 3 Q34 11 24 14 Q9 20 -3 15Z"
    fill="#f2d69a"
    stroke="#a96b35"
    stroke-width="2.8"
  />
  <g fill="#c79e69" stroke="none"
    ><ellipse cx="10" cy="5" rx="3.1" ry="2.2" /><ellipse
      cx="23"
      cy="1"
      rx="2.6"
      ry="2"
    /><ellipse cx="18" cy="10" rx="3.2" ry="1.7" /><ellipse
      cx="14"
      cy="-4"
      rx="2.1"
      ry="1.7"
    /><circle cx="5" cy="11" r="1.4" /></g
  >
{/snippet}
