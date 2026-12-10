<svelte:options namespace="svg" />

<script module lang="ts">
  import { morsel } from "./ChickenInChineseStyleWithPeanutsFood.svelte";
  import { chunk } from "./RatatouilleFood.svelte";
  import { measuringCup } from "./CarbonaraFood.svelte";
  import { bowl, ease, part, mix } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";

  // Sites are relative to the centre of the wok. A staggered single layer leaves room to turn the thighs.
  export const meat = [
    [-53, -10],
    [-24, -12],
    [5, -12],
    [37, -11],
    [-64, 0],
    [-38, 0],
    [-9, 0],
    [22, 0],
    [54, 0],
    [-47, 11],
    [-16, 11],
    [18, 11],
  ].map(([x, y], i) => ({ x, y, i, angle: ((i * 19) % 45) - 22 }));
  export const peppers = [
    [-66, -5],
    [-42, -13],
    [-11, -14],
    [21, -12],
    [53, -8],
    [-47, 4],
    [12, 4],
    [65, 2],
    [-29, 11],
    [43, 8],
  ].map(([x, y], i) => ({ x, y, i, angle: ((i * 29) % 76) - 38 }));
  export const fruit = [
    [-57, -8],
    [0, -9],
    [43, -8],
    [-52, 7],
    [-25, 3],
    [32, 5],
    [0, 11],
  ].map(([x, y], i) => ({ x, y, i, angle: ((i * 21) % 68) - 34 }));
  export const ginger = sites(19);
  const bubbles = sites(26);
  export const redSauce = "#b94f2f";
  export {
    chicken,
    pepper,
    pineapple,
    shred,
    surface,
    sauceBowl,
    pourCup,
    vinegarFlask,
  };
</script>

{#snippet chicken(
  i: number,
  coat: number,
  cooked: number,
  underside = 0,
  glaze = 0,
)}
  {@render morsel("chicken", i, cooked, coat, glaze)}
  {#if underside > 0}<path
      d="M-8.6 2.4 Q-4 5 0 5.2 L8.8 2.5 8 6 -2 8 -8.7 4Z"
      fill="#a96b38"
      stroke="none"
      opacity={0.86 * underside}
    />{/if}
  {#if cooked > 0.25}<g
      opacity={Math.min(1, (cooked - 0.25) * 1.5)}
      fill="#a86133"
      stroke="none"
      ><path
        d="M-6 -4 q2 -2 5 -2 l-1.6 2Z M3 -2 l3.6 -1 -1.2 2.5Z M-5 3 l2 1 -1 1Z"
      /></g
    >{/if}
  {#if glaze > 0}<path
      d="M-6 -4.4 q2 -2 5 -2.2 M3 2 l3 -1"
      fill="none"
      stroke="#ffd19a"
      stroke-width="1.5"
      opacity={glaze}
    />{/if}
{/snippet}

{#snippet pepper(i: number, coat = 0)}
  <g stroke={i % 2 ? "#a57d36" : "#923d32"}
    >{@render chunk("pepper", i % 2 ? 2 : 1)}</g
  >
  {#if coat > 0}<path
      d="M-8 2 Q-2 4 2 4 L8 0 V3 L2 7 -9 4Z"
      fill="#c87738"
      opacity={coat * 0.7}
      stroke="none"
    />{/if}
{/snippet}
{#snippet pineapple(i: number)}
  <g transform="scale({i % 2 ? -1 : 1} 1)" stroke="#af8533" stroke-width="1.15">
    <path d="M-10 -2 Q-8 -7 -3 -9 L9 -4 Q11 -2 8 4 L1 8 -9 5Z" fill="#e9b94e" />
    <path d="M-10 -2 Q-7 -7 -3 -9 L9 -4 Q5 1 1 2Z" fill="#ffe58a" />
    <path
      d="M-.5 2 L1 6 M-7 0 l2 3 M-3 -5 l3 2 M2 -5 l2 1"
      stroke="#f9d46a"
      fill="none"
      stroke-width="1.35"
    />
  </g>
{/snippet}
{#snippet shred()}
  <path
    d="M-5 1 Q-2 -2 0 -.8 T5 -2"
    fill="none"
    stroke="#ae8541"
    stroke-width="2.6"
  /><path
    d="M-5 .6 Q-2 -2.5 0 -1.3 T5 -2.5"
    fill="none"
    stroke="#f0d093"
    stroke-width="1.6"
  />
{/snippet}

{#snippet surface(amount: number, simmer: number, t: number)}
  {#if amount > 0}
    <g transform="translate({-21 * (1 - amount)} 0) scale({amount} {amount})">
      <path
        d="M-83 0 C-82 -9 -48 -17 -14 -17 Q20 -21 54 -13 Q78 -11 83 -3 C91 9 44 17 10 18 Q-43 21 -73 9 Q-82 6 -83 0Z"
        fill={redSauce}
        stroke="#914428"
        stroke-width="1.2"
      />
      <path
        d="M-71 2 q13 7 28 7 M30 -11 q13 .4 22 3"
        fill="none"
        stroke="#e88d54"
        stroke-width="1.7"
      />
      {#each bubbles as s (s.i)}
        {@const f = (t * 4 + s.i * 0.317) % 1}
        <ellipse
          cx={s.x * 78}
          cy={s.y * 15 - 1.3 * f}
          rx={0.9 + 3.1 * f}
          ry={0.65 + 1.4 * f}
          fill="#de7845"
          stroke="#fad29a"
          stroke-width="1"
          opacity={simmer * (1 - f)}
        />
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet sauceBowl(level: number, color: string)}
  {@render bowl()}
  {#if level > 0}<g transform="scale({0.7 + 0.3 * level} {level})"
      ><ellipse cy="1" rx="62" ry="13" fill={color} stroke="none" /><path
        d="M-43 -4 Q-29 -9 -13 -8"
        fill="none"
        stroke="#fff0c1"
        opacity=".65"
        stroke-width="2"
      /></g
    >{/if}
{/snippet}

{#snippet vinegarFlask()}
  <path
    d="M-5 -41 H5 V-25 Q5 -21 10 -18 Q16 -14 15 -7 L14 18 Q13 22 8 22 H-8 Q-14 22 -14 18 L-15 -7 Q-16 -14 -10 -18 Q-5 -21 -5 -25Z"
    fill="#d2e3dd"
    stroke="#79918e"
    stroke-width="1.6"
  />
  <path
    d="M-12 -6 Q0 -3 12 -6 L11 17 Q0 21 -11 17Z"
    fill="#e9e3bc"
    stroke="none"
  />
  <rect
    x="-6"
    y="-44"
    width="12"
    height="7"
    rx="1.8"
    fill="#7d9061"
    stroke="#506451"
    stroke-width="1.3"
  />
  <path
    d="M-13 0 Q0 3 13 0 V12 Q0 15 -13 12Z"
    fill="#fbf4df"
    stroke="#beaf88"
    stroke-width=".8"
  />
  <text
    x="0"
    y="9"
    text-anchor="middle"
    font-family="sans-serif"
    font-weight="bold"
    font-size="6.8"
    fill="#61734f"
    stroke="none">VINEGAR</text
  >
  <path
    d="M-10 -13 q-2 2 -2 6"
    fill="none"
    stroke="#f4fbef"
    stroke-width="1.6"
  />
{/snippet}

<!-- Pivot at the actual spout; the stream reaches the receiver before its level rises. -->
{#snippet pourCup(
  t: number,
  x: number,
  y: number,
  targetX: number,
  targetY: number,
  color: string,
  level: number,
  size = 0.82,
)}
  {@const tilt = ease(t, 0.04, 0.22) - ease(t, 0.75, 0.93)}
  {@const head = part(t, 0.2, 0.34)}
  {@const tail = part(t, 0.69, 0.83)}
  {@const lipY = y - 12 * (1 - tilt)}
  {#if head > tail}<path
      d="M{mix(x, targetX, tail)} {mix(lipY, targetY, tail)} L{mix(
        x,
        targetX,
        head,
      )} {mix(lipY, targetY, head)}"
      stroke={color}
      stroke-width={color === "#b7382a" ? 6 : 4.2}
      fill="none"
    />{/if}
  <g
    transform="translate({x} {lipY}) rotate({-68 *
      tilt}) scale({size}) translate(27 25)"
    opacity={1 - ease(t, 0.86, 1)}
    >{@render measuringCup(level * (1 - ease(t, 0.2, 0.72)), color)}</g
  >
{/snippet}
