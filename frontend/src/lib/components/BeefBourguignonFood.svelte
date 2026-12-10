<svelte:options namespace="svg" />

<script module lang="ts">
  import { burner } from "./CarbonaraFood.svelte";
  import { pot, bay } from "./OssobucoFood.svelte";
  import { chunk } from "./SeswaaFood.svelte";
  import { bacon } from "./ChickenGratinFood.svelte";
  import { sprig } from "./BeefPumpkinStewFood.svelte";
  import { rosemary } from "./BakedGiltheadBreamFood.svelte";
  import { foil } from "./CheeseBurekFood.svelte";

  export {
    casserole,
    morsel,
    sauce,
    enamelFoil,
    root,
    die,
    crushed,
    herb,
    oil,
    fond,
  };
  export type Kind =
    "beef" | "shallot" | "cap" | "bacon" | "garlic" | "bouquet";
  export type Piece = { k: Kind; x: number; y: number; a: number };
  // Back to front; the same pieces stay visible throughout the braise.
  export const stew: Piece[] = [
    { k: "garlic", x: -35, y: -14, a: -8 },
    { k: "cap", x: 10, y: -14, a: -7 },
    { k: "shallot", x: 40, y: -13, a: -13 },
    { k: "beef", x: -16, y: -11, a: 7 },
    { k: "beef", x: 61, y: -6, a: 6 },
    { k: "beef", x: -62, y: -5, a: -4 },
    { k: "bacon", x: 25, y: -4, a: 12 },
    { k: "shallot", x: -39, y: -2, a: 20 },
    { k: "bouquet", x: 0, y: -1, a: 10 },
    { k: "cap", x: 79, y: 2, a: 8 },
    { k: "bacon", x: -76, y: 4, a: -12 },
    { k: "beef", x: 34, y: 5, a: -8 },
    { k: "beef", x: -6, y: 7, a: -5 },
    { k: "cap", x: -49, y: 9, a: -10 },
    { k: "garlic", x: 65, y: 9, a: 5 },
    { k: "beef", x: -28, y: 13, a: 2 },
    { k: "shallot", x: 12, y: 14, a: 15 },
    { k: "bacon", x: 50, y: 13, a: -8 },
  ];
  export const meat = stew.filter((s) => s.k === "beef");
  export const veg = stew.filter((s) => s.k !== "beef");
  export const roots = [
    [-46, -19],
    [-20, -21],
    [7, -20],
    [38, -14],
    [-69, -7],
    [-40, -4],
    [-11, -6],
    [15, -4],
    [58, -2],
    [-61, 9],
    [-29, 11],
    [0, 9],
    [26, 12],
    [51, 12],
    [-3, 23],
  ];
  export const herbSites = [
    [-31, -8, -18],
    [22, 7, 18],
    [46, -11, 32],
    [-50, 9, -7],
    [-8, -17, 40],
    [57, 8, -20],
    [10, 18, 5],
    [-13, 2, -30],
  ];
  /** Outline of the celeriac before peeling and cutting. */
  export const celeriacOutline =
    "M-11 -37 Q-8 -41 -4 -38 L4 -40 L9 -36 Q25 -38 30 -29 Q44 -26 45 -16 Q51 -9 48 -2 Q53 5 47 12 Q48 21 39 22 Q36 32 27 30 Q19 39 9 35 Q2 41 -7 35 Q-21 39 -26 31 Q-39 33 -39 22 Q-50 19 -46 9 Q-53 4 -48 -4 Q-52 -15 -44 -18 Q-43 -28 -32 -28 Q-25 -37 -11 -37Z";
  const scars = [
    [-31, -16],
    [-16, 11],
    [2, 22],
    [22, 13],
    [37, 0],
    [-39, 1],
    [9, -14],
    [24, -18],
    [-18, 25],
    [36, -11],
    [11, 7],
    [-27, -2],
    [3, 32],
    [-12, -22],
  ];
  const crusts = [
    [-67, 1],
    [-32, -11],
    [-12, 8],
    [30, -9],
    [64, 5],
    [42, 13],
    [-45, 11],
    [8, -13],
    [17, 5],
  ];
</script>

{#snippet casserole(heat: number, fill = "#796449")}
  {#if heat >= 0}{@render burner(160, 177, heat)}{/if}{@render pot(fill)}
{/snippet}
{#snippet oil(amount: number)}
  {#if amount > 0}<g transform="scale({Math.sqrt(amount)})"
      ><path
        d="M-85 1 Q-78 -17 -31 -15 Q-10 -12 12 -17 Q50 -21 77 -7 Q97 4 64 12 Q33 20 1 17 Q-19 11 -46 15 Q-78 16 -85 1Z"
        fill="#d5b369"
        stroke="#b79759"
        stroke-width="1.3"
      /><path
        d="M-70 -2q10 -7 27 -8m59 23q18 1 33 -3"
        stroke="#f8dea0"
        fill="none"
      /></g
    >{/if}
{/snippet}
{#snippet fond(amount: number, swept = 0)}
  {#each crusts as c, i (c)}<path
      d="M-5 0 l3 -2 3 .6 3 -.9 2 2 -4 1.8 -4 -.2Z"
      fill="#633720"
      stroke="#986143"
      stroke-width=".7"
      opacity={amount * (1 - swept)}
      transform="translate({c[0] + 12 * swept} {c[1] + 4 * swept}) rotate({i *
        31})"
    />{/each}
{/snippet}
{#snippet herb(i: number, wilt = 0)}
  {#if i === 0}<g transform="scale(.60 .64)">{@render rosemary(wilt)}</g>
  {:else if i === 1}{@render sprig(wilt)}
  {:else if i <= 3}{@render bay()}
  {:else}<path
      d="M-6 2 Q-6 -3 -1 -4 Q4 -6 7 -4 Q6 2 2 4 Q-3 6 -6 2Z"
      fill={wilt ? "#919056" : "#a0af65"}
      stroke="#626c3f"
      stroke-width="1.2"
    /><path
      d="M-4 2Q2 -2 5 -3 M-1 3l5 -3"
      fill="none"
      stroke="#d3cf91"
      stroke-width=".8"
    />{/if}
{/snippet}
{#snippet morsel(k: Kind, i: number, brown: number, depth = 0)}
  {#if k === "beef"}{@render chunk(i, brown, depth, depth)}
  {:else if k === "cap"}<g stroke="#73533b" stroke-width="1.1"
      ><path d="M-3 -3 l-.6 7 q4 4 8 0 l-1.6 -8Z" fill="#dfc49a" /><path
        d="M-11 -2 Q-11 -10 -3 -11 Q7 -14 11 -5 Q14 0 7 1 Q1 4 -8 2 Q-12 1 -11 -2Z"
        fill={brown > 0.5 ? "#996240" : "#ad7956"}
      /><path d="M-7 -5q2 -4 7 -4" stroke="#d4a47f" fill="none" /></g
    >
  {:else if k === "shallot"}<g transform="rotate(-17)"
      ><path
        d="M-12 -1q5 -2 7 -6q7 -5 12 -1q6 4 2 10q-4 7 -11 4q-3 -2 -5 -5Z"
        fill={brown > 0.5 ? "#cd9a65" : "#eccec0"}
        stroke="#a77862"
        stroke-width="1.2"
      /><path
        d="M-7 -.5q7 -7 13 -4M-6 1q8 6 13 0"
        fill="none"
        stroke={brown > 0.5 ? "#e4b889" : "#cb9da2"}
        stroke-width="1"
      /></g
    >
  {:else if k === "garlic"}<ellipse
      rx="7.2"
      ry="3.4"
      fill={brown > 0.5 ? "#d9b677" : "#f2dfb6"}
      stroke="#ac946b"
      stroke-width="1"
    /><path
      d="M-3 0q2 -1.6 6 -.5"
      stroke="#c2a777"
      fill="none"
      stroke-width=".9"
    />
  {:else if k === "bacon"}<g transform="scale(.44 .68)"
      >{@render bacon(brown)}</g
    >
  {:else}<g transform="scale(.78)"
      ><g transform="rotate(12)">{@render herb(0, brown)}</g><g
        transform="rotate(-10)">{@render herb(1, brown)}</g
      ><path
        d="M-4 -5l2 11m2 -11 2 10"
        stroke="#e3cb99"
        stroke-width="2.4"
      /></g
    >{/if}
{/snippet}
{#snippet sauce(level: number, rich: number)}
  {#if level > 0}<g
      transform="translate(0 {2 * (1 - level)}) scale({Math.sqrt(level)})"
      ><ellipse
        rx="93"
        ry="22"
        fill={`hsl(${349 + 29 * rich} ${40 + 10 * rich}% ${34 - 10 * rich}%)`}
        stroke="#753b30"
        stroke-width="1"
      /><path
        d="M-81 -2q12 -9 27 -10m69 29q22 1 39 -4m10 -22 9 3"
        fill="none"
        stroke={rich > 0.5 ? "#b27351" : "#c88787"}
        stroke-width={1.6 + 0.8 * rich}
      /></g
    >{/if}
{/snippet}
{#snippet enamelFoil()}
  <g transform="scale(.89 .45) translate(-160 -115)">{@render foil()}</g>
{/snippet}
{#snippet root(skin: boolean)}
  <path
    d={celeriacOutline}
    fill={skin ? "#ae936e" : "#eee6ca"}
    stroke={skin ? "#7b6649" : "#bdac89"}
    stroke-width="1.6"
  />
  {#if skin}<g fill="none" stroke="#806b4e" stroke-width="1.4"
      >{#each scars as c, i (c)}<path
          d="M-4 0q2 3 6 0m-4 3 2 1"
          transform="translate({c[0]} {c[1]}) rotate({i * 28})"
        />{/each}</g
    ><path
      d="M-10 -35 l4 -5 5 3 8 -2 4 4 -10 3Z"
      fill="#b2ab7b"
      stroke="#7c7853"
    />
  {:else}<path
      d="M-38 -16 l12 -11 16 -5m-32 40 4 9 8 4m41 9 12 -5 8 -8"
      fill="none"
      stroke="#d6cbb0"
      stroke-width="2.7"
    />{/if}
{/snippet}
{#snippet die(brown = 0, soft = 0)}
  <g transform="scale(1 {1 - 0.12 * soft})" stroke="#b9a784" stroke-width="1.3"
    ><path d="M-11 -5 l10 -5 11 4 -.6 13 -10 5 -10 -5Z" fill="#e2d5b4" /><path
      d="M-11 -5l10 -5 11 4 -10 5Z"
      fill="#f7edcf"
    /><path d="M0 -1v12" fill="none" /><path
      d="M-10 -4l10 4 -.4 10 -9 -5Z"
      fill="#c68c48"
      opacity={brown}
      stroke="none"
    /><path
      d="M-7 -5l6 -3 5 2m-11 0 4 1"
      fill="none"
      stroke="#ddb06d"
      opacity={brown}
      stroke-width="1.9"
    /></g
  >
{/snippet}
{#snippet crushed(gloss = 0)}
  <path
    d="M-20 1Q-23 -4 -17 -7l4 1q1 -7 8 -7l4 2q6 -7 12 -2l1 4q8 -1 9 5q7 2 4 7q-8 6 -18 4q-13 3 -22 -2Z"
    fill="#e7d8b5"
    stroke="#ad9978"
    stroke-width="1.4"
  /><path
    d="M-14 -4l5 -2 3 2m6 -4 4 -2 5 2m-8 10 5 -3 5 1"
    stroke="#fbf0d7"
    fill="none"
    stroke-width="2.3"
  /><path
    d="M-12 -1l4 1m19 2 5 -2"
    fill="none"
    stroke="#c19461"
    stroke-width="1.8"
  /><path
    d="M-12 -3q3 -3 7 -2m5 5q5 -4 9 -3"
    fill="none"
    stroke="#f6cc69"
    stroke-width="2.6"
    opacity={gloss}
  />
{/snippet}
