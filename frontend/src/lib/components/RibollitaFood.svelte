<svelte:options namespace="svg" />

<script module lang="ts">
  import { pot } from "./OssobucoFood.svelte";
  import { burner } from "./CarbonaraFood.svelte";
  import { bean, carrotBit } from "./EasyWhiteBeanSoupFood.svelte";
  import { onionDie, mix } from "./ZucchiniKitchen.svelte";
  import { tomato } from "./RatatouilleFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { toast, grated } from "./FrenchOnionSoupFood.svelte";
  import { oil as oliveOil } from "./BeefBourguignonFood.svelte";
  export {
    casserole,
    vegetable,
    oil,
    liquid,
    solids,
    soup,
    tom,
    kale,
    leaf,
    round,
    bread,
    onion,
    cheese,
    dressed,
  };
  export const veg = sites(35),
    beans = sites(24),
    greens = sites(30),
    shreds = sites(15);
  export const tomatoes = [
    [-43, -3, -12],
    [4, 6, 9],
    [48, -4, -17],
  ];
  export const sprigs = [
    [-26, -9, -8],
    [27, 1, 16],
  ];
  export const seats = [
    [-35, -10, -2],
    [35, -10, 2],
    [-39, 9, 1],
    [39, 9, -1],
  ];
  export const soupColor = "#ba5c39";
</script>

<!-- Pot rim is centered at (160,98), with a 94 by 23 interior. Food snippets use rim-local coordinates. -->
{#snippet casserole(heat = -1)}
  {#if heat >= 0}{@render burner(160, 184, heat)}{/if}
  <g transform="translate(0 5)">{@render pot("#776656")}</g>
{/snippet}
{#snippet oil(amount: number)}
  <g transform="scale(.82 .68)" opacity=".82">{@render oliveOil(amount)}</g>
{/snippet}
{#snippet vegetable(i: number, soft = 0)}
  <g transform="scale({1 - 0.1 * soft} {1 - 0.3 * soft})">
    {#if i % 5 === 0}<path
        d="m-2 -1.6 2.5 -.8 1.7 1.4 -.8 2 -2.7 .1Z"
        fill="#f2d89e"
        stroke="#bca074"
        stroke-width=".7"
      />
    {:else if i % 5 === 1 || i % 5 === 3}{@render carrotBit(i)}
    {:else if i % 5 === 2}<path
        d="M-5 -3q4 2 9 -1l1 5q-5 4 -10 1Z"
        fill={soft ? "#b4b66c" : "#b0c978"}
        stroke="#7f8e53"
        stroke-width="1.1"
      /><path
        d="m-3 -1 1 3m4 -4 1 3"
        fill="none"
        stroke="#d7df9c"
        stroke-width="1"
      />
    {:else}{@render onionDie()}{/if}
  </g>
{/snippet}
{#snippet liquid(amt: number, water = 1)}
  {#if amt > 0}<ellipse
      cx={4 * (1 - amt)}
      rx={94 * Math.sqrt(amt)}
      ry={(19 + 4 * water) * Math.sqrt(amt)}
      fill={`hsl(${9 + 7 * water} 55% ${41 + 7 * water}%)`}
      stroke="none"
    />
    <path
      d="M-79 -4q9 -5 19 -6m24 28q8 2 16 1m61 -35 15 3m7 22 12 -3"
      fill="none"
      stroke="#ebaa70"
      stroke-width="1.5"
      opacity={amt * 0.8}
    />{/if}
{/snippet}
{#snippet solids(turn = 0, withBeans = true)}
  {#each veg as v (v.i)}<g
      transform="translate({83 *
        (v.x * Math.cos(turn) - v.y * Math.sin(turn))} {17 *
        (v.y * Math.cos(turn) + v.x * Math.sin(turn))}) rotate({v.angle +
        18 * turn}) scale(.83)">{@render vegetable(v.i, 1)}</g
    >{/each}
  {#if withBeans}{#each beans as b (b.i)}<g
        transform="translate({84 *
          (b.x * Math.cos(turn) - b.y * Math.sin(turn))} {17 *
          (b.y * Math.cos(turn) + b.x * Math.sin(turn))}) rotate({b.angle +
          10 * turn}) scale(.77 .67)">{@render bean(b.i)}</g
      >{/each}{/if}
{/snippet}
{#snippet tom(i: number, split = 0)}
  <g transform="rotate({tomatoes[i][2]})">
    {#if split < 1}<g
        transform="scale({0.55 + 0.05 * split} {0.44 - 0.13 * split})"
        opacity={1 - split}>{@render tomato(1)}</g
      >{/if}
    {#if split > 0}<g opacity={split}>
        {#each [-1, 0, 1] as side (side)}<g
            transform="translate({side * (5 + 7 * split)} {(side ? 1 : -3) *
              split}) rotate({(side * 28 + i * 8) * split})"
            ><path
              d="M-6 -1l2 -4 4 1 3 -2 4 5 -1 4 -4 2 -6 -2Z"
              fill="#de7952"
              stroke="#a44934"
              stroke-width="1"
            /><path
              d="m-3 0 2 1m2 -2 2 .3"
              stroke="#f4b783"
              fill="none"
              stroke-width="1.3"
            /></g
          >{/each}
      </g>{/if}
  </g>
{/snippet}
{#snippet leaf(i: number)}
  <path
    d="M-70 2q2 -5 9 -5 -5 -6 5 -8 -2 -5 8 -4 0 -7 10 -5 1 -7 11 -3 4 -6 12 -2 7 -6 14 -1 7 -6 15 -1 6 -4 11 2 8 -4 12 2 8 -2 11 4 9 -1 12 4 9 2 12 9 -5 6 -13 5 -2 6 -10 4 -4 7 -13 3 -5 6 -11 2 -6 7 -15 3 -8 6 -14 1 -8 5 -14 0 -9 5 -16 -1 -10 4 -12 -3 -12 3 -13 -4 -10 0 -8 -6Z"
    fill={i % 2 ? "#3e7954" : "#4d8357"}
    stroke="#355e42"
    stroke-width="1.8"
  />
  <path
    d="M-72 3Q-17 -2 66 -1M-46 1l14 -14m-7 13 14 11m-2 -13 14 -14m0 14 15 13M9 -2l13 -13m0 13 15 11m0 -10 12 -9"
    stroke="#91ac75"
    stroke-width="2.3"
    fill="none"
  />
  <path
    d="m-54 -5 5 -2m22 -8 5 1m45 21 5 -2m18 -10 4 1m-56 12 4 -1"
    fill="none"
    stroke="#6e9a6b"
    stroke-width="2.1"
  />
{/snippet}
{#snippet kale(i: number, wilt = 1)}
  <g transform="scale({1 - 0.12 * wilt} {1 - 0.34 * wilt})"
    ><path
      d="M-8 -2l2 -4 3 1 2 -3 3 3 4 -1 2 4 -2 2 1 3 -4 1 -3 -1 -3 2 -4 -3Z"
      fill={wilt
        ? i % 2
          ? "#416a42"
          : "#52804d"
        : i % 2
          ? "#53835a"
          : "#659562"}
      stroke="#385e3d"
      stroke-width="1"
    /><path
      d="m-6 2 11 -5m-6 3 1 -3"
      stroke="#98aa73"
      fill="none"
      stroke-width="1.1"
    /></g
  >
{/snippet}
{#snippet soup(withKale = false, turn = 0)}
  {@render liquid(1)}{@render solids(turn)}
  {#each tomatoes as xy, i (xy)}<g transform="translate({xy[0]} {xy[1]})"
      >{@render tom(i, 1)}</g
    >{/each}
  {#if withKale}{#each greens as g (g.i)}<g
        transform="translate({86 *
          (g.x * Math.cos(turn) - g.y * Math.sin(turn))} {17 *
          (g.y * Math.cos(turn) +
            g.x * Math.sin(turn))}) rotate({g.angle}) scale(.83)"
        >{@render kale(g.i)}</g
      >{/each}{/if}
{/snippet}
{#snippet round(i: number, brown = 0)}
  <g fill="none" stroke-linecap="round">
    <path
      d="M-11 0C-12 -4 -5 -7 2 -6C11 -6 15 -1 10 3C6 7 -6 7 -10 3"
      stroke={`hsl(${318 + 47 * brown} ${36 + 12 * brown}% ${48 - 11 * brown}%)`}
      stroke-width="3"
    />
    <path
      d="M-11 0C-12 -3 -5 -6 2 -5C10 -5 14 -1 9 3C5 6 -6 6 -10 2"
      stroke={`hsl(${317 + 64 * brown} 55% ${86 - 27 * brown}%)`}
      stroke-width="1.4"
    />
    {#if i % 3 === 0}<path
        d="M-6 1q-2 -4 5 -4 8 -1 8 3 -2 4 -10 3"
        stroke={brown ? "#bb8d7a" : "#d091b4"}
        stroke-width="1.5"
      />{/if}
  </g>
{/snippet}
{#snippet bread(brown = 0, toasted = 1)}
  <g transform="translate(0 2.5)">{@render toast(toasted)}</g>
  {@render toast(toasted)}
  {#if toasted < 1}<path
      d="M-25 9L-27 -6Q-33 -8 -28 -11Q-19 -15 -10 -13Q-4 -16 3 -13Q19 -16 28 -11Q32 -8 26 -6L28 8Q28 12 21 10L-21 11Z"
      fill="#b68e64"
      stroke="none"
      opacity={0.55 * (1 - toasted)}
    />{/if}
  <g stroke="#8c613c" stroke-width="1.2" fill="#e6c891"
    ><ellipse
      cx="-18"
      cy="1"
      rx="2.5"
      ry="1"
      transform="rotate(-22 -18 1)"
    /><ellipse cx="15" cy="-4" rx="2" ry="1" /><ellipse
      cx="6"
      cy="5"
      rx="2.3"
      ry=".8"
    /></g
  >
  {#if brown > 0}<g opacity={brown}
      ><path
        d="M-29 -6q-6 -7 8 -8l12 -1m18 .1 14 1q8 1 7 6M-27 4l1 7 14 1m15 -1 20 -1"
        fill="none"
        stroke="#8f522c"
        stroke-width="2.5"
      /></g
    >{/if}
{/snippet}
{#snippet onion(j: number, brown = 0)}<g
    transform="rotate({[-12, 8, -9][j]}) scale(.86 .80)"
    >{@render round(j, brown)}</g
  >{/snippet}
{#snippet cheese(i: number, brown = 0)}
  {#if brown < 1}<g opacity={1 - brown}>{@render grated(i)}</g>{/if}
  {#if brown > 0}<path
      d="M-3.5 .2Q-2 -2 .7 -1.5L4 -2 3.4 .2 .3 1.4 -3 2Z"
      fill={i % 3 ? "#dca456" : "#ae733a"}
      stroke="#b67a3e"
      stroke-width=".5"
      opacity={brown}
    />{/if}
{/snippet}
{#snippet dressed(brown: number)}
  {@render bread(brown)}
  {#each [-15, 0, 16] as dx, j (dx)}<g
      transform="translate({dx} {j === 1 ? 4 : -4})"
      >{@render onion(j, brown)}</g
    >{/each}
  <path
    d="M-24 0q11 -8 24 0t24 0"
    fill="none"
    stroke="#efc15a"
    stroke-width="2.5"
    opacity={mix(0.95, 0.43, brown)}
  />
  {#each shreds as s (s.i)}<g
      transform="translate({24 * s.x} {9 * s.y}) rotate({s.angle}) scale(.93)"
      >{@render cheese(s.i, brown)}</g
    >{/each}
{/snippet}
