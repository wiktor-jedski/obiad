<svelte:options namespace="svg" />

<script module lang="ts">
  import { udon, vegetable } from "./YakiUdonFood.svelte";
  import { floret } from "./TofuStirFryFood.svelte";
  import { pepperRibbon } from "./PaprikaCreamPorkStewFood.svelte";
  import PadThaiBite from "./PadThaiBite.svelte";
  import { prawnInk, prawn } from "./BahiaStyleMoquecaPrawnStewFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { part } from "./ZucchiniKitchen.svelte";

  type Kind = "noodles" | "cabbage" | "floret" | "pepper" | "prawn";
  export type Piece = { kind: Kind; x: number; y: number; angle: number };
  // Local to one ladleful. Keeping the positions with each piece lets the same
  // ingredients travel off the prep dish and all the way into a serving bowl.
  const pieces: Piece[] = [
    { kind: "noodles", x: 0, y: 0, angle: 0 },
    { kind: "floret", x: -25, y: -6, angle: -22 },
    { kind: "cabbage", x: 8, y: -8, angle: 4 },
    { kind: "pepper", x: 28, y: 1, angle: 12 },
    { kind: "cabbage", x: -21, y: 6, angle: -10 },
    { kind: "pepper", x: 3, y: 7, angle: 6 },
    { kind: "floret", x: 23, y: 8, angle: 34 },
    { kind: "prawn", x: -8, y: -7, angle: -17 },
    { kind: "prawn", x: -28, y: 2, angle: 26 },
    { kind: "prawn", x: 12, y: 5, angle: -24 },
  ];
  // Paint from the back rim forwards without changing each bite's release order.
  export const layers = pieces
    .map((piece, i) => ({ piece, i }))
    .sort((a, b) => a.piece.y - b.piece.y);
  export const sides = [-1, 1];
  export const broth = "#d9d99e";
  const oilDrops = sites(24);
  const boils = [
    [-42, 12],
    [23, -12],
    [4, 15],
    [-61, -6],
    [51, 8],
    [66, -2],
    [-14, -13],
    [22, 10],
  ];
  export { prawnStage, morsel, portion, surface, bubbling };
</script>

{#snippet prawnStage(id: string, cooked: number)}
  {#if cooked < 1}{@render prawnInk(id, 0)}{/if}
  <defs>
    {#if cooked > 0 && cooked < 1}
      <linearGradient
        id="{id}-pink"
        gradientUnits="userSpaceOnUse"
        x1={-22 + 40 * cooked}
        x2={-17 + 40 * cooked}
        y1="0"
        y2="0"
      >
        <stop stop-color="white" /><stop offset="1" stop-color="black" />
      </linearGradient>
      <mask
        id="{id}-cooking"
        maskUnits="userSpaceOnUse"
        x="-19"
        y="-18"
        width="38"
        height="36"
      >
        <rect x="-19" y="-18" width="38" height="36" fill="url(#{id}-pink)" />
      </mask>
    {/if}
    <g id="{id}-prawn">
      {#if cooked < 1}<g opacity=".82">{@render prawn(id)}</g>{/if}
      {#if cooked > 0}<g mask={cooked < 1 ? `url(#${id}-cooking)` : undefined}
          ><PadThaiBite kind="prawn" /></g
        >{/if}
    </g>
  </defs>
{/snippet}

{#snippet morsel(
  id: string,
  piece: Piece,
  i: number,
  side: number,
  soft: number,
)}
  <g transform="rotate({side * piece.angle})">
    {#if piece.kind === "noodles"}
      <g transform="rotate({side * 3}) scale(.72 .64)"
        >{@render udon(0.9 + 0.1 * soft)}</g
      >
    {:else if piece.kind === "prawn"}
      <use href="#{id}-prawn" transform="scale(.60 .52)" />
    {:else if piece.kind === "floret"}
      <g transform="scale({0.42 - 0.025 * soft} {0.43 - 0.065 * soft})"
        >{@render floret()}</g
      >
    {:else if piece.kind === "pepper"}
      <g transform="scale(.63 {0.73 - 0.19 * soft})"
        >{@render pepperRibbon(i)}</g
      >
    {:else}
      <g transform="scale(.66 .86)">{@render vegetable("cabbage", i, soft)}</g>
    {/if}
  </g>
{/snippet}

{#snippet portion(id: string, side: number)}
  {#each layers as { piece, i } (piece)}
    <g transform="translate({side * piece.x} {piece.y})"
      >{@render morsel(id, piece, i, side, 1)}</g
    >
  {/each}
{/snippet}

{#snippet surface(
  cx: number,
  cy: number,
  rx: number,
  ry: number,
  fill: string,
  flecks: number,
)}
  <ellipse {cx} {cy} {rx} {ry} {fill} stroke="none" />
  {#if flecks > 0}
    <g opacity={flecks} stroke="none">
      {#each oilDrops as d (d.i)}
        <ellipse
          cx={cx + 0.95 * rx * d.x}
          cy={cy + 0.86 * ry * d.y}
          rx={0.8 + (d.i % 3) * 0.65}
          ry={0.42 + (d.i % 3) * 0.21}
          fill={d.i % 3 ? "#a7ac68" : "#f1d17b"}
        />
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet bubbling(t: number, rolling: number, heat: number)}
  {#each boils as site, i (site)}
    {@const f = (t + i * 0.317) % 1}
    {@const active = heat * (i % 3 === 0 ? 1 : rolling)}
    {@const r = (1.5 + 2 * f + rolling * (2.5 + 3 * f)) * active}
    {#if active > 0.02}
      <g
        transform="translate({160 + site[0]} {110 + site[1]})"
        opacity={active}
      >
        {#if f < 0.74}
          <path
            d="M{-r} 0 C{-r} {-1.25 * r} {r} {-1.25 * r} {r} 0 Q0 {0.49 *
              r} {-r} 0Z"
            fill="#efe9b6"
            stroke="#969152"
            stroke-width={0.85 + 0.5 * rolling}
          />
          <path
            d="M{-0.55 * r} {-0.38 * r} Q{-0.46 * r} {-0.66 * r} {-0.12 *
              r} {-0.64 * r}"
            fill="none"
            stroke="#fff9de"
            stroke-width={1 + rolling * 0.6}
          />
        {:else}
          <ellipse
            rx={r * (1 + 1.6 * (f - 0.74))}
            ry={r * 0.37}
            fill="none"
            stroke="#969152"
            stroke-width="1.25"
            opacity={1 - part(f, 0.82, 1)}
          />
        {/if}
      </g>
    {/if}
  {/each}
{/snippet}
