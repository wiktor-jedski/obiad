<svelte:options namespace="svg" />

<script module lang="ts">
  import ChickenBreast from "./ChickenBreast.svelte";
  import { drumstick } from "./BakedChickenDrumsticksWithPotatoesFood.svelte";
  import { thigh } from "./PolloEnSalsaFood.svelte";
  import { morsel } from "./BeefBourguignonFood.svelte";
  import { sprig } from "./BeefPumpkinStewFood.svelte";
  import { rosemary } from "./BakedGiltheadBreamFood.svelte";
  import { bay } from "./OssobucoFood.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  export { chicken, lardon, mushroom, bouquet, platter, garlic, pool, piece };
  // Two legs, four thighs, two breasts. Coordinates are relative to the cooking surface.
  export const joints = [
    [-62, -4, -12],
    [49, 8, -12],
    [-34, -10, -15],
    [27, -11, 11],
    [-26, 9, -3],
    [72, -3, 17],
    [-2, -10, 5],
    [6, 12, 8],
  ];
  export const shallots = Array.from({ length: 12 }, (_, i) => [
    -71 + (i % 6) * 27 + (i > 5 ? 5 : 0),
    i < 6 ? -9 + 3 * (i % 2) : 8 - 4 * (i % 2),
  ]);
  export const bacon = Array.from({ length: 18 }, (_, i) => [
    -66 + (i % 6) * 25 + (i % 2) * 2,
    -14 + 14 * Math.floor(i / 6) + (i % 3) * 1.6,
  ]);
  export const caps = [
    [-64, 2, 1],
    [-29, -12, 0],
    [6, -8, 1],
    [48, -14, 0],
    [62, 3, 1],
    [26, 12, 1],
    [-40, 12, 0],
    [-8, 10, 1],
    [31, -1, 1],
  ];
  export const herbs = Array.from({ length: 29 }, (_, i) => {
    const a = i * 2.4,
      r = Math.sqrt((i + 0.5) / 29);
    return [78 * Math.cos(a) * r, 20 * Math.sin(a) * r, i * 31];
  });
  export const bites = [
    ...bacon.map((pt, i) => ({ kind: "bacon", pt, i })),
    ...shallots.map((pt, i) => ({ kind: "shallot", pt, i })),
  ];
</script>

{#snippet chicken(id: string, i: number, brown: number, braise = 0, flip = 0)}
  {#if i < 2}<g transform="scale(.60)"
      >{@render drumstick(id, 0, brown, flip > 0.5)}</g
    >
  {:else if i < 6}
    {@render thigh(brown, braise, flip)}
    {#if brown < 1}<g opacity={1 - brown}>
        <path
          d="M-19 2q2-6 10-10q10-6 19-2q10 3 10 8q-2 6-14 9q-15 5-23-1Z"
          fill="#e1a293"
          stroke="#bc8276"
          stroke-width="1"
        />
        <path
          d="M-15 2q6-7 14-8m-8 10q8-7 17-8m-4 9 9-5"
          fill="none"
          stroke="#f3c6b5"
          stroke-width="1.5"
        />
      </g>{/if}
  {:else}<g transform="scale(.46) translate(-153 -122)"
      ><ChickenBreast />{#if brown > 0}<g opacity={brown}
          ><ChickenBreast cooked /></g
        >{/if}</g
    >{/if}
  {#if braise > 0}<g opacity={braise * 0.86} stroke="none"
      ><path
        d="M-15 -1q6 -7 14 -5q9 -1 12 4q-5 2 -12 1q-7 0 -12 4q-5 0 -2 -4Z"
        fill="#844832"
      /><path
        d="M-12 -1q5 -3 9 -3"
        stroke="#d8a16b"
        fill="none"
        stroke-width="1.5"
      /></g
    >{/if}
{/snippet}
{#snippet lardon(brown: number)}
  <path
    d="M-7 -3q3 -1 6 0l6 -1l2 5l-4 3l-9 -1Z"
    fill={`hsl(${9 + 11 * brown} 49% ${69 - 35 * brown}%)`}
    stroke="#884a39"
    stroke-width="1.1"
  />
  <path
    d="M-6 0q2 -1 5 .4t7 -.4"
    fill="none"
    stroke={`hsl(35 60% ${88 - 32 * brown}%)`}
    stroke-width="1.8"
  />
{/snippet}
{#snippet garlic(i: number, brown = 0)}
  <path
    transform="rotate({i * 33})"
    d="M-2.7 -.8L-.5 -2.7 2.4 -1.5 2 1.8 -.8 2.3 -2.6 .8Z"
    fill={`hsl(42 69% ${87 - 17 * brown}%)`}
    stroke="#ac8c61"
    stroke-width=".65"
  />
{/snippet}
{#snippet piece(kind: string, i: number, brown: number)}
  {#if kind === "bacon"}{@render lardon(brown)}{:else}<g
      transform="rotate({i * 38})">{@render morsel("shallot", i, brown)}</g
    >{/if}
{/snippet}
{#snippet mushroom(half: boolean, brown: number)}
  {#if half}
    <path
      d="M-11 0 Q-12 -8 -5 -12 Q3 -16 10 -8 L12 -2 Q11 1 5 1 L7 6 Q4 9 0 7 L-2 2 Q-9 4 -11 0Z"
      fill={`hsl(${35 - 8 * brown} 48% ${83 - 25 * brown}%)`}
      stroke="#825c43"
      stroke-width="1.4"
    />
    <path
      d="M-10 -.4 Q-12 -7 -5 -12 Q3 -16 10 -8 L12 -3 Q6 -10 .5 -10 Q-6 -9 -10 -.4Z"
      fill={brown > 0.5 ? "#996034" : "#996f52"}
      stroke="none"
    /><path
      d="M-8 -.6q4 -4 7 -3m3 -.4q4 -3 7 -.7m-7 4 2 5"
      fill="none"
      stroke="#ad8461"
      stroke-width="1.3"
    />
  {:else}{@render morsel("cap", 0, brown)}{/if}
{/snippet}
{#snippet bouquet(gather: number, tie: number, wilt = 0)}
  {#each [0, 1, 2, 3, 4, 5, 6] as i (i)}
    <g
      transform="translate({mix(i < 3 ? -30 : i < 5 ? 2 : 34, 0, gather)} {mix(
        -16 + (i % 3) * 15,
        (i - 3) * 1.3,
        gather,
      )}) rotate({mix(((i % 3) - 1) * 12, (i - 3) * 5, gather)})"
    >
      {#if i < 3}{@render sprig(wilt)}{:else if i < 5}<g transform="scale(.71)"
          >{@render rosemary(wilt)}</g
        >{:else}{@render bay()}{/if}
    </g>
  {/each}
  {#if tie > 0}<path
      d="M-6 -9q5 7 3 18m2 -18q4 8 3 18m-5 -2q-15 9 -16 4q-1 -5 16 -4q9 -8 12 -5q1 5 -12 6l12 6"
      pathLength="1"
      stroke-dasharray="{tie} 2"
      fill="none"
      stroke="#765b39"
      stroke-width="3.5"
    /><path
      d="M-6 -9q5 7 3 18m2 -18q4 8 3 18m-5 -2q-15 9 -16 4q-1 -5 16 -4q9 -8 12 -5q1 5 -12 6l12 6"
      pathLength="1"
      stroke-dasharray="{tie} 2"
      fill="none"
      stroke="#f1d7a2"
      stroke-width="1.9"
    />{/if}
{/snippet}
{#snippet platter()}
  <g transform="scale(1.38 1.67)">{@render plate()}</g>
{/snippet}
{#snippet pool(level: number, rich: number)}
  {#if level > 0}<g transform="scale({Math.sqrt(level)})"
      ><ellipse
        rx="91"
        ry="21.8"
        fill={`hsl(${345 + 24 * rich} 44% ${34 - 12 * rich}%)`}
        stroke="#663931"
        stroke-width="1.1"
      /><path
        d="M-78 -3q12 -7 29 -8m55 28q24 1 44 -4m19 -18 7 2"
        stroke={rich > 0.55 ? "#b4775e" : "#c47b85"}
        fill="none"
        stroke-width={1.3 + rich}
      /></g
    >{/if}
{/snippet}
