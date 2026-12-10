<svelte:options namespace="svg" />

<script module lang="ts">
  import {
    crescent,
    dish,
    sausage,
  } from "./BakedWhiteSausageWithOnionAndApplesFood.svelte";
  import {
    kraut,
    krautBits,
    veg,
    type Piece,
  } from "./LazankiWithSauerkrautAndSausageFood.svelte";
  import { mushroomFace } from "./MushroomCroquetteFood.svelte";
  import { ease, mix, spoon } from "./ZucchiniKitchen.svelte";
  import { oilBottle } from "./ChickenCouscousTools.svelte";
  import { stream } from "./OssobucoFood.svelte";
  import { bowl } from "./KitchenWok.svelte";
  import { sites } from "./MejadraKitchen.svelte";

  export {
    ingredient,
    oilMeasure,
    greasedDish,
    bed,
    link,
    sauceBowl,
    spiceBits,
  };
  export const filling = [...veg, ...krautBits].sort((a, b) => a.y - b.y);
  export const holes = [-14, 12];
  export const holeY = (x: number) => -8 + 0.004 * x * x;
  export const leaves = [
    [-34, 2, -18],
    [40, -7, 36],
  ];
  export const dinX = (s: Piece) => 91 * s.x;
  export const dinY = (s: Piece) => 26 * s.y - 2.5 * (1 - s.x * s.x);
  export const panX = (s: Piece) => 78 * s.x;
  export const panY = (s: Piece) => 21 * s.y - 1.6 * (1 - s.x * s.x);
  const specks = sites(18);
</script>

{#snippet ingredient(s: Piece, soft: number, seasoned = false, toast = 0)}
  {#if s.kind === "kraut"}
    <g transform="scale(.87 .78)"
      >{@render kraut(s.i, false, soft)}
      {#if toast > 0 && s.i % 3 === 0}<path
          d="M-13 2 q4 -4 8 -3"
          fill="none"
          stroke="#b58547"
          stroke-width="2.5"
          opacity={toast}
        />{/if}
    </g>
  {:else if s.kind === "onion"}
    <g transform="scale({0.91 - 0.13 * soft})"
      >{@render crescent(soft, toast)}</g
    >
  {:else}<g transform="scale({0.94 - 0.13 * soft} {0.89 - 0.16 * soft})"
      >{@render mushroomFace(0.86 * soft)}</g
    >{/if}
  {#if seasoned && s.kind !== "kraut" && s.i % 2 === 0}<path
      d="m-3 -3 .9 -.4 m3 1 .8 -.4"
      stroke="#544739"
      stroke-width="1.4"
      fill="none"
    />{/if}
{/snippet}

<!-- The bottle fills the measure first; the measured oil then falls from its lowered rim. -->
{#snippet oilMeasure(t: number, tx: number, ty: number)}
  {@const load = ease(t, 0.06, 0.26)}
  {@const carry = ease(t, 0.33, 0.54)}
  {@const tip = ease(t, 0.54, 0.67) - ease(t, 0.82, 0.92)}
  {@const leave = ease(t, 0.86, 1)}
  {@const x = mix(tx - 50, tx + 7, carry)}
  {@const y = ty - 43 - 6 * Math.sin(carry * Math.PI)}
  {@const fill = load * (1 - ease(t, 0.65, 0.82))}
  {#if t < 0.34}<g
      transform="translate({tx - 50} {ty - 43}) scale(.69) translate(-159 -120)"
      >{@render oilBottle(t * 0.92)}</g
    >{/if}
  {#if leave < 1}
    {@render stream(
      x - 8,
      y + 1,
      tx,
      ty,
      "#dabb5e",
      3.3,
      ease(t, 0.64, 0.7) - ease(t, 0.8, 0.85),
    )}
    <g
      transform="translate({x + 32 * leave} {y - 23 * leave}) rotate({-41 *
        tip}) scale(.87)"
      opacity={1 - leave}
    >
      {@render spoon()}
      {#if fill > 0}<ellipse
          cy="-1"
          rx={11 * Math.sqrt(fill)}
          ry={4.9 * Math.sqrt(fill)}
          transform="rotate(-20)"
          stroke="#bd9f4b"
          stroke-width=".8"
          fill="#ebcd74"
        />{/if}
    </g>
  {/if}
{/snippet}

{#snippet greasedDish()}
  {@render dish()}
  <ellipse rx="108.5" ry="35.7" fill="#efd98b" opacity=".55" stroke="none" />
  <path
    d="M-81 -9 Q-57 -18 -31 -18 M13 16 Q45 18 73 9"
    fill="none"
    stroke="#fff0c1"
    stroke-width="2.4"
  />
{/snippet}
{#snippet bed(toast = 0, liquid = 0)}
  <ellipse
    rx="104"
    ry="32"
    fill={`hsl(${45 - 10 * toast} 41% ${67 - 14 * toast}%)`}
    stroke="#ac9765"
    stroke-width="1.3"
  />
  {#if liquid > 0}<ellipse
      cx={-94 * (1 - liquid)}
      cy="2"
      rx={103 * liquid}
      ry={31 * Math.sqrt(liquid)}
      fill="#d5a755"
      stroke="#e9c780"
      stroke-width="1.25"
    />{/if}
  {#each filling as s (s.key)}
    <g transform="translate({dinX(s)} {dinY(s)}) rotate({s.angle * 0.72})"
      >{@render ingredient(s, 1, true, toast)}</g
    >
  {/each}
{/snippet}

{#snippet link(id: string, pricked = 2, glaze = 0, toast = 0)}
  {@render sausage(id, 0, glaze, toast)}
  {#each holes as x, j (x)}
    {#if pricked > j}
      <g
        transform="translate({x} {holeY(x)}) rotate(-14) scale({Math.min(
          1,
          pricked - j,
        )})"
      >
        <ellipse cy=".45" rx="2.55" ry="1.95" fill="#f3d9b7" stroke="none" />
        <ellipse
          rx="2"
          ry="1.5"
          fill={toast > 0.6 ? "#633c28" : "#835743"}
          stroke="none"
        />
      </g>
    {/if}
  {/each}
{/snippet}
{#snippet spiceBits(mixed = false)}
  {#each specks as s (s.i)}
    <g
      transform="translate({(mixed ? 22 : 12) * s.x} {(mixed ? 4 : 4.7) *
        s.y}) rotate({s.angle * 1.7})"
    >
      <path
        d="m-1.6 .3 1 -1.2 2 .3 -.9 1.1Z"
        transform="scale({mixed ? 0.62 : 1})"
        fill={s.i % 2 ? "#7b8045" : "#666b3e"}
        stroke="none"
      />
    </g>
  {/each}
{/snippet}
{#snippet sauceBowl(amount: number)}
  {@render bowl("#c79750", amount)}
  {#if amount > 0}
    <g transform="translate(0 .8) scale({0.6 + 0.4 * amount} {amount})"
      >{@render spiceBits(true)}</g
    >
    <path
      d="M-13 -2 q3 -1.5 6 -1.1 m8 5 q4 0 7 -1.5"
      stroke="#f1ca79"
      fill="none"
      stroke-width="1.35"
      opacity={amount}
    />
  {/if}
{/snippet}
