<svelte:options namespace="svg" />

<script module lang="ts">
  import { potatoBite } from "./BengaliChickenCurryWithPotatoesFood.svelte";
  import { cube } from "./ChickenCouscousFood.svelte";
  import { bite } from "./SamlarKariKhmerRedCurryFood.svelte";
  import { ribbon } from "./BeefRendangFood.svelte";
  import { pod } from "./LiegeoiseSaladFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  export { morsel, garlic, curryPaste, sauce, drizzle, simmerBubbles };
  export const gravy = "#c4ce8d";
  export type Kind =
    "potato" | "bean" | "chicken" | "ribbon" | "basil" | "zest";
  export type Piece = {
    kind: Kind;
    i: number;
    x: number;
    y: number;
    a: number;
    size: number;
  };
  const pieces = (kind: Kind, coords: number[][]): Piece[] =>
    coords.map(([x, y, a, size], i) => ({ kind, i, x, y, a, size }));
  export const potatoes = pieces("potato", [
    [-67, -2, 15, 0.88],
    [-39, -11, -20, 0.9],
    [-3, -12, 6, 0.86],
    [34, -7, -13, 0.92],
    [-20, 10, 26, 0.88],
    [59, 5, -11, 0.86],
  ]);
  export const beans = pieces("bean", [
    [-55, 6, -13, 0.85],
    [-17, -2, 18, 0.84],
    [15, 1, -17, 0.92],
    [53, -2, 8, 0.84],
    [2, 14, -4, 0.79],
    [-59, -8, 6, 0.82],
    [42, 10, -16, 0.84],
    [-26, -9, -18, 0.71],
  ]);
  export const chicken = pieces("chicken", [
    [-53, -3, -9, 1.03],
    [-21, -9, 12, 0.94],
    [11, -8, -11, 0.97],
    [53, -8, 19, 0.93],
    [-40, 9, 10, 0.94],
    [-6, 3, -19, 0.98],
    [24, 11, -8, 1.17],
  ]);
  export const ribbons = pieces("ribbon", [
    [-62, -5, -19, 1],
    [-31, -8, 10, 0.86],
    [-8, -5, 18, 0.97],
    [20, -10, -15, 0.93],
    [60, 1, -19, 0.82],
    [-48, 8, 7, 0.87],
    [-19, 5, -13, 0.85],
    [8, 9, 21, 0.95],
    [39, 4, 10, 1],
    [52, 10, -17, 0.87],
  ]);
  export const basil = pieces("basil", [
    [-63, -1, 12, 0.65],
    [-31, 1, 7, 0.71],
    [-4, -11, 53, 0.67],
    [27, -5, -9, 0.73],
    [50, 4, 45, 0.69],
    [-13, 11, 30, 0.7],
    [9, 4, -18, 0.67],
  ]);
  export const garnish = sites(14).map((s) => ({
    kind: "zest" as const,
    i: s.i,
    x: s.x * 69,
    y: s.y * 14,
    a: s.angle,
    size: 1,
  }));
  export const garlicSites = sites(20),
    flecks = sites(36);
  const bubbles = [
    [-0.88, -0.08],
    [-0.5, 0.3],
    [-0.29, -0.73],
    [0.09, 0.7],
    [0.45, -0.58],
    [0.87, 0.14],
  ];
  export const vegetables = [...potatoes, ...beans];
  // Co-ordinates on the boiling-water surface and in the draining basket.
  export const vegX = (v: Piece) =>
    v.kind === "potato"
      ? [-43, -17, 16, 42, -30, 25][v.i]
      : [-40, -8, 24, 39, -42, -23, 10, 31][v.i];
  export const vegY = (v: Piece) =>
    v.kind === "potato"
      ? [-2, -6, -5, -3, 4, 5][v.i]
      : [1, -2, 1, 2, 2, 5, 4, -4][v.i];
  export const inBasket = (v: Piece) => ({
    x: vegX(v) * 0.84,
    y: vegY(v) * 0.58,
  });
  export function turned(v: Piece, angle: number) {
    return {
      x: v.x * Math.cos(angle) - 4.5 * v.y * Math.sin(angle),
      y: v.y * Math.cos(angle) + (v.x * Math.sin(angle)) / 4.5,
    };
  }
</script>

{#snippet morsel(v: Piece, cook = 1)}
  {#if v.kind === "potato"}{@render potatoBite(0.14 * cook)}
  {:else if v.kind === "bean"}
    <!-- The two halves are cropped from the same trimmed pods used on the board. -->
    <g
      transform="scale(.87 1.04) translate({v.i % 2 ? 20 : -15} {v.i % 2
        ? 0
        : 4})"
    >
      <svg
        x={v.i % 2 ? -38 : -2}
        y="-17"
        width={v.i % 2 ? 36 : 35}
        height="24"
        overflow="hidden"
        viewBox="{v.i % 2 ? -38 : -2} -17 {v.i % 2 ? 36 : 35} 24"
        >{@render pod(cook)}</svg
      >
      <path d="M-2 -3.2v5.3" fill="none" stroke="#c8d698" stroke-width="1.6" />
    </g>
  {:else if v.kind === "chicken"}
    {@render cube(0, 0)}
    {#if cook > 0}<g opacity={cook} stroke-linejoin="round">
        <path
          d="M-9 -4 L-3 -8 Q-1 -9 2 -8 L9 -5 Q11 -3 10 0 L8 6 L-2 8 L-9 4Z"
          fill="#dbc39c"
          stroke="#a58e6d"
          stroke-width="1.15"
        />
        <path
          d="M-9 -4 L-3 -8 Q-1 -9 2 -8 L9 -5 L3 0 Q1 1 -2 0Z"
          fill="#f7e7c7"
          stroke="none"
        />
        <path
          d="m-7 -4 5 -2 m1 8 1.7 3 m2.2 -4 1.4 2"
          stroke="#fae9c9"
          stroke-width="1"
        />
      </g>{/if}
  {:else if v.kind === "ribbon"}{@render ribbon(v.i)}
  {:else if v.kind === "basil"}{@render bite("basil", v.i, 0)}
  {:else if v.kind === "zest"}
    {@const curl = v.i % 2 ? "M-5 1q2 -4 5 -2t5 -2" : "M-5 -2q3 4 5 1t5 0"}
    <path d={curl} fill="none" stroke="#688236" stroke-width="3.2" />
    <path d={curl} fill="none" stroke="#d3e773" stroke-width="1.7" />
  {/if}
{/snippet}

{#snippet garlic(i: number, gold: number)}
  <path
    d={i % 2
      ? "M-3.1 -1l2.2 -2 3.8 1 .6 2.8 -3 1.7 -3.1 -.7Z"
      : "M-3 -.7l1.2 -2 3.8 -.1 1.1 3.2 -3.1 1.6 -2.7 -.8Z"}
    fill={"hsl(" + mix(46, 39, gold) + " 74% " + mix(86, 62, gold) + "%)"}
    stroke="#b68e4d"
    stroke-width=".8"
  />
{/snippet}
{#snippet curryPaste()}
  <path
    d="M-11 1Q-12 -3 -7 -4Q-4 -9 1 -6Q6 -8 8 -4Q13 -2 12 1Q10 5 4 5Q-4 7 -10 4Z"
    fill="#648447"
    stroke="#465f32"
    stroke-width="1.25"
  />
  <path
    d="m-7 -.8 2 -1 m3 3 2 -1.3 m2 -3 2 .3 m2 3 2.5 -.8"
    stroke="#a1b66d"
    fill="none"
    stroke-width="1.35"
  />
{/snippet}
{#snippet drizzle()}
  {#each flecks as s (s.i)}<ellipse
      cx={s.x * 78}
      cy={s.y * 15}
      rx={s.i % 3 === 0 ? 2.3 : 1.1}
      ry={s.i % 3 === 0 ? 0.85 : 0.58}
      fill={s.i % 3 ? "#8a9e60" : "#e5d58a"}
      stroke="none"
    />{/each}
{/snippet}
{#snippet sauce(milk: number)}
  {#if milk > 0}
    <g transform="translate({8 * (1 - milk)} 0) scale({Math.sqrt(milk)})">
      <ellipse
        rx="86"
        ry="19.4"
        fill={gravy}
        stroke="#abb777"
        stroke-width=".9"
      />
      {@render drizzle()}
      <path
        d="M-74 1q7 -5 19 -6 m21 17q11 3 21 2 m55 -4q12 -.8 18 -4.5"
        fill="none"
        stroke="#e9e9b5"
        stroke-width="1.65"
      />
    </g>
  {/if}
{/snippet}

{#snippet simmerBubbles(p: number, strength: number, water = false)}
  {#each bubbles as spot, i (spot)}
    {@const f = (p * 4 + i * 0.37) % 1}
    {@const radius = (2.6 + 3 * f) * (0.65 + 0.45 * strength)}
    <g
      transform="translate({spot[0] * (water ? 60 : 83)} {spot[1] *
        (water ? 13 : 18)}) scale({radius} {radius * 0.62})"
      opacity={Math.min(1, strength * 2) * (1 - Math.max(0, (f - 0.7) / 0.3))}
    >
      <ellipse
        rx="1"
        ry="1"
        fill={f > 0.72 ? "none" : water ? "#c5e0dc" : "#e2e8ad"}
        stroke={water ? "#678f96" : "#879452"}
        stroke-width=".34"
      />
      {#if f < 0.72}<path
          d="M-.62 -.13q.15 -.5 .66 -.53"
          fill="none"
          stroke="#fffae0"
          stroke-width=".36"
        />{/if}
    </g>
  {/each}
{/snippet}
