<svelte:options namespace="svg" />

<script module lang="ts">
  import { pot } from "./OssobucoFood.svelte";
  import { strip } from "./BeefStroganoffFood.svelte";
  import { plate } from "./PierogiFood.svelte";
  import { potatoBite } from "./BengaliChickenCurryWithPotatoesFood.svelte";
  import { limeLeaf, wholeSpice } from "./BeefRendangFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import {
    tipPose,
    feedPose,
  } from "./PastaWithMincedMeatAndSpinachFood.svelte";
  import { ease } from "./ZucchiniKitchen.svelte";
  export { beef, bite, batch, stew, simmerRings };
  type Kind = "potato" | "onion" | "leaf" | "cinnamon" | "nut" | "chilli";
  type Piece = { kind: Kind; x: number; y: number; a: number; k: number };
  const item = (
    kind: Kind,
    x: number,
    y: number,
    a: number,
    k: number,
  ): Piece => ({ kind, x, y, a, k });
  export const beefSites = [
    [96, 92, -8, 0.88],
    [133, 88, -12, 0.94],
    [165, 81, 8, 0.95],
    [178, 100, -13, 1.24],
    [204, 84, 8, 0.85],
    [225, 98, -16, 0.8],
    [129, 104, 10, 0.88],
  ];
  export const vegetables = [
    item("potato", 113, 84, -10, 0.83),
    item("onion", 143, 78, 11, 0.84),
    item("onion", 182, 83, -19, 0.72),
    item("potato", 193, 92, 7, 0.9),
    item("onion", 227, 92, -24, 0.72),
    item("potato", 150, 95, 11, 0.77),
    item("onion", 85, 94, 12, 0.84),
    item("potato", 108, 103, -9, 0.82),
    item("onion", 154, 108, 8, 0.74),
    item("potato", 204, 103, -8, 0.86),
  ];
  export const herbs = [
    item("leaf", 102, 91, 16, 0.39),
    item("leaf", 147, 87, -20, 0.39),
    item("cinnamon", 170, 90, 9, 0.93),
    item("leaf", 211, 98, -16, 0.4),
    item("leaf", 143, 105, 6, 0.37),
  ];
  const scatter = (kind: Kind, n: number, turn: number, size: number) =>
    sites(n).map((s) =>
      item(
        kind,
        160 + 83 * (s.x * Math.cos(turn) - s.y * Math.sin(turn)),
        93 + 18 * (s.x * Math.sin(turn) + s.y * Math.cos(turn)),
        s.angle + turn * 11,
        size + 0.09 * (s.i % 3),
      ),
    );
  export const nuts = scatter("nut", 24, 1.25, 0.67);
  export const garnishNuts = scatter("nut", 14, -0.58, 0.81);
  export const chillies = scatter("chilli", 15, 1.8, 0.87);
  export const sauce = (
    cream: number,
    water: number,
    spiced: number,
    braise: number,
  ) =>
    `rgb(${150 + 68 * cream + 6 * water - 17 * spiced - 13 * braise} ${69 + 69 * cream + 11 * water - 21 * spiced - 13 * braise} ${43 + 43 * cream + 6 * water - 15 * spiced - 12 * braise})`;
  // Rotate a little in the plane of the liquid, not on the screen's vertical axis.
  export const swirlX = (x: number, y: number, w: number) =>
    160 + (x - 160) * Math.cos(w) - (y - 93) * 4.3 * Math.sin(w);
  export const swirlY = (x: number, y: number, w: number) =>
    93 + ((x - 160) / 4.3) * Math.sin(w) + (y - 93) * Math.cos(w);
  const simmerSites = [
    [93, 99],
    [117, 91],
    [158, 81],
    [191, 108],
    [225, 88],
  ];
</script>

{#snippet beef(brown: number, coat: number)}
  {@render strip(brown)}
  {#if coat > 0}<g opacity={coat}
      ><path
        d="M-14 .6q3 1 7 .1q6 1 9 -1l9 -1q3 -.4 3 -2q3 2 -1 5l-11 1 -12 1q-5 0 -4 -3Z"
        fill="#ab4f2c"
        stroke="none"
      /><path
        d="m-11 2.5 3 -.1 m11 -1 5 -1.1"
        stroke="#e39354"
        stroke-width="1.2"
      /></g
    >{/if}
{/snippet}
{#snippet bite(kind: Kind, cook: number, i: number)}
  {#if kind === "potato"}{@render potatoBite(cook)}
  {:else if kind === "onion"}
    <path
      d="M-13 1 Q-5 -7 12 -5 Q6 2 0 4 Q-9 7 -13 1Z"
      fill={`hsl(${45 - 9 * cook} 64% ${86 - 22 * cook}%)`}
      stroke="#ac8c63"
      stroke-width=".95"
    />
    <path
      d="M-10 2Q-4 -1 8 -4M-6 3 Q0 .5 5 -1"
      stroke="#d5b983"
      stroke-width="1"
      fill="none"
    />
  {:else if kind === "cinnamon"}{@render wholeSpice("cinnamon")}
  {:else if kind === "leaf"}{@render limeLeaf()}
  {:else if kind === "nut"}
    <path
      d={i % 3 === 0
        ? "M-3.5 .4Q-4 -2 -1 -3L3 -1.8 1.8 2.6 -1.7 2Z"
        : i % 3 === 1
          ? "M-3 -1.1 1 -2.7 3.8 0 1.1 2.5 -2 1.7Z"
          : "M-3.3 -2q4 -2 6 1l-1.6 3 -3.2 -.1Z"}
      fill={i % 3 ? "#e7b26c" : "#f1cb87"}
      stroke="#956333"
      stroke-width=".9"
    />
    <path d="m-1.3 -.5 2 -.7" stroke="#ffe0a2" stroke-width=".95" />
  {:else}
    <path
      d="M-5 -2 Q.5 2 5 -2 L5.3 -.3 Q1.1 6 -4.5 .6Z"
      fill="#da4c34"
      stroke="#913b2a"
      stroke-width=".8"
    />
    <path
      d="M-3.5 -.6Q.5 2 3.4 -.8"
      stroke="#fa9570"
      fill="none"
      stroke-width="1"
    />
  {/if}
{/snippet}

{#snippet simmerRings(t: number, strength: number)}
  <g opacity={strength} fill="none">
    {#each simmerSites as [x, y], i (x)}
      {@const phase = (t * 3 + i * 0.37) % 1}
      <g
        transform="translate({x} {y}) scale({0.45 + 0.7 * phase})"
        opacity={1 - 0.75 * phase}
      >
        <ellipse rx="5.6" ry="3" stroke="#80512f" stroke-width="1.8" />
        <path
          d="M-4.1 -.2Q-2.8 -3 1 -2.1"
          stroke="#fff0bd"
          stroke-width="1.9"
        />
      </g>
    {/each}
  </g>
{/snippet}
<!-- All plates pivot at the lip; the settled coordinates also describe the oven and serving scenes. -->
{#snippet batch(
  items: Piece[],
  t: number,
  lipX: number,
  lipY: number,
  rim: number,
  cook: number,
  wave: number,
  taken = 0,
)}
  {#if t < 1}<g
      transform={tipPose(Math.min(t, 0.81), lipX, lipY, rim, 67)}
      opacity={1 - ease(t, 0.81, 1)}>{@render plate()}</g
    >{/if}
  {#each items as v, i (v)}
    {@const dx = swirlX(v.x, v.y, wave)}
    {@const dy = swirlY(v.x, v.y, wave)}
    {@const left =
      items === vegetables && i === 5
        ? 1 - Math.min(1, taken)
        : items === vegetables && i === 9
          ? 1 - Math.max(0, taken - 1)
          : 1}
    {#if left > 0}<g
        transform="{feedPose(
          t,
          lipX,
          lipY,
          rim,
          (v.x - 160) / 86,
          (v.y - 93) / 20,
          i / (items.length - 1),
          dx,
          dy,
        )} rotate({v.a + wave * 21}) scale({v.k * (0.87 + 0.13 * t)})"
        opacity={left}>{@render bite(v.kind, cook, i)}</g
      >{/if}
  {/each}
{/snippet}
{#snippet stew(cook: number, garnished = false, taken = 0)}
  {@render pot(sauce(1, 1, 1, cook))}
  {#each beefSites as b, i (b)}
    {@const left =
      i === 3
        ? 1 - Math.min(1, taken)
        : i === 5
          ? 1 - Math.max(0, taken - 1)
          : 1}
    {#if left > 0}<g
        transform="translate({b[0]} {b[1]}) rotate({b[2]}) scale({b[3]})"
        opacity={left}>{@render beef(1, 0.7)}</g
      >{/if}
  {/each}
  {@render batch(vegetables, 1, 0, 0, 1, cook, 0, taken)}
  {@render batch(herbs, 1, 0, 0, 1, cook, 0)}
  <g opacity={0.75}>{@render batch(nuts, 1, 0, 0, 1, cook, 0)}</g>
  {#if garnished}{@render batch(chillies, 1, 0, 0, 1, 1, 0)}{@render batch(
      garnishNuts,
      1,
      0,
      0,
      1,
      1,
      0,
    )}{/if}
{/snippet}
