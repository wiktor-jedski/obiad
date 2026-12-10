<svelte:options namespace="svg" />

<script module lang="ts">
  import { cube } from "./BeefStewFood.svelte";
  import { openChilli, root } from "./NuttyChickenCurryFood.svelte";
  import { garlic } from "./FalafelPitaFood.svelte";
  import { pod, spice } from "./LambRoganJoshFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  export {
    aromatic,
    chopped,
    stalk,
    limeLeaf,
    ribbon,
    kerisik,
    paste,
    wholeSpice,
    meat,
    portion,
  };
  export const kinds = [
    "chili",
    "shallot",
    "garlic",
    "ginger",
    "galangal",
    "stem",
  ] as const;
  export type Aromatic = (typeof kinds)[number];
  export const meatSites = [
    [-49, -5],
    [-19, -10],
    [13, -11],
    [46, -7],
    [69, 0],
    [-66, 3],
    [-38, 8],
    [-4, 5],
    [27, 6],
    [51, 11],
  ];
  export const thickest = 7;
  export const stems = [
    [-51, -1, -18],
    [4, -4, 12],
    [55, 3, -22],
  ];
  export const spices = [
    ["cinnamon", -42, -8],
    ["clove", -51, 3],
    ["clove", 3, 4],
    ["clove", 56, -3],
    ["anise", -29, 3],
    ["anise", 32, -9],
    ["anise", 43, 6],
    ["pod", -5, -9],
    ["pod", 20, 8],
    ["pod", 63, 2],
  ] as const;
  const flecks = sites(31);
</script>

{#snippet stalk(bruised = 0)}
  <path
    d="M-89 -5Q-81 -11 -65 -9Q-41 -6 -13 -6L88 -6 92 -3 91 2 54 3 -32 5Q-66 10 -83 8Q-92 7 -89 -5Z"
    fill="#d5d597"
    stroke="#8d985b"
    stroke-width="1.7"
  />
  <path
    d="M-83 -4Q-56 -6 -32 -3L83 -4M-75 4Q-52 2 -24 1L83 -.5"
    fill="none"
    stroke="#f2e7b5"
    stroke-width="2"
  />
  <path
    d="M-39 4Q-4 -1 33 -2L88 -3M28 2 88 0"
    fill="none"
    stroke="#a4b778"
    stroke-width="1.6"
  />
  <path
    d="M-85 0Q-63 2 -48 -1L-38 0 -29 -2M-19 1L-9 -2 1 -1 12 -3 25 -2M40 1 54 -.8 63 .4 82 -2"
    fill="none"
    stroke="#908651"
    stroke-width="2"
    opacity={bruised}
  />
  <g opacity={bruised} stroke="#f4ebbd" fill="none" stroke-width="1.4"
    ><path
      d="M-81 5q17 -2 30 -1l12 -3m19 5 15 -3 14 1 11 -3m18 4 22 -2 16 1"
    /></g
  >
{/snippet}
{#snippet limeLeaf()}
  <path
    d="M-31 1Q-25 -9 -16 -9Q-8 -10 -3 -3Q2 -12 11 -11Q22 -11 31 -2Q25 6 16 9Q6 12 -2 4Q-13 13 -25 6Z"
    fill="#52783b"
    stroke="#395831"
    stroke-width="1.4"
  />
  <path
    d="M-30 2Q-10 -1 -2 1Q10 -1 29 -2m-48 -2 6 3m-1 0 -4 5m27 -8 6 2m-4 0 -4 6"
    fill="none"
    stroke="#aabb73"
    stroke-width="1.1"
  />
{/snippet}
{#snippet ribbon(i: number)}<path
    d={i % 2
      ? "M-8 1q5 -5 9 -3l8 -3q-3 3 -7 4q-5 -.7 -10 3Z"
      : "M-9 -2q7 1 9 2t8 -1q-4 4 -9 3Z"}
    fill="#668746"
    stroke="#435f36"
    stroke-width=".65"
  />{/snippet}
{#snippet kerisik(i: number)}<path
    d={i % 2 ? "M-4 1q2 -3 4 -1l3 -.5" : "M-4 -1l3 2 4 -2"}
    fill="none"
    stroke={["#9b632d", "#cb9250", "#e3b46d"][i % 3]}
    stroke-width="1.8"
  />{/snippet}
{#snippet aromatic(kind: Aromatic)}
  {#if kind === "chili"}<g transform="scale(.73 .8)">{@render openChilli()}</g>
  {:else if kind === "shallot"}
    {#each [-26, -15, -1, 13, 26] as x, i (x)}<g
        transform="translate({x} {(i % 2) * 5 - 2}) rotate({-17 +
          i * 8}) scale(.72 .78)"
        ><path
          d="M-12 5Q-15 -1 -9 -5Q-2 -8 8 -10L13 -12Q11 -5 12 0Q9 9 -.5 10Q-9 12 -12 5Z"
          fill="#c58491"
          stroke="#8f5969"
          stroke-width="1.2"
        /><path
          d="M-8 6Q-10 1 -4 -3L7 -8Q5 -2 0 4Q-5 9 -8 6Z"
          fill="#f1d8cc"
          stroke="#ba8c9b"
          stroke-width="1.1"
        /></g
      >{/each}
  {:else if kind === "garlic"}{#each [-26, -11, 3, 17, 29] as x, i (x)}<g
        transform="translate({x} {i % 2 ? 3 : -2}) rotate(51) scale(.48)"
        >{@render garlic()}</g
      >{/each}
  {:else if kind === "ginger"}<g transform="scale(1.1 .74)">{@render root()}</g>
  {:else if kind === "galangal"}<path
      d="M-33 -5q2 -5 11 -5l12 3 12 -3 10 2 13 -3q8 1 9 6q.4 6 -4 10l-19 3 -13 -1 -13 3 -12 -3q-7 -4 -6 -12Z"
      fill="#d2a994"
      stroke="#9b7262"
      stroke-width="1.4"
    /><path
      d="M-22 -8q6 5 4 13m9 -12q7 5 6 12m14 -13q6 6 3 12m10 -14q4 5 1 11"
      stroke="#b88471"
      stroke-width="2"
      fill="none"
    /><ellipse
      cx="-29"
      rx="5"
      ry="7.6"
      fill="#f2dcb4"
      stroke="#be9683"
      stroke-width="1.1"
    />
  {:else}{#each [-5, 0, 5] as y (y)}<g
        transform="translate(0 {y}) scale(.39 .31)">{@render stalk()}</g
      >{/each}{/if}
{/snippet}
{#snippet chopped(kind: Aromatic, i: number)}
  {#if kind === "stem"}<ellipse
      rx="4.7"
      ry="3.4"
      fill="#e3e1ab"
      stroke="#9ba56e"
      stroke-width="1"
    /><ellipse
      rx="2.5"
      ry="1.35"
      fill="none"
      stroke="#bdc68d"
      stroke-width=".9"
    />
  {:else}<path
      d={i % 2
        ? "M-5 -2l4 -2 5 1 1 4 -5 2 -5 -1Z"
        : "M-4 -3l6 -1 3 3 -2 4 -6 -.4Z"}
      fill={{
        chili: "#c95a3e",
        shallot: "#ead0ce",
        garlic: "#f5e5bb",
        ginger: "#e8c180",
        galangal: "#f0d7b4",
      }[kind]}
      stroke={{
        chili: "#8c3d2c",
        shallot: "#ad7b8c",
        garlic: "#bca777",
        ginger: "#b18950",
        galangal: "#b88776",
      }[kind]}
      stroke-width="1"
    /><path
      d="m-2 -1 3 -1"
      stroke={kind === "chili" ? "#eb8b60" : "#fff0d3"}
      stroke-width="1"
    />{/if}
{/snippet}
{#snippet paste()}
  <path
    d="M-23 2Q-22 -4 -15 -5Q-11 -12 -5 -9Q.5 -14 7 -9Q15 -11 18 -4Q25 -2 24 3Q20 9 0 9Q-21 9 -23 2Z"
    fill="#bd5b36"
    stroke="#8a452e"
    stroke-width="1.3"
  />
  {#each flecks as s (s.i)}<ellipse
      cx={20 * s.x}
      cy={6 * s.y - 1}
      rx={0.6 + (s.i % 3) * 0.4}
      ry=".7"
      fill={s.i % 2 ? "#e4955f" : "#9a4930"}
      stroke="none"
    />{/each}
{/snippet}
{#snippet wholeSpice(kind: string)}
  {#if kind === "anise"}<g stroke="#6e3925" stroke-width="1.1"
      >{#each [0, 45, 90, 135, 180, 225, 270, 315] as a (a)}<g
          transform="rotate({a})"
          ><path d="M-1 0q-4 -3 -1 -9q4 2 4 6Z" fill="#a76135" /><path
            d="M0 -2 -1 -6"
            stroke="#573522"
          /></g
        >{/each}<circle r="1.7" fill="#ce9563" /></g
    >
  {:else if kind === "pod"}<g transform="scale(.46)">{@render pod(0)}</g
    >{:else}{@render spice(kind)}{/if}
{/snippet}
{#snippet meat(cook: number, coat: number, depth = 0)}
  {@const h = 8 * (1 - depth)}
  {@render cube(cook, depth)}
  <g opacity={coat}>
    <path
      d="M-14 -4L-3 -10q3 -2 6 -.5l10 3.2 1 3.5v{h +
        4}l-11 5.9q-1 1 -4 .5l-12 -3.1Z"
      fill="#623324"
      stroke="#503327"
      stroke-width="1.3"
    />
    <path
      d="m-14 -4 9 -6q4 -3 8 -.5l9 2 3 4 -11 6q-3 1 -7 -.5l-10 -3Z"
      fill="#8c4a2d"
      stroke="#603423"
      stroke-width="1.05"
    />
    <path
      d="m-11 -4 5 -3 3 -.8m3 2.8 3 -.8m4 8 4 -3m-20 1.3 2 1.2"
      stroke="#c18550"
      stroke-width="1.3"
      fill="none"
    /><path
      d="m-7 -2 3 -.8m4 8 2 1m5 -11 2 -1"
      stroke="#4e3527"
      stroke-width="1.2"
    />
  </g>
{/snippet}
{#snippet portion()}
  {#each [[-16, -4], [3, -7], [20, 0], [-3, 5]] as xy, i (xy)}<g
      transform="translate({xy[0]} {xy[1]}) rotate({i * 11 - 16}) scale(.76)"
      >{@render meat(1, 1)}<g transform="translate(2 -7) scale(.4)"
        >{@render ribbon(i)}</g
      ></g
    >{/each}
{/snippet}
