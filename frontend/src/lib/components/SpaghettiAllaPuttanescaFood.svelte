<svelte:options namespace="svg" />

<script module lang="ts">
  import { jug } from "./AjiFood.svelte";
  import { spaghetti } from "./CarbonaraFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { tomato } from "./RatatouilleFood.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";

  export { caper, chilli, cutPiece, tomatoJar, sauce, nest };
  export type Cut = "garlic" | "olive" | "caper" | "chilli";
  export const toppings = sites(33);
  export const parsley = sites(21);
  const tomatoes = [
    [-14, 18, -23],
    [7, 21, 30],
    [-9, -3, 23],
    [12, -4, -27],
    [0, -19, 73],
  ];
</script>

{#snippet caper()}
  <path
    d="M-7 0Q-7 -5 -1 -6Q3 -7 5 -4Q9 -1 6 3Q4 7 -1 6Q-7 6 -7 0Z"
    fill="#81934d"
    stroke="#455735"
    stroke-width="1.3"
  />
  <path
    d="M-3 -4Q2 -5 3 -2M-5 2q2 3 6 2"
    fill="none"
    stroke="#b0b975"
    stroke-width="1.1"
  />
  <path d="M5 -3l3 -2" fill="none" stroke="#576039" stroke-width="1.7" />
{/snippet}

{#snippet olivePiece(i: number)}
  {#if i % 2}
    <path
      d="M-6 -2q0 -5 7 -5q5 1 5 6q0 5 -5 7l-4 -3q5 -2 4 -5q-1 -2 -4 0Z"
      fill="#493746"
      stroke="#2e2933"
      stroke-width="1.2"
    />
    <path d="M-4 -3q3 -4 7 0" fill="none" stroke="#967c85" stroke-width="1.3" />
  {:else}
    <path
      d="M-6 -2q2 -5 8 -4l4 4l-3 6l-7 -1Z"
      fill="#4b3845"
      stroke="#2f2931"
      stroke-width="1.2"
    />
    <path d="M-5 -2l6 -3l3 2l-5 3Z" fill="#8b7378" stroke="none" />
  {/if}
{/snippet}

{#snippet chilli()}
  <path
    d="M-21 -3Q-16 -9 -5 -5T23 -4Q13 4 2 4Q-9 5 -18 2Z"
    fill="#9d4436"
    stroke="#68392d"
    stroke-width="1.2"
  />
  <path
    d="M-17 -3l4 2l3 -2l6 3l6 -1l6 1"
    fill="none"
    stroke="#ca6b49"
    stroke-width="1.3"
  />
  <path
    d="M-18 1l-4 -1l1 -3l-5 -4l2 -2l7 6Z"
    fill="#797b45"
    stroke="#655d3e"
    stroke-width="1"
  />
{/snippet}

{#snippet cutPiece(kind: Cut, i: number)}
  {#if kind === "olive"}{@render olivePiece(i)}
  {:else if kind === "caper"}
    <path
      d="M-4 -2q2 -4 6 -2l2 3l-3 4l-5 -1Z"
      fill={i % 2 ? "#82924e" : "#a9ad69"}
      stroke="#586642"
      stroke-width="1"
    />
    <path
      d="M-2 -1l2 -1m0 3l2 -1"
      stroke="#d5cb8b"
      fill="none"
      stroke-width="1.2"
    />
  {:else if kind === "chilli"}
    <path
      d="M-4 -2l3 -2l5 2l-1 5l-3 -1l1 -2l-4 1Z"
      fill="#a24633"
      stroke="#703a30"
      stroke-width="1"
    />
    {#if i % 2}<ellipse
        cx="2.6"
        cy="1.5"
        rx="1.5"
        ry="1"
        fill="#e9c585"
        stroke="none"
      />{/if}
  {:else}
    <path
      d="M-2.7 -1.5l2.9 -1.4l2.4 1.6l-.6 3l-4.1 .2Z"
      fill="#f2e5bd"
      stroke="#bfa475"
      stroke-width=".8"
    />
  {/if}
{/snippet}

<!-- The reusable blender jar stays the same when the tomatoes move from blender to pan. -->
{#snippet tomatoJar(level: number, puree: number, phase = 0)}
  {@render jug(0, 0, 0)}
  {#if level > 0}
    {@const surface = 32 - 56 * level}
    <path
      d="M{-17 - 11 * level} {surface} Q-3 {surface - 5} {20 +
        4 * level} {surface} L20 31 Q2 37 -17 33Z"
      fill="#c75842"
      stroke="#a84e39"
      stroke-width=".9"
    />
    <ellipse
      cx={1 - 2 * level}
      cy={surface}
      rx={18 + 7 * level}
      ry={2 + 2 * level}
      fill="#de7457"
      stroke="none"
    />
    {#if puree < 1}
      {#each tomatoes as xy, i (xy)}
        <g
          transform="translate({xy[0] * (1 - 0.64 * puree) +
            Math.sin(phase + i) * 2 * puree} {mix(
            xy[1],
            19,
            puree,
          )}) rotate({xy[2] + phase * 2}) scale({0.36 * (1 - puree)} {0.52 *
            (1 - puree)})"
          stroke="#b0533d">{@render tomato(1)}</g
        >
      {/each}
    {/if}
    <path
      d="M-18 {surface + 1}q14 5 31 0"
      stroke="#ec9978"
      stroke-width="1.4"
      fill="none"
    />
    <path
      d="M-16 9l2 16m30 -37h6m-7 10h6m-7 10h5"
      stroke="#e9e9dc"
      stroke-width="1.3"
      fill="none"
    />
  {/if}
{/snippet}

<!-- Positions are shared by the additions, stirred sauce, and sauce ladled onto the noodles. -->
{#snippet sauce(reduced: number, stir = 0, solids = true)}
  <ellipse
    rx={90 - 3 * reduced}
    ry={27 - 2 * reduced}
    fill={`hsl(${12 - 3 * reduced} 57% ${48 - 7 * reduced}%)`}
    stroke="#963e31"
    stroke-width="1.4"
  />
  <g fill="none" stroke="#e57a52" stroke-width="2.2">
    <path d="M-69 1q14 -10 36 -11m49 25q23 0 42 -10" /><path
      d="M-30 6q14 9 29 5m31 -22q13 -2 22 1"
    />
  </g>
  {#if solids}
    {#each toppings as s (s.i)}
      {@const a = Math.sin(stir * Math.PI * 4) * 0.36}
      <g
        transform="translate({76 *
          (s.x * Math.cos(a) - s.y * Math.sin(a))} {20 *
          (s.y * Math.cos(a) + s.x * Math.sin(a))}) rotate({s.angle +
          21 * Math.sin(stir * 12)}) scale(.72)"
      >
        {@render cutPiece(
          s.i % 6 < 3 ? "olive" : s.i % 6 < 5 ? "caper" : "chilli",
          s.i,
        )}
      </g>
    {/each}
  {/if}
{/snippet}

{#snippet nest(id: string, coat: number)}
  <g transform="translate(0 1) scale(1.05 1.08)">{@render spaghetti()}</g>
  {#if coat > 0}
    <clipPath id={id + "-spread"}
      ><ellipse
        cx={-19 * (1 - coat)}
        rx={80 * Math.sqrt(coat)}
        ry={24 * Math.sqrt(coat)}
      /></clipPath
    >
    <g clip-path={"url(#" + id + "-spread)"}>
      <g transform="scale(.73 .61)">{@render sauce(0.95, 0, false)}</g>
      <g
        transform="translate(0 -2) scale(.99 1.04)"
        filter={"url(#" + id + "-tomato)"}>{@render spaghetti()}</g
      >
      {#each toppings as s (s.i)}
        <g
          transform="translate({54 * s.x} {11 * s.y -
            1}) rotate({s.angle}) scale(.55)"
          >{@render cutPiece(
            s.i % 6 < 3 ? "olive" : s.i % 6 < 5 ? "caper" : "chilli",
            s.i,
          )}</g
        >
      {/each}
    </g>
  {/if}
{/snippet}
