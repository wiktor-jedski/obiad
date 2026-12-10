<svelte:options namespace="svg" />

<script module lang="ts">
  import { cap } from "./BigosFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { measuringCup } from "./CarbonaraFood.svelte";
  import { bowl, mix, ease } from "./ZucchiniKitchen.svelte";
  export {
    chestnut,
    wildCap,
    porcini,
    bit,
    spoonful,
    jugPour,
    saucePour,
    leaf,
    cylinder,
    spiral,
    pinwheel,
    garnish,
  };
  export const cream = "#ddbd88",
    sauce = "#c9aa83",
    broth = "#855e42";
  const flecks = sites(13);
  export const positions = [
    [-60, -9],
    [0, -14],
    [60, -9],
    [-61, 13],
    [0, 16],
    [61, 13],
  ];
</script>

{#snippet saucePour(
  t: number,
  x: number,
  y: number,
  targetX: number,
  targetY: number,
  half: boolean,
)}
  {@const tilt = ease(t, 0.04, 0.22) - ease(t, 0.72, 0.92)}
  {@const dose = ease(t, 0.21, 0.73)}
  {@const level = half ? 1 - 0.5 * dose : 0.5 * (1 - dose)}
  {@const flow = ease(t, 0.2, 0.27) - ease(t, 0.67, 0.75)}
  {@const exit = ease(t, 0.82, 1)}
  {#if flow > 0}<path
      d="M{x} {y}Q{x - 4} {y + 10} {targetX} {targetY}"
      fill="none"
      stroke={sauce}
      stroke-width={6 * flow}
    />{/if}
  <g
    transform="translate({x + (half ? 32 : 78) * exit} {y -
      (half ? 6 : 42) * exit}) rotate({-47 * tilt}) scale(.55) translate(71 0)"
    opacity={half ? 1 : 1 - exit}
  >
    {@render bowl()}{#if level > 0}<ellipse
        rx={63 * Math.sqrt(level)}
        ry={13 * Math.sqrt(level)}
        fill={sauce}
        stroke="#b29472"
        stroke-width="1"
      />{/if}
  </g>
{/snippet}

<!-- Shelled roasted sweet chestnut: ridged kernel and the brown creases of pellicle. -->
{#snippet chestnut()}
  <path
    d="M-23 4Q-23 -7 -12 -13Q-5 -15 -2 -23Q3 -18 13 -15Q24 -10 23 3Q24 14 14 19Q2 24 -14 18Q-22 14 -23 4Z"
    fill="#d49b5c"
    stroke="#805438"
    stroke-width="1.7"
  />
  <path
    d="M-2 -18Q2 -9 -5 -5Q-11 0 -7 8M9 -12Q4 -6 9 -3Q14 2 10 11M-15 -6Q-20 1 -16 8M0 16l-2 -5"
    fill="none"
    stroke="#a57144"
    stroke-width="2.3"
  />
  <path
    d="M-17 2Q-17 -5 -12 -9M1 -11l-2 4M15 -7l3 5M-10 13q3 3 6 3"
    fill="none"
    stroke="#f2c887"
    stroke-width="2.4"
  />
{/snippet}
{#snippet wildCap(i: number)}
  {#if i % 2 === 0}{@render cap()}
  {:else}<g stroke="#9b6935" stroke-width="1.5">
      <path
        d="M-20 -9Q-14 3 -5 5L-9 19Q-7 23 0 21L6 4Q15 1 22 -13L9 -10Z"
        fill="#e6b968"
      />
      <path
        d="M-20 -9q-8 -8 0 -9q4 -5 11 -1q6 4 14 -3q8 -5 11 1q14 -2 9 6q-4 9 -15 10q-12 5 -19 -1Z"
        fill="#e6a848"
      />
      <path
        d="M-17 -13q6 2 10 -1t11 -.7q8 1 14 -4M-13 -6q9 3 11 13m0 -12q3 3 2 10m12 -14q-10 6 -10 16"
        fill="none"
        stroke="#c78b3f"
      />
    </g>{/if}
{/snippet}
{#snippet porcini(i: number, wet: number)}
  <g
    transform="rotate({(i % 3) * 9 - 9}) scale({0.78 + 0.22 * wet} {0.72 +
      0.28 * wet})"
    stroke-width="1.4"
  >
    <path
      d="M-20 3Q-23 -7 -14 -11L-6 -15Q4 -19 13 -12L19 -8Q23 -1 16 1L7 -1L4 6L7 12Q8 16 1 18L-9 16Q-11 12 -6 7L-4 2Q-12 2 -16 6Z"
      fill={`hsl(27 37% ${55 - 18 * wet}%)`}
      stroke="#684630"
    />
    <path
      d="M-17 -1q8 -8 14 -6q7 -5 17 2M-2 9l2 -7M-9 -10l4 -2"
      fill="none"
      stroke={`hsl(35 42% ${72 - 15 * wet}%)`}
    />
  </g>
{/snippet}
{#snippet bit(kind: "nut" | "wild" | "wet", i: number, cook = 0)}
  <g
    transform="rotate({((i % 3) - 1) * 15}) scale({i % 2 ? 1 : -1} 1)"
    stroke-width=".9"
  >
    {#if kind === "nut"}<path
        d="M-6 0l2 -4 5 -1 5 4 -2 4 -7 1Z"
        fill="#dab479"
        stroke="#9b7049"
      /><path d="m-4 -1 3 -2 4 1 -2 3Z" fill="#f2d394" stroke="none" />
    {:else}<path
        d="M-8 1q1 -6 6 -7l6 1 4 5 -3 4 -6 1Z"
        fill={kind === "wet"
          ? "#78503a"
          : `hsl(${i % 3 ? 32 : 40} 44% ${65 - 14 * cook}%)`}
        stroke="#78573d"
      />
      <path
        d="m-6 1 5 -3 5 -.8 -2 5 -5 1Z"
        fill={kind === "wet" ? "#b18c64" : `hsl(38 48% ${82 - 14 * cook}%)`}
        stroke="none"
      />{/if}
  </g>
{/snippet}
{#snippet spoonful()}
  <path
    d="M-19 2q-4 -5 3 -8q1 -6 9 -5q6 -5 11 0q8 -2 13 3q7 1 6 8q-8 8 -20 7q-14 2 -22 -5Z"
    fill="#8c684b"
    stroke="#70503a"
    stroke-width="1.2"
  />
  {#each flecks as f (f.i)}<g
      transform="translate({16 * f.x} {-2 +
        6 * f.y}) rotate({f.angle}) scale(.54)"
      >{@render bit(
        f.i % 4 === 0 ? "nut" : f.i % 3 ? "wild" : "wet",
        f.i,
        1,
      )}</g
    >{/each}
{/snippet}
<!-- Rotate about the jug's spout so the stream remains attached as it tips. -->
{#snippet jugPour(
  t: number,
  x: number,
  y: number,
  destX: number,
  destY: number,
  color: string,
  size = 0.78,
  remaining = 0,
)}
  {@const tilt = ease(t, 0.03, 0.22) - ease(t, 0.76, 0.95)}
  {@const flow = ease(t, 0.2, 0.27) - ease(t, 0.71, 0.79)}
  {@const level = mix(0.88, remaining, ease(t, 0.23, 0.74))}
  {#if flow > 0}<path
      d="M{x} {y}Q{x - 4} {y + 8} {destX} {destY}"
      fill="none"
      stroke={color}
      stroke-width={5.5 * flow}
    />{/if}
  <g
    transform="translate({x} {y}) rotate({-68 *
      tilt}) scale({size}) translate(27 25)"
    >{@render measuringCup(level, color)}</g
  >
{/snippet}
{#snippet leaf(i: number, crisp = 0)}
  <g transform="scale({i % 2 ? -1 : 1} 1)" stroke-width="1">
    <path
      d="M-12 3Q-6 -8 3 -8Q10 -8 15 -1Q8 7 0 7Q-8 8 -12 3Z"
      fill={`hsl(${105 - 24 * crisp} ${19 + 5 * crisp}% ${53 - 14 * crisp}%)`}
      stroke="#526849"
    />
    <path
      d="M-14 4q12 -3 23 -6M-6 2l3 -4m3 3 4 3m-1 -4 3 -4"
      stroke={crisp > 0.5 ? "#9b9d65" : "#c3cdb3"}
      fill="none"
    />
  </g>
{/snippet}
{#snippet spiral()}
  <ellipse rx="18" ry="13" fill="#805c43" stroke="#bb9450" stroke-width="2" />
  <path
    d="M-17 2C-20 -13 8 -18 17 -4C24 10 -1 17 -10 7C-19 -3 -5 -12 6 -7C16 -3 11 7 2 7C-5 7 -8 0 -2 -2Q3 -5 4 0"
    fill="none"
    stroke="#f6d88e"
    stroke-width="3.4"
  />
  <path
    d="m-10 -6 2 -.6m12 16 2 -.5m2 -16 2 1m-12 8 2 1"
    stroke="#d5b489"
    fill="none"
    stroke-width="1.9"
  />
{/snippet}
<!-- Cylinder on its side; turning it through a quarter turn exposes the cut spiral on top. -->
{#snippet cylinder(length: number)}
  <path
    d="M{-length / 2} -13H{length / 2}V13H{-length / 2}Q{-length / 2 -
      9} 1 {-length / 2} -13Z"
    fill="#f3d288"
    stroke="#b68c4b"
    stroke-width="1.45"
  />
  <path
    d="M{-length / 2 + 2} -8q{length * 0.45} -4 {length - 4} 0M{-length / 2 +
      3} 8l{length - 7} 1"
    fill="none"
    stroke="#e3b969"
    stroke-width="1.65"
  />
  <g transform="translate({length / 2} 0) scale(.43 1)">{@render spiral()}</g>
{/snippet}
{#snippet pinwheel(
  i: number,
  extra: number,
  coating: number,
  baked: number,
  golden = 0,
)}
  <g transform="rotate({((i % 3) - 1) * 3})" stroke-width="1.4">
    <path
      d="M-19 -7Q-19 0 -17 13Q-15 20 1 21Q18 19 19 13L20 -6Z"
      fill={`hsl(41 70% ${76 - 6 * baked}%)`}
      stroke="#b38c51"
    />
    <path
      d="M-16 -2l2 13m5 -8 1 12m21 -17 -1 12"
      stroke="#e1b969"
      fill="none"
    />
    <g transform="translate(0 -7) scale(1.09 .78)">{@render spiral()}</g>
    {#if extra > 0}<g
        transform="translate(-1 -8) scale({0.49 * extra} {0.59 * extra})"
        >{@render spoonful()}</g
      >{/if}
    {#if coating > 0}<g opacity={coating}>
        <path
          d="M-19 -6q1 -6 10 -9q9 -3 13 0q3 2 0 4q-5 3 -8 3q-5 1 -5 5v8q0 5 -3 4q-3 -1 -2 -5v-6q-5 0 -5 -4Z M6 -12q9 -2 13 4q2 4 -2 6q-2 2 -2 7q-2 3 -3 -1v-8q0 -2 -5 -3Z"
          fill={baked > 0.5 ? "#c7a773" : sauce}
          stroke="#b48f63"
          stroke-width=".8"
        />
        <path
          d="M-17 -7q3 -4 9 -5m23 6 2 1"
          fill="none"
          stroke="#f1ddba"
          stroke-width="1.8"
        />
      </g>{/if}
    {#if golden > 0}{@render garnish(i, golden - 1)}{/if}
  </g>
{/snippet}
{#snippet garnish(i: number, crisp: number)}
  <g transform="translate(4 -11) rotate({i % 2 ? 18 : -22}) scale(.67)"
    >{@render leaf(i, crisp)}</g
  >
  {#each flecks as f (f.i)}<path
      transform="translate({15 * f.x} {-6 + 7 * f.y}) rotate({f.angle})"
      d="m-1.6 0 1.2 -1.6 2 .3 .7 1.8 -2.6 .8Z"
      fill={`hsl(${40 - 8 * crisp} 67% ${78 - 25 * crisp + (f.i % 3) * 3}%)`}
      stroke={crisp > 0.4 ? "#a2733b" : "#c6a575"}
      stroke-width=".5"
    />{/each}
{/snippet}
