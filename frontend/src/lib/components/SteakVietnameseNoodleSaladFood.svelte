<svelte:options namespace="svg" />

<script module lang="ts">
  import NoodleNest from "./NoodleNest.svelte";
  import { carrotRibbon } from "./JamaicanSteamedCabbageFood.svelte";
  import { bowl } from "./ZucchiniKitchen.svelte";
  import { steak } from "./SteakDianeFood.svelte";
  import { cutPiece } from "./SpaghettiAllaPuttanescaFood.svelte";
  export {
    noodle,
    cabbage,
    onion,
    chilliSlice,
    ingredient,
    dressing,
    sliceDefs,
    steakSlice,
  };
  type Kind = "noodle" | "carrot" | "cabbage" | "onion" | "chilli";
  function pieces(kind: Kind, count: number, phase: number) {
    return Array.from({ length: count }, (_, i) => {
      const a = i * 2.4 + phase,
        r = Math.sqrt((i + 0.5) / count);
      return {
        kind,
        i,
        key: kind + i,
        x: r * Math.cos(a),
        y: r * Math.sin(a),
        a: ((i * 53 + phase * 51) % 66) - 33,
      };
    });
  }
  export const noodles = pieces("noodle", 8, 0.4);
  export const veg = [
    ...pieces("cabbage", 17, 1.1),
    ...pieces("carrot", 12, 2.4),
    ...pieces("onion", 17, 0.58),
  ];
  export const salad = [...noodles, ...veg, ...pieces("chilli", 8, 3.8)];
  export type Bit = (typeof salad)[number];
  export const specks = pieces("chilli", 16, 1.8);
  export const edges = [-39, -30, -22, -14, -6, 2, 10, 18, 26, 38];
  export const starts = edges.slice(0, -1);
  // The cut faces track the thickness of the fillet, tapering at its ends.
  const top = [0, -10, -15, -17, -17, -16, -16, -16, -13];
  const bottom = [0, 12, 16, 18, 18, 17, 18, 18, 15];
</script>

{#snippet noodle(bend = 1)}
  <g style="filter:sepia(.38) saturate(.9) brightness(.84)"
    ><NoodleNest {bend} /></g
  >
{/snippet}
{#snippet cabbage(i: number)}
  <path
    d="M-16 1 q3 -4 7 -3 t8 -.5 q5 -2 8 -.3 t9 -2.2 q-3 5 -8 4.7 t-8 1 q-6 2 -10 .2 t-6 2Z"
    fill={i % 3 ? "#c3d58c" : "#f2edbf"}
    stroke={i % 3 ? "#89a260" : "#c5c58c"}
    stroke-width=".9"
  />
{/snippet}
{#snippet onion(light: boolean)}
  <ellipse
    rx="4.3"
    ry="2.9"
    fill="none"
    stroke={light ? "#93a473" : "#41683e"}
    stroke-width="2.7"
  />
  <ellipse
    rx="4.3"
    ry="2.9"
    fill="none"
    stroke={light ? "#e7ebc2" : "#91b963"}
    stroke-width="1.5"
  />
{/snippet}
{#snippet chilliSlice(i: number)}
  <path
    d="M-5 -2 Q-1 4 5 -1 L5 1 Q-.5 7 -6 0Z"
    fill={i % 2 ? "#ee7147" : "#ce4937"}
    stroke="#a5422f"
    stroke-width=".8"
  />
{/snippet}
{#snippet ingredient(b: Bit)}
  {#if b.kind === "noodle"}{@render noodle()}
  {:else if b.kind === "carrot"}{@render carrotRibbon(b.i)}
  {:else if b.kind === "cabbage"}{@render cabbage(b.i)}
  {:else if b.kind === "onion"}{@render onion(b.i % 4 === 0)}
  {:else}{@render chilliSlice(b.i)}{/if}
{/snippet}
{#snippet dressing(
  juice: number,
  dark: number,
  aromatics: number,
  stir: number,
  left = 1,
)}
  {@render bowl()}
  {#if juice > 0 && left > 0}
    {@const r = Math.sqrt(juice * left)}
    <g transform="scale({r})">
      <ellipse
        rx="63"
        ry="13"
        fill={`hsl(${65 - 27 * dark} ${52 + 9 * dark}% ${72 - 15 * dark}%)`}
        stroke="#ab965a"
        stroke-width="1"
      />
      {#each specks as b (b.i)}
        {#if aromatics > b.i / specks.length}
          <g
            transform="translate({b.x * (13 + 40 * stir)} {b.y *
              (3 + 7 * stir)}) rotate({b.a + 60 * stir}) scale(.7)"
          >
            {#if b.i % 2}{@render cutPiece(
                "garlic",
                b.i,
              )}{:else}{@render chilliSlice(b.i)}{/if}
          </g>
        {/if}
      {/each}
    </g>
  {/if}
{/snippet}
{#snippet sliceDefs(id: string)}
  <defs>
    <g id="{id}-fillet">{@render steak(1, 1)}</g>
    {#each starts as left, i (left)}<clipPath id="{id}-cut{i}"
        ><rect
          x={left}
          y="-24"
          width={edges[i + 1] - left}
          height="48"
        /></clipPath
      >{/each}
  </defs>
{/snippet}
{#snippet steakSlice(id: string, i: number, face: number)}
  <use href="#{id}-fillet" clip-path="url(#{id}-cut{i})" />
  {#if i < starts.length - 1 && face > 0}
    {@const x = edges[i + 1]}
    <path
      d="M{x - 0.2} {top[i + 1]} q{2.8 * face} .5 {3.1 * face} 4 v{bottom[
        i + 1
      ] -
        top[i + 1] -
        5} q0 2 {-3.1 * face} 1Z"
      fill="#d68f86"
      stroke="#845447"
      stroke-width=".7"
    />
    <path
      d="M{x + 1.3 * face} {top[i + 1] + 4}v{bottom[i + 1] - top[i + 1] - 9}"
      stroke="#f1b5a7"
      stroke-width={face}
    />
  {/if}
{/snippet}
