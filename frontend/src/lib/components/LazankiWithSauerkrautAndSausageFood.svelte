<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { onionDie } from "./ZucchiniKitchen.svelte";
  import { mushroomFace } from "./MushroomCroquetteFood.svelte";
  import { pancetta } from "./CarbonaraFood.svelte";
  import { bay } from "./OssobucoFood.svelte";

  export { bite, kraut, spices, colander, basin };
  export type Kind =
    "onion" | "mushroom" | "bacon" | "sausage" | "kraut" | "pasta";
  const counts = {
    onion: 19,
    mushroom: 12,
    bacon: 15,
    sausage: 17,
    kraut: 46,
    pasta: 29,
  } satisfies Record<Kind, number>;
  // SAFETY: The fresh counts literal has only the ingredient keys checked against Kind.
  const kinds = Object.keys(counts) as Kind[];
  export const pieces = kinds
    .flatMap((kind, n) =>
      sites(counts[kind]).map((s) => {
        const a = n === 0 || n === 1 ? 0 : n * 1.07;
        return {
          ...s,
          kind,
          key: kind + s.i,
          order: s.i / (counts[kind] - 1),
          x: s.x * Math.cos(a) - s.y * Math.sin(a),
          y: s.x * Math.sin(a) + s.y * Math.cos(a),
        };
      }),
    )
    .sort((a, b) => a.y - b.y);
  export type Piece = (typeof pieces)[number];
  export const krautBits = pieces.filter((s) => s.kind === "kraut");
  export const noodles = pieces.filter((s) => s.kind === "pasta");
  export const veg = pieces.filter(
    (s) => s.kind === "onion" || s.kind === "mushroom",
  );
  export const meats = pieces.filter(
    (s) => s.kind === "bacon" || s.kind === "sausage",
  );
  export const spiceSites = [
    [-28, 1, -19],
    [25, -3, 27],
    [-7, -6, 0],
    [12, 6, 0],
    [-19, 7, 0],
  ];
  const curves = [
    "M-14 3 Q-10 -3 -5 -1.5 T3 -3 Q7 -8 12 -5 l3 -2",
    "M-15 -1 Q-9 -6 -5 -2 Q-1 3 4 -.5 T15 0",
    "M-14 1 q5 4 9 0 t8 -2 q4 2 11 -3",
  ];
  /** Same pieces, positions and degree of browning in consecutive skillet steps. */
  export function panX(s: Piece) {
    return s.x * (s.kind === "onion" ? 73 : 75);
  }
  export function panY(s: Piece) {
    return (
      (s.kind === "mushroom" ? -3 : 0) + s.y * (s.kind === "onion" ? 18 : 21)
    );
  }
  export function panAngle(s: Piece) {
    return s.angle + (s.kind === "onion" ? 27 : s.kind === "mushroom" ? 16 : 0);
  }
</script>

{#snippet kraut(i: number, chopped: boolean, cooked = 0)}
  <g
    transform="scale({chopped ? 0.53 : 1.04} {chopped ? 0.7 : 1.16})"
    stroke-linecap="round"
    fill="none"
  >
    <path
      d={curves[i % 3]}
      stroke={cooked ? "#aa9662" : "#a39969"}
      stroke-width="4.7"
    />
    <path
      d={curves[i % 3]}
      stroke={["#f5e6ae", "#e8d699", "#e4dda4", "#f2e7c1"][i % 4]}
      stroke-width="3.2"
    />
  </g>
{/snippet}
{#snippet spices(i: number)}
  {#if i < 2}{@render bay()}
  {:else}<circle
      r="3.7"
      fill="#68503c"
      stroke="#453a2d"
      stroke-width="1"
    /><path
      d="M-2 -1 q.3 -2 2 -1.9 m.9 4 1 -.8"
      stroke="#a58b68"
      fill="none"
      stroke-width=".9"
    />{/if}
{/snippet}
{#snippet bite(kind: Kind, i: number, cook = 1)}
  {#if kind === "onion"}<g
      opacity={1 - 0.24 * cook}
      transform="scale({0.78 - 0.13 * cook})">{@render onionDie()}</g
    >
  {:else if kind === "mushroom"}<g
      transform="scale({0.9 - 0.18 * cook} {0.81 - 0.18 * cook})"
      >{@render mushroomFace(cook)}</g
    >
  {:else if kind === "bacon"}<g transform="scale(.73)"
      >{@render pancetta(cook)}</g
    >
  {:else if kind === "sausage"}
    <g stroke="#794738" stroke-width="1.1">
      <path
        d="m-7 -4 5 -3 8 1.5 2 4.5 -4 5 -9 -1.7Z"
        fill={`hsl(${9 + 8 * cook} 51% ${59 - 18 * cook}%)`}
      />
      <path
        d="m-7 -4 5 -3 7 1.4 q-.2 4 -4 5.1Z"
        fill={`hsl(${11 + 10 * cook} 60% ${75 - 17 * cook}%)`}
      />
      <path d="m1 -.3 0 3.9" fill="none" /><path
        d="m-2 -4 .7 -.6 m2.8 .8 .6 .3"
        stroke="#f1c99a"
        stroke-width="1.5"
      />
    </g>
  {:else if kind === "kraut"}{@render kraut(i, true, cook)}
  {:else}
    <!-- Flat cut squares, not the tubes or spaghetti used in other pasta meals. -->
    <g
      transform="scale({0.84 + 0.16 * cook})"
      stroke="#ba8c43"
      stroke-width="1.15"
    >
      <path
        d="M-10 -4 Q-4 {-6 - 1.6 * cook} 3 -8 L10 {-1 + 1.6 * cook} Q5 {2 +
          3 * cook} -3 6 Q-5 {3 - 2 * cook} -10 -4Z"
        fill={cook ? "#f4d791" : "#e2b665"}
      />
      <path
        d="M-9 -3.2 Q-5 0 -3 6 Q4 4 9 0 Q4 1.3 -2.6 3.7Z"
        fill="#d5a855"
        stroke="none"
        opacity={0.35 + 0.4 * cook}
      />
      <path d="m-6 -3 6.3 -2.3" fill="none" stroke="#fff0bf" />
    </g>
  {/if}
{/snippet}
{#snippet basin()}
  <path
    d="M39 142 Q41 137 52 136 H268 Q281 137 283 143 L294 166 Q296 181 277 184 H43 Q27 182 29 167Z"
    fill="#c4d2d0"
    stroke="#859da0"
  />
  <path
    d="M45 150 Q48 144 59 144 H262 Q271 144 274 150 L280 165 Q276 175 261 176 H58 Q42 176 40 166Z"
    fill="#96afb1"
    stroke="#829b9e"
  />
  <ellipse
    cx="184"
    cy="169"
    rx="13"
    ry="4.2"
    fill="#748889"
    stroke="#d7e3de"
  /><path
    d="M176 169h16m-11 -2 -1 4 m8 -4 -1 4"
    fill="none"
    stroke="#c3d6d3"
    stroke-width="1"
  />
{/snippet}
{#snippet colander()}
  <g stroke="#596e70" stroke-width="2">
    <path
      d="M-55 1 Q-76 -12 -80 -4 Q-81 4 -59 9 M55 1 Q75 -12 80 -5 Q83 3 58 9"
      fill="none"
      stroke-width="4.3"
    />
    <path d="M-59 0 Q-57 27 -26 39 Q0 48 26 39 Q55 29 60 0Z" fill="#a2b8b8" />
    <path d="M-20 40 q18 5 38 0 l5 5 q-23 7 -48 0Z" fill="#91a7a7" />
    {#each [-38, -24, -10, 4, 18, 32] as x (x)}<g
        fill="#526e70"
        stroke="#c3d5d1"
        stroke-width=".8"
      >
        <ellipse cx={x} cy={16 - x * x * 0.0013} rx="2.5" ry="2.1" /><ellipse
          cx={x + 4}
          cy={26 - x * x * 0.0025}
          rx="2.2"
          ry="2"
        />
        {#if Math.abs(x) < 26}<ellipse
            cx={x}
            cy={34 - x * x * 0.003}
            rx="1.8"
            ry="1.6"
          />{/if}
      </g>{/each}
    <ellipse
      rx="60"
      ry="13"
      fill="#758f90"
      stroke="#d3e2dd"
      stroke-width="3.3"
    />
  </g>
{/snippet}
