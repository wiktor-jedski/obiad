<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { cube } from "./BeefStewFood.svelte";
  import { half } from "./PotatoSaladFood.svelte";
  import { shallot } from "./ChickenParmentierFood.svelte";
  import { sprig } from "./BeefPumpkinStewFood.svelte";
  import { mix, part, ease, spoon } from "./ZucchiniKitchen.svelte";
  export { kernel, grains, morsel, twig, crystals, mill, stewSurface };
  export type Kind =
    "lamb" | "shallot" | "carrot" | "turnip" | "celeriac" | "potato";
  export const grainSites = sites(59);
  export const herbSites = [
    [-49, -5, -16],
    [-13, -11, 11],
    [23, -7, -23],
    [52, 3, 18],
    [-34, 10, 9],
    [7, 7, -13],
    [45, -8, 3],
    [-1, 0, 26],
  ];
  const counts: [Kind, number][] = [
    ["lamb", 6],
    ["shallot", 24],
    ["carrot", 3],
    ["turnip", 3],
    ["celeriac", 3],
    ["potato", 3],
  ];
  const kinds = counts.flatMap(([kind, n]) => Array<Kind>(n).fill(kind));
  // Spread each arriving batch across the bowl instead of hiding all the lamb in its centre.
  const places = sites(kinds.length);
  export const food = kinds.map((kind, i) => ({
    ...places[(i + 23) % places.length],
    kind,
    size: kind === "shallot" ? 0.52 : 0.83,
  }));
  const flecks = sites(26);
</script>

{#snippet kernel(i: number, plump: number)}
  <g transform="scale({0.85 + 0.22 * plump} {0.82 + 0.4 * plump})">
    <path
      d="M-5 1Q-6 -1 -3 -2.6Q.5 -4 3.1 -2.3Q5.5 -1 4.7 1Q2.6 3.7 -1 3.1Q-4 3.1 -5 1Z"
      fill={["#be8547", "#ce9955", "#d7a864", "#c39053"][i % 4]}
      stroke="#815e39"
      stroke-width=".8"
    />
    <path
      d="M-3.1 1.2Q-.4 -.8 2.9 -.8"
      stroke="#eed09a"
      stroke-width="1.05"
      fill="none"
    />
  </g>
{/snippet}
{#snippet grains(w: number, h: number, plump: number, size = 1, stir = 0)}
  {#each grainSites as b (b.i)}<g
      transform="translate({b.x * w + 1.6 * stir * Math.sin(b.i)} {b.y *
        h}) rotate({b.angle}) scale({size})">{@render kernel(b.i, plump)}</g
    >{/each}
{/snippet}
{#snippet morsel(kind: Kind, i: number, brown: number)}
  {#if kind === "lamb"}{@render cube(brown)}
  {:else if kind === "shallot"}
    <g transform="rotate(-8) scale(.71 .84)"
      >{@render shallot()}
      <g opacity={brown}
        ><path
          d="M-24 0Q-16 -3 -12 -7Q-2 -15 12 -11Q21 -9 22 -2Q25 6 14 10Q-2 17 -16 6Q-18 3 -24 2Z"
          fill="#c78245"
          stroke="#8c5a36"
          stroke-width="1.3"
        /><path
          d="M-17 1Q-3 -8 12 -7 M-14 3Q1 12 16 5"
          fill="none"
          stroke="#96592f"
          stroke-width="2"
        /><path
          d="M-9 -3q9 -5 16 -4"
          stroke="#edbd83"
          fill="none"
          stroke-width="1.6"
        /></g
      >
    </g>
  {:else if kind === "potato"}<g
      transform="rotate(64) scale(.78 .92) translate(6 0)"
      >{@render half(1, 0.7 * brown)}</g
    >
  {:else if kind === "turnip"}
    <path
      d="M-15 4Q-13 -6 -2 -12L15 4Q9 11 -2 12Q-10 11 -15 4Z"
      fill="#ded0aa"
      stroke="#a89876"
      stroke-width="1.25"
    /><path
      d="M-15 4Q-15 -4 -2 -12L15 4Q0 3 -15 4Z"
      fill="#f4ebcd"
      stroke="#b7a688"
      stroke-width="1.15"
    /><path
      d="M-14 4q10 3 26 0q-10 9 -19 6Z"
      fill="#bc884f"
      stroke="none"
      opacity={brown}
    />
  {:else}
    {@const carrot = kind === "carrot"}
    <path
      d="M-18 -4l5 -5 28 3 3 3 -1 10 -30 -2 -5 -4Z"
      fill={carrot ? "#db883c" : "#d6c6a2"}
      stroke={carrot ? "#a36734" : "#ad9a79"}
      stroke-width="1.25"
    />
    <path
      d="M-18 -4l5 -5 28 3 3 3 -6 4Z"
      fill={carrot ? "#ffb566" : "#f4ebd0"}
      stroke={carrot ? "#c07a3a" : "#bdad90"}
      stroke-width="1.1"
    /><path
      d="M12 1v6"
      fill="none"
      stroke={carrot ? "#b97230" : "#ae9877"}
      stroke-width="1.1"
    />
    <path
      d="M-15 -2l26 3v5l-23 -2Z"
      fill={carrot ? "#aa582c" : "#c49558"}
      stroke="none"
      opacity={brown}
    />
  {/if}
{/snippet}
{#snippet twig(i: number, cooked = 0)}
  {#if i < 4}{@render sprig(cooked)}{:else}
    <g
      stroke={cooked ? "#726a46" : "#516e43"}
      stroke-width="1.1"
      fill={cooked ? "#919358" : "#84a465"}
    >
      <path d="M-16 5Q-4 2 15 -6" fill="none" />
      {#each [-9, -3, 3, 9] as x, j (x)}<g
          transform="translate({x} {2 - j * 1.6}) rotate(-14)"
          ><path d="M0 0Q-1 -8 -7 -6Q-8 -1 0 0Z M1 0Q3 6 9 3Q9 -1 1 0Z" /></g
        >{/each}
    </g>
  {/if}
{/snippet}
{#snippet crystals(
  t: number,
  x: number,
  y: number,
  targetY: number,
  spread: number,
  sugar = false,
  targets?: number[][],
)}
  {@const tilt = ease(t, 0.06, 0.24)}
  {@const leave = ease(t, 0.79, 0.98)}
  {#if t < 1}<g
      transform="translate({x + 29 * leave} {y - 20 * leave}) rotate({-37 *
        tilt}) scale(.76)"
      opacity={1 - leave}
      >{@render spoon()}
      <path
        d="M-13 1Q-7 -8 3 -7Q11 -7 12 -3Q4 4 -11 4Z"
        fill={sugar ? "#e7d1a2" : "#fff9e8"}
        stroke={sugar ? "#b99868" : "#c6c2ab"}
        stroke-width="1"
        opacity={1 - ease(t, 0.19, 0.72)}
      />
    </g>{/if}
  {#each flecks as d (d.i)}
    {@const f = part(t, 0.17 + 0.018 * d.i, 0.4 + 0.018 * d.i)}
    {@const at = targets?.[d.i % targets.length]}
    {#if f > 0 && (at || f < 1)}<path
        d="m-1.6 -.4 1.6 -1.3 1.5 1.3 -1.5 1.4Z"
        transform="translate({mix(
          x - 7,
          at ? at[0] + 7 * d.x : x + spread * d.x,
          f,
        )} {mix(y + 2, at ? at[1] - 6 + 3 * d.y : targetY + d.y * 6, f * f)})"
        stroke-width=".5"
        fill={sugar ? "#eee0ba" : "#fffbea"}
        stroke="#b8a98b"
      />{/if}
  {/each}
{/snippet}
<!-- The turned wooden mill from BeefStew, positioned over this recipe's pan or board. -->
{#snippet mill(
  t: number,
  x: number,
  y: number,
  targetY: number,
  spread: number,
  targets?: number[][],
)}
  {@const twist = Math.sin(t * Math.PI * 7)}
  {#if t > 0 && t < 1}<g
      transform="translate({x + 8 * twist} {y +
        1.6 * twist}) rotate(-7) scale(.78)"
      opacity={ease(t, 0, 0.07) - ease(t, 0.86, 1)}
    >
      <path
        d="M-9 -34Q-12 -27 -7 -23Q-5 -15 -10 -10Q-14 -7 -12 0Q0 5 12 0Q13 -6 9 -10Q5 -16 8 -23Q12 -29 9 -34Z"
        fill="#895c3f"
      /><path
        d="M-10 -9q10 4 20 0m-21 7q11 4 22 0"
        fill="none"
        stroke="#bf8d60"
      />
      <g transform="scale({0.91 + 0.09 * Math.cos(t * Math.PI * 7)} 1)"
        ><path
          d="M-10 -32Q-17 -38 -10 -45Q0 -53 10 -46Q17 -41 11 -33Q1 -29 -10 -32Z"
          fill="#ad7a50"
        /><path
          d="M{-5 + 3 * twist} -43q-4 3 -2 7"
          fill="none"
          stroke="#d8aa77"
          stroke-width="2.2"
        /></g
      ><path d="M-2 -48v-3h5v3m-7 16q9 2 18 0" fill="#bdc7ba" />
    </g>{/if}
  {#each flecks as d (d.i)}
    {@const at = 0.09 + 0.022 * d.i}
    {@const f = part(t, at, at + 0.24)}
    {@const site = targets?.[(d.i + 2) % targets.length]}
    {#if f > 0 && (site || f < 1)}<ellipse
        cx={mix(
          x + 8 * Math.sin(at * Math.PI * 7),
          site ? site[0] + 8 * d.x : x + spread * d.x,
          f,
        )}
        cy={mix(y + 3, site ? site[1] - 5 - 3 * d.y : targetY + 7 * d.y, f * f)}
        rx="1.45"
        ry="1.05"
        fill="#463629"
        stroke="none"
      />{/if}
  {/each}
{/snippet}
{#snippet stewSurface(level: number, rich: number)}
  <ellipse
    rx={76 + 17 * level}
    ry={14 + 8 * level}
    cy={4 * (1 - level)}
    fill={`hsl(${37 - 11 * rich} ${46 + 3 * rich}% ${58 - 21 * rich}%)`}
    stroke="#a47a4f"
    stroke-width="1.1"
  />
  <path
    d="M-70 -3q8 -5 21 -5m65 25q12 1 24 -3m16 -17 13 3"
    fill="none"
    stroke={rich > 0.5 ? "#bc8b5a" : "#e5c992"}
    stroke-width="1.35"
  />
{/snippet}
