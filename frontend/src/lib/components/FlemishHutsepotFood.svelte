<svelte:options namespace="svg" />

<script module lang="ts">
  import { pot, bay } from "./OssobucoFood.svelte";
  import { plate } from "./PierogiFood.svelte";
  import { coin } from "./BeefStewFood.svelte";
  import { onionBit } from "./CarbonadaCriollaFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  export {
    turnip,
    turnipCube,
    halfRing,
    vegetable,
    herb,
    stewBase,
    deepPlate,
    mustard,
    portion,
  };
  export type Kind = "potato" | "turnip" | "carrot" | "leek";
  export type Piece = { kind: Kind; x: number; y: number; a: number };
  export const tubers: Piece[] = [
    { kind: "potato", x: 127, y: 80, a: -17 },
    { kind: "potato", x: 182, y: 80, a: 14 },
    { kind: "potato", x: 94, y: 92, a: -5 },
    { kind: "potato", x: 147, y: 95, a: 17 },
    { kind: "potato", x: 204, y: 99, a: -9 },
    { kind: "potato", x: 128, y: 107, a: 12 },
  ];
  export const garden: Piece[] = [
    { kind: "carrot", x: 155, y: 76, a: 8 },
    { kind: "leek", x: 198, y: 82, a: 16 },
    { kind: "turnip", x: 106, y: 84, a: -10 },
    { kind: "carrot", x: 216, y: 91, a: -14 },
    { kind: "leek", x: 130, y: 89, a: -8 },
    { kind: "turnip", x: 165, y: 87, a: 7 },
    { kind: "carrot", x: 111, y: 100, a: 18 },
    { kind: "leek", x: 183, y: 98, a: -19 },
    { kind: "turnip", x: 153, y: 105, a: -12 },
    { kind: "carrot", x: 175, y: 109, a: 8 },
    { kind: "leek", x: 230, y: 96, a: 20 },
    { kind: "turnip", x: 80, y: 94, a: 13 },
  ];
  export const herbs = [
    [110, 90, 8],
    [198, 92, -14],
    [141, 86, 26],
    [167, 100, 14],
    [157, 88, -12],
    [184, 83, 4],
  ];
  export const alliums = sites(39);
  export const soupColor = "#e1ca8c";
  const flecks = sites(44);
  const root =
    "M-42 -5 C-42 -22 -21 -33 -4 -29 C14 -33 36 -25 41 -10 C47 8 31 21 14 29 Q6 32 1 36 Q-5 34 -10 28 C-28 25 -45 11 -42 -5Z";
</script>

{#snippet turnip(skin = false)}
  <path
    d={root}
    fill={skin ? "#ead9b9" : "#f1e9ce"}
    stroke={skin ? "#917978" : "#b8a98b"}
  />
  {#if skin}
    <path
      d="M-42 -5 Q-42 -24 -15 -29 Q-6 -30 -4 -29 Q22 -34 36 -18 Q41 -11 41 -6 Q32 -12 24 -6 Q14 -2 5 -7 Q-4 -14 -12 -7 Q-21 -1 -31 -5 Q-37 -9 -42 -5Z"
      fill="#9a7083"
      stroke="none"
    />
    <path
      d="M-24 -20 q10 -6 15 -5 m9 0 7 1"
      stroke="#c29aaa"
      fill="none"
      stroke-width="2.3"
    />
    <path d="m-7 -29 3 -6 4 5 5 -6 3 6" stroke="#767b51" fill="#a6a878" />
  {/if}
  <path
    d="M-30 3 q4 10 14 14 m28 0 q10 -5 13 -11"
    fill="none"
    stroke={skin ? "#cab394" : "#dbcdaf"}
    stroke-width="2.4"
  />
{/snippet}
{#snippet turnipCube()}
  <path
    d="M-11 -7 l11 -5 12 5 -1 13 -11 6 -11 -5Z"
    fill="#e0d7b8"
    stroke="#a49377"
    stroke-width="1.3"
  />
  <path
    d="m-11 -7 11 -5 12 5 -11 6Z"
    fill="#f9f2da"
    stroke="#b6a98a"
    stroke-width="1.1"
  /><path d="M1 -1 v12" fill="none" stroke="#b9aa89" stroke-width="1.3" />
{/snippet}
{#snippet halfRing(green = 0)}
  <path
    d="M-11 -4 Q-12 8 0 9 Q11 9 12 -4 L10 -6 Q0 5 -10 -6Z"
    fill={`hsl(${73 + 25 * green} 32% ${74 - 28 * green}%)`}
    stroke="#708755"
    stroke-width="1.1"
  />
  <path
    d="M-11 -6 Q-9 5 0 6 Q10 6 12 -6 L-11 -6Z"
    fill={`hsl(${66 + 26 * green} 42% ${87 - 24 * green}%)`}
    stroke="#93a876"
    stroke-width="1.1"
  />
  <path
    d="M-7 -5 Q-5 2 .5 2 Q7 1 8 -5 M-3 -5 q3 6 7 0"
    fill="none"
    stroke="#99b183"
    stroke-width="1.2"
  />
{/snippet}
{#snippet vegetable(kind: Kind, crumble = 0)}
  {#if kind === "potato"}
    <g opacity={1 - crumble} transform="scale({1 - 0.27 * crumble})">
      <path
        d="M-15 0 Q-16 -7 -8 -12 L4 -13 L15 -5 Q19 2 9 9 L-3 13 Q-11 13 -15 6Z"
        fill="#e7cb8d"
        stroke="#ab905c"
        stroke-width="1.4"
      />
      <path
        d="M-15 -1 Q-15 -8 -7 -12 L4 -13 L15 -5 L8 0 L-4 4Z"
        fill="#f6e2b1"
        stroke="#c4a975"
        stroke-width="1.2"
      />
    </g>
    {#if crumble > 0}<g opacity={crumble} fill="#f7e5b3" stroke="none"
        ><path
          d="M-13 3 l3 -5 5 1 3 4 -4 3 -5 -1Z M2 -7 l5 -2 4 4 -3 3 -5 -1Z M7 5 l4 -2 3 1 -2 3Z"
        /></g
      >{/if}
  {:else if kind === "turnip"}{@render turnipCube()}
  {:else if kind === "carrot"}{@render coin()}
  {:else}{@render halfRing(0.5)}{/if}
{/snippet}
{#snippet herb(i: number, cooked = 0)}
  {#if i < 2}{@render bay()}
  {:else}
    <path
      d="M-18 4 Q-7 3 15 -5 M-6 2 l-4 -5 M0 0 l3 5 M6 -2 l-2 -5"
      fill="none"
      stroke={cooked > 0.6 ? "#826c42" : "#69804b"}
      stroke-width="1.8"
    />
    <g
      fill="#78935d"
      stroke="#586c44"
      stroke-width=".65"
      opacity={1 - 0.84 * cooked}
      ><path
        d="M-10 -.5 q-5 -3 -3 -5 q5 -.4 5 4Z M-6 2 q-3 4 -7 3 q1 -4 7 -3Z M0 -.2 q-6 -2 -5 -5 q5 -1 5 5Z M3 3 q4 -4 6 -2 q-1 4 -6 4Z M5 -3 q-5 -4 -2 -6 q4 .1 4 5Z M10 -3 q2 -5 5 -5 q1 3 -4 6Z M12 -4 q5 -1 7 1 q-3 3 -7 1Z"
      /></g
    >
  {/if}
{/snippet}
{#snippet stewBase(
  stock: number,
  thick: number,
  melt: number,
  aromatics: number,
  wilt: number,
  wave = 0,
)}
  {@render pot("#857461")}
  {#if melt > 0}<ellipse
      cx="159"
      cy="93"
      rx={90 * Math.sqrt(melt)}
      ry={20 * Math.sqrt(melt)}
      fill="#d5b765"
      stroke="none"
      fill-opacity=".86"
    />{/if}
  {#each alliums as s (s.i)}
    {#if s.i < aromatics * alliums.length}
      <g
        transform="translate({160 + 83 * s.x + 5 * wave * Math.sin(s.i)} {94 +
          14 * s.y +
          2 * wave * Math.cos(s.i)}) rotate({s.angle}) scale({s.i % 4 === 0
          ? 0.55
          : 0.82})"
        opacity={1 - stock * 0.74}>{@render onionBit(wilt)}</g
      >
    {/if}
  {/each}
  {#if stock > 0}
    <ellipse
      cx={mix(189, 160, stock)}
      cy="93"
      rx={94 * Math.sqrt(stock)}
      ry={23 * Math.sqrt(stock)}
      stroke="none"
      fill={`hsl(${42 + 3 * thick} 56% ${63 + 11 * thick}%)`}
      fill-opacity={0.84 + 0.16 * thick}
    />
    {#if thick > 0}
      <path
        d="M88 94 q14 -8 30 -5 t29 0 M142 101 q15 -6 33 -2 t39 -3 M162 82 q12 -4 24 -1"
        fill="none"
        stroke="#f4e3af"
        stroke-width={1 + 3.5 * thick}
        opacity={0.76 * thick}
      />
      <path
        d="M102 97 q12 -5 22 -2 m30 8 q14 -4 26 -1 m19 -7 13 -3"
        fill="none"
        stroke="#beaa71"
        stroke-width="1.8"
        opacity={0.76 * thick}
      />
    {/if}
    {#each flecks as s (s.i)}<path
        d="M-2 0 q2 -1.6 4 -.6"
        stroke={s.i % 5 === 0 ? "#91a071" : "#f4dfac"}
        stroke-width={0.9 + 1.6 * thick}
        fill="none"
        opacity={stock * (0.32 + 0.55 * thick)}
        transform="translate({160 + 86 * s.x + 3 * wave * Math.cos(s.i)} {93 +
          18 * s.y}) rotate({s.angle * 0.55})"
      />{/each}
  {/if}
{/snippet}
{#snippet deepPlate()}
  <path
    d="M-68 0 Q-62 23 -18 27 Q20 31 45 21 Q63 15 68 0Z"
    fill="#adc5c1"
    stroke="#6e8b89"
    stroke-width="1.7"
  />
  {@render plate()}
{/snippet}
{#snippet portion(t: number)}
  {#if t > 0}
    <g transform="scale({Math.sqrt(t)} {Math.sqrt(t)})">
      <path
        d="M-53 1 Q-54 -5 -39 -9 Q-19 -15 -10 -13 Q4 -18 19 -13 Q37 -14 46 -7 Q60 -4 52 3 Q46 10 30 9 Q10 16 -7 13 Q-27 15 -42 8 Q-52 8 -53 1Z"
        fill={soupColor}
        stroke="#baa269"
        stroke-width="1.25"
      />
      <path
        d="M-38 2 q6 -5 12 -4 m10 11 q8 -4 13 -2 m16 -14 5 -1 m-.5 15 10 -3"
        fill="none"
        stroke="#f9e9bd"
        stroke-width="1.8"
      />
    </g>
  {/if}
{/snippet}
{#snippet mustard()}
  <path
    d="M-11 1 Q-10 -4 -6 -5 Q-8 -8 -2 -9 Q3 -10 7 -7 Q4 -6 6 -4 Q15 -1 11 3 Q8 7 -.5 6 Q-11 7 -11 1Z"
    fill="#d3a542"
    stroke="#93702f"
    stroke-width="1.1"
  />
  <path d="M-7 1 q8 .8 10 -3" fill="none" stroke="#f5d274" stroke-width="1.3" />
{/snippet}
