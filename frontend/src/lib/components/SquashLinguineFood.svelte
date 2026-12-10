<svelte:options namespace="svg" />

<script module lang="ts">
  import { jug } from "./AjiFood.svelte";
  import { measuringCup } from "./CarbonaraFood.svelte";
  import { vegetable } from "./RoastedPumpkinWithFetaFood.svelte";
  import { bowl, mix } from "./ZucchiniKitchen.svelte";
  export { ribbons, sage, waterMeasure, sauceJug, oilDish };
  export const water = "#c5c6a6",
    sauce = "#ed993c";
  export const leaves = [
    [-49, -10, -20],
    [-5, -15, 14],
    [43, -8, -21],
    [-48, 11, 19],
    [-5, 9, -14],
    [40, 12, 16],
  ];
  // Each flat noodle keeps its own length and control points as it bends into the pot.
  const strands = Array.from({ length: 14 }, (_, i) => {
    const radius = 0.68 + (i % 5) * 0.069;
    const points = Array.from({ length: 10 }, (_, j) => {
      const a = i * 2.35 + j * 0.85;
      return {
        x: 57 * radius * Math.cos(a) + 4 * Math.sin(i + j),
        y: 13 * radius * Math.sin(a) - 3 * Math.floor(i / 5),
        rawX: (i - 6) * 2.1 + j * (i - 7) * 0.23,
        rawY: -j * (7.8 + (i % 3) * 0.13),
      };
    });
    const full =
      "M" +
      points.map((q, j) => (j === 1 ? "C" : "") + q.x + " " + q.y).join(" ");
    return { i, points, full };
  });
  function bend(s: (typeof strands)[number], soft: number) {
    return soft === 1
      ? s.full
      : "M" +
          s.points
            .map(
              (q, j) =>
                (j === 1 ? "C" : "") +
                mix(q.rawX, q.x, soft) +
                " " +
                mix(q.rawY, q.y, soft),
            )
            .join(" ");
  }
  const jugChunks = [
    [-10, 22, 0],
    [7, 23, 0],
    [0, 13, 2],
    [-13, 9, 0],
    [11, 8, 0],
    [-6, 0, 0],
    [7, -2, 2],
    [0, -9, 0],
  ];
</script>

{#snippet ribbons(soft = 1, coated = 0)}
  <g fill="none" stroke-linecap="butt">
    {#each strands as s (s.i)}
      {@const d = bend(s, soft)}
      <path
        {d}
        stroke={`hsl(${41 - 16 * coated} 67% ${52 - 8 * coated}%)`}
        stroke-width="4.7"
      />
      <path
        {d}
        stroke={`hsl(${46 - 14 * coated} ${77 + 12 * coated}% ${77 - 13 * coated + (s.i % 3) * 1.6}%)`}
        stroke-width="3.15"
      />
    {/each}
  </g>
{/snippet}

{#snippet sage(crisp: number)}
  <g transform="scale({1 - 0.1 * crisp} {1 - 0.12 * crisp})">
    <path
      d="M-16 1 q3 0 5 -1 C-10 -4 -7 -7 -3 -6 l2 -1.3 2 1 Q8 -8 16 -1 C14 2 11 4 8 4 l-2 2 -2 -.4 Q-4 9 -10 3Z"
      fill={`hsl(${115 - 40 * crisp} ${18 + 15 * crisp}% ${57 - 26 * crisp}%)`}
      stroke={`hsl(${107 - 40 * crisp} 28% ${34 - 12 * crisp}%)`}
      stroke-width="1.3"
    />
    <path
      d="M-15 1 Q-3 1 13 -1 M-6 .6 l3 -4 M-2 1 l4 3 M2 -.1 l4 -3 M6 -.4 l3 2"
      fill="none"
      stroke={`hsl(${95 - 26 * crisp} 32% ${79 - 25 * crisp}%)`}
      stroke-width="1.15"
    />
    {#if crisp > 0}<path
        d="M8 3 q5 -2 8 -4 l-2 3 -5 3Z"
        fill="#8c803d"
        stroke="none"
        opacity={crisp}
      />{/if}
  </g>
{/snippet}

{#snippet waterMeasure(level: number, showAmount: number)}
  <g class="water-cup">{@render measuringCup(level, water)}</g>
  {#if showAmount > 0}
    <text
      x="4"
      y="-32"
      opacity={showAmount}
      text-anchor="middle"
      fill="#fff3d4"
      stroke="#303236"
      stroke-width="2.5"
      paint-order="stroke"
      font-family="system-ui,sans-serif"
      font-size="17"
      font-weight="700">400 ml</text
    >
  {/if}
{/snippet}

{#snippet oilDish(level: number)}
  <g transform="scale(.47 .46)"
    >{@render bowl()}
    {#if level > 0}<ellipse
        rx={57 * Math.sqrt(level)}
        ry={11 * Math.sqrt(level)}
        fill="#d5b44f"
        stroke="#b4953c"
      /><path
        d="M-25 -3 q9 -3 20 -2"
        fill="none"
        stroke="#f8e394"
        opacity={level}
      />{/if}
  </g>
{/snippet}

{#snippet sauceJug(
  id: string,
  level: number,
  blended: number,
  spin = 0,
  tilt = 0,
  addedWater = 1,
)}
  {@const slope = -Math.tan((tilt * Math.PI) / 180)}
  {@const h = Math.max(32 - (48 + 12 * addedWater) * level, -44 + 39 * slope)}
  {@render jug(0, 0, 0)}
  <clipPath id="{id}-glass"
    ><path d="M-37 -42 H27 L21 31 Q5 37 -17 32 L-27 -31Z" /></clipPath
  >
  <g clip-path="url(#{id}-glass)">
    {#if level > 0}
      <path
        d="M-42 {h - 42 * slope} L32 {h + 32 * slope} V180 H-42Z"
        fill={water}
        opacity={addedWater}
        stroke="none"
      />
      <path
        d="M-42 {h - 42 * slope} L32 {h + 32 * slope} V180 H-42Z"
        fill={sauce}
        opacity={blended}
        stroke="none"
      />
      {#if blended < 1}
        {#each jugChunks as c, i (c)}
          <g
            transform="translate({c[0] * Math.cos(spin * 0.63) +
              2 * Math.sin(i + spin) * blended} {c[1] +
              2 * blended * Math.sin(i + spin)}) rotate({i * 31 +
              spin * 9}) scale({0.96 * (1 - blended)})"
            >{@render vegetable(c[2], 1)}</g
          >
        {/each}
      {/if}
      <path
        d="M-40 {h - 40 * slope} L29 {h + 29 * slope}"
        stroke="#ffe0a6"
        stroke-width="2.1"
        opacity={Math.max(addedWater, blended)}
      />
      {#if spin > 0 && tilt === 0}<path
          d="M-15 {h + 4} q8 4 23 0 m-19 4 q7 3 14 0"
          fill="none"
          stroke="#fad199"
          stroke-width="1.4"
          opacity={0.45 + 0.23 * Math.cos(spin)}
        />{/if}
    {/if}
  </g>
  <path
    d="M-23 -21 l4 44 M16 -20 h6 m-6 10 h5 m-5 10 h4.8 m-6 10 h5.2"
    fill="none"
    stroke="#eff2dd"
    stroke-width="1.4"
  />
{/snippet}

<style>
  .water-cup :global(text) {
    display: none;
  }
</style>
