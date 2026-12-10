<svelte:options namespace="svg" />

<script module lang="ts">
  import { ease, bowl } from "./ZucchiniKitchen.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { chopped } from "./ChickenCouscousFood.svelte";
  export {
    definitions,
    steak,
    torn,
    mushroomBit,
    herb,
    allium,
    vegetables,
    pool,
    splash,
    stockBowl,
    dinnerPlate,
  };
  export const cuts = [
    {
      x: -12,
      y: -9,
      dx: -10,
      dy: -4,
      path: "M-32 -32H0L-3 -18 -1 -12 -5 -7 -3 -3 -10 1 -16 -1 -22 3H-32Z",
    },
    {
      x: 3,
      y: -14,
      dx: 1,
      dy: -10,
      path: "M0 -32H15L12 -18 13 -13 9 -9 11 -4 5 -2 -3 -3 -5 -7 -1 -12 -3 -18Z",
    },
    {
      x: 17,
      y: -6,
      dx: 12,
      dy: 0,
      path: "M15 -32H32V30H10L7 9 10 5 5 -2 11 -4 9 -9 13 -13 12 -18Z",
    },
    {
      x: 0,
      y: 4,
      dx: -1,
      dy: 10,
      path: "M-32 3H-22L-16 -1 -10 1 -3 -3 5 -2 10 5 7 9 10 30H-32Z",
    },
  ];
  const face =
    "M-36 0C-37 -9 -27 -16 -16 -17C-6 -19 0 -15 7 -16C20 -18 33 -12 35 -5C40 3 28 11 18 13C9 15 0 12 -8 14C-20 17 -34 11 -36 0Z";
  const spice = [
    [-25, -5],
    [-16, 4],
    [-8, -10],
    [-3, 7],
    [3, -4],
    [11, 4],
    [19, -8],
    [24, 1],
    [9, -11],
    [-20, 1],
    [0, 2],
    [13, -4],
  ];
  export const panSites = [
    [109, 108, -6],
    [179, 107, 5],
    [112, 131, 5],
    [178, 132, -7],
  ];
  export const restSites = [
    [212, 74, -7],
    [254, 75, 5],
    [211, 91, 5],
    [254, 92, -8],
  ];
  export const plates = [
    [218, 55],
    [268, 91],
    [199, 125],
    [252, 159],
  ];
  export const aromatics = Array.from({ length: 34 }, (_, i) => {
    const a = i * 2.4,
      r = Math.sqrt((i + 0.6) / 34);
    return [78 * Math.cos(a) * r, 20 * Math.sin(a) * r, i * 37];
  });
  export const fungi = [
    [-58, -8],
    [-34, -14],
    [-9, -12],
    [21, -16],
    [52, -9],
    [69, 1],
    [-69, 3],
    [-38, 3],
    [-15, 5],
    [13, 1],
    [42, 4],
    [-47, 13],
    [-20, 16],
    [7, 15],
    [33, 13],
    [60, 8],
  ];
  export const stock = "#976338";
</script>

{#snippet definitions(id: string)}
  <defs>
    <g id="{id}-mushroom" stroke="#88735e" stroke-width="1.7">
      <path d="M-7 -6Q-5 3 -8 9Q0 16 9 9L6 -7Z" fill="#e1cfb5" />
      <path
        d="M-23 -4Q-22 -19 -8 -22Q10 -28 21 -12Q29 -1 15 2Q1 8 -17 4Q-25 3 -23 -4Z"
        fill="var(--mushroom-cap, hsl(41 42% 89%))"
      />
      <path
        d="M-16 -9q3 -7 13 -9"
        fill="none"
        stroke="#fff7e2"
        stroke-width="2.3"
        opacity=".72"
      />
    </g>
    {#each cuts as c, i (c)}<clipPath id="{id}-shard{i}"
        ><path d={c.path} /></clipPath
      >{/each}
  </defs>
{/snippet}
{#snippet torn(id: string, i: number, brown = 0)}
  <g
    clip-path="url(#{id}-shard{i})"
    style:--mushroom-cap={`hsl(${41 - 14 * brown} 42% ${89 - 40 * brown}%)`}
    ><use href="#{id}-mushroom" /></g
  >
{/snippet}
{#snippet mushroomBit(id: string, i: number, brown: number)}
  {@const k = i % cuts.length}
  <g
    transform="scale({0.73 - 0.11 * brown}) translate({-cuts[k].x} {-cuts[k]
      .y})">{@render torn(id, k, brown)}</g
  >
{/snippet}
{#snippet steak(
  brown: number,
  salt = 1,
  coated = 0,
  edge = brown,
  reverse = false,
)}
  <g transform="scale({reverse ? -1 : 1} 1)">
    <path
      d="M-36 0Q-24 13 -8 7Q5 10 23 5L35 -5L35 2Q35 12 20 18Q10 20 1 17Q-11 20 -20 17Q-36 14 -36 5Z"
      fill={`hsl(${9 + 13 * edge} 43% ${51 - 24 * edge}%)`}
      stroke="#694031"
      stroke-width="1.7"
    />
    <path
      d={face}
      fill={`hsl(${352 + 34 * brown} ${48 + 2 * brown}% ${58 - 17 * brown}%)`}
      stroke={brown > 0.5 ? "#69412d" : "#934a48"}
      stroke-width="1.6"
    />
    <g
      opacity={1 - 0.86 * brown}
      stroke="#f2beb0"
      stroke-width="1.9"
      fill="none"
      ><path
        d="M-32 0q8 6 14 2l6 -6q3 -3 8 -2m-11 4 -4 -3m22 13q5 -7 12 -6q9 2 16 -5M-20 -13q6 -3 12 0"
      /></g
    >
    <g opacity={brown} fill="#79462b" stroke="none"
      ><path
        d="M-30 -4q3 -7 12 -8l4 2 -7 3 -2 4 -5 1ZM-13 8l5 -5 6 1 -2 4 -6 3ZM3 -9l8 -3 6 1 -6 4 -5 1ZM17 6l5 -6 8 -1 -2 4 -6 5Z"
      /><path
        d="M-28 4l5 3 4 -.6m12 -12 4 -2m15 8 3 -3"
        fill="none"
        stroke="#e1a56f"
        stroke-width="2"
      /></g
    >
    {#if salt > 0}<g opacity={salt} stroke="none"
        >{#each spice as a, i (a)}<ellipse
            cx={a[0]}
            cy={a[1]}
            rx={i % 2 ? 1.15 : 1.55}
            ry={i % 2 ? 1 : 1.12}
            fill={i % 2 ? "#eedcc1" : "#41332a"}
          />{/each}</g
      >{/if}
    {#if coated > 0}<g opacity={coated}
        ><path
          d="M-31 -5q12 -10 27 -6q10 3 17 -1q12 -2 17 6q0 5 -9 6q-8 2 -11 8q-4 5 -7 0q0 -5 -6 -5q-7 -2 -17 0q-15 2 -11 -8Z"
          fill="#c69564"
          stroke="#a77a4f"
          stroke-width="1.1"
        /><path
          d="M-25 -5q6 -4 15 -4m19 5 7 -2"
          fill="none"
          stroke="#ead1a0"
          stroke-width="2"
        /></g
      >{/if}
  </g>
{/snippet}
{#snippet herb(i: number)}
  {#if i % 2}<g transform="scale(.7)">{@render chopped()}</g>{:else}<path
      d="M-3.5 -.4l6 -2 .7 2 -6 2Z"
      fill="#518449"
      stroke="#395e3c"
      stroke-width=".7"
    />{/if}
{/snippet}
{#snippet allium(i: number, soft: number)}
  <path
    d={i % 3
      ? "M-3.6 -1.6L-.7 -2.7 3.8 -.5 2.8 2.1 -.6 2.8 -3.1 1.6Z"
      : "M-3 -1.8L.5 -2.4 3.2 -.1 1.5 2.4 -2.4 1.5Z"}
    fill={i % 3
      ? `hsl(${342 + 54 * soft} 51% ${84 - 12 * soft}%)`
      : `hsl(44 62% ${87 - 12 * soft}%)`}
    stroke={i % 3 ? "#ae8581" : "#b59e72"}
    stroke-width=".8"
  />
{/snippet}
{#snippet vegetables(
  id: string,
  soft: number,
  brown: number,
  stir = 0,
  hasFungi = true,
)}
  {#each aromatics as s, i (s)}
    <g
      transform="translate({146 +
        s[0] +
        3 * Math.sin(stir + i) * Math.min(1, stir)} {120 +
        s[1] +
        2 * Math.cos(stir + i) * Math.min(1, stir)}) rotate({s[2]})"
      >{@render allium(i, soft)}</g
    >
  {/each}
  {#if hasFungi}{#each fungi as s, i (s)}<g
        transform="translate({146 +
          s[0] +
          4 * Math.sin(stir + i) * Math.min(1, stir)} {120 +
          s[1] +
          2 * Math.cos(stir + i) * Math.min(1, stir)}) rotate({i * 38})"
        >{@render mushroomBit(id, i, brown)}</g
      >{/each}{/if}
{/snippet}
{#snippet pool(level: number, cream = 0, thick = 0)}
  {#if level > 0}<g transform="translate(146 120) scale({Math.sqrt(level)})"
      ><ellipse
        rx="91"
        ry={27 - 2 * thick}
        fill={`hsl(${29 + 4 * cream} ${46 + 2 * cream}% ${36 + 24 * cream - 4 * thick}%)`}
        stroke="#966e47"
        stroke-width="1.3"
      /><path
        d="M-80 1q7 -10 28 -13m75 34q27 0 43 -9"
        fill="none"
        stroke={cream > 0.4 ? "#e7c696" : "#cea775"}
        stroke-width={1.4 + thick}
      /></g
    >{/if}
{/snippet}
{#snippet splash(id: string, amt: number)}
  {#if amt > 0}<g transform="scale({Math.sqrt(amt)})"
      ><path
        d="M-39 1Q-44 -9 -23 -11Q-6 -16 8 -11Q30 -13 38 -5Q50 2 35 9Q18 14 -2 11Q-28 17 -39 7Z"
        fill="#b58a60"
        stroke="#97714e"
        stroke-width="1.2"
      />
      {#each [[-29, -2], [18, -6], [26, 5], [-19, 7]] as a, i (a)}<g
          transform="translate({a[0]} {a[1]}) rotate({i * 31}) scale(.59)"
          >{@render mushroomBit(id, i, 1)}{@render herb(i)}</g
        >{/each}</g
    >{/if}
{/snippet}
{#snippet stockBowl(level: number)}
  {@render bowl()}{#if level > 0}<ellipse
      rx={63 * Math.sqrt(level)}
      ry={11.5 * Math.sqrt(level)}
      fill={stock}
      stroke="#7c5339"
      stroke-width="1"
    /><path
      d="M-40 -3q12 -4 23 -4"
      stroke="#c49d72"
      fill="none"
      opacity={ease(level, 0.65, 1)}
    />{/if}
{/snippet}
{#snippet dinnerPlate(id: string, gravy: number)}
  <g transform="scale(.82 1.04)">{@render plate()}</g>
  {@render splash(id, gravy)}
  <g transform="translate(0 -5) rotate(-8)"
    >{@render steak(1, 1, 0.36 + 0.64 * gravy)}
    {#if gravy > 0}<g opacity={gravy}>
        {#each [[-13, -5], [4, -3], [17, -7]] as s, i (s)}<g
            transform="translate({s[0]} {s[1]}) rotate({i * 41}) scale(.59)"
            >{@render mushroomBit(id, i, 1)}</g
          >{/each}
        {#each [[-20, -6], [-8, 1], [3, -8], [9, 1], [17, -4]] as s, i (s)}<g
            transform="translate({s[0]} {s[1]}) rotate({i * 23}) scale(.77)"
            >{@render herb(i)}</g
          >{/each}
      </g>{/if}
  </g>
{/snippet}
