<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { fruit } from "./GrilledEggplantWithCoconutMilkFood.svelte";
  import { cilantro } from "./BengaliChickenCurryWithPotatoesFood.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  export { aubergine, pulp, bharta, vapour, slip };
  export const pockets = [
    [-22, -5],
    [-5, -2],
    [13, -7],
    [34, -3],
  ];
  export const blades = (x: number, y: number, angle = -48, size = 0.72) =>
    `translate(${x} ${y}) rotate(${angle}) scale(${size}) translate(48 22)`;
  export const arc = (t: number) => Math.sin(Math.PI * t);
  const fibres = sites(47),
    garnish = sites(17);
</script>

{#snippet slip(x: number, y: number, t: number, filled = 0, roast = 0)}
  {#if t > 0}<g transform="translate({x} {y}) rotate(-28) scale({t} 1)">
      <path d="M-6 0 Q-1 -3 6 0 Q0 2 -6 0Z" fill="#32282c" stroke="none" />
      {#if filled > 0}<path
          d="M-4.3 .2Q-1.6 -3.8 3.8 -1.6Q2.6 .8 -4.3 .2Z"
          fill={roast > 0.65 ? "#c5a16f" : "#f3dbac"}
          stroke="none"
          opacity={filled}
        />{/if}
      <path
        d="M-5 1 q5 1.8 10 -.6"
        stroke="#b49b78"
        stroke-width=".9"
        fill="none"
      />
    </g>{/if}
{/snippet}
{#snippet aubergine(
  id: string,
  roast: number,
  oil = 0,
  garlic = false,
  rotation = 0,
)}
  {@render fruit(id, roast)}
  {#if oil > 0 && roast < 1}<g
      clip-path="url(#{id}-outline)"
      opacity={oil * (1 - roast)}
    >
      <path
        d="M-48 -4Q-28 -11 -17 -7T12 -12Q34 -19 44 -10Q30 -13 14 -6T-14 -3Q-28 -7 -43 -.5Z"
        fill="#efc4a0"
        opacity=".55"
        stroke="none"
      />
      <path
        d="M-19 -6q9 1 17 -2m13 -3q12 -4 20 -3m4 20q6 -1 9 -5"
        fill="none"
        stroke="#fae4bf"
        stroke-width="2"
      />
    </g>{/if}
  {#if garlic && Math.cos(rotation) > 0}
    <g
      clip-path="url(#{id}-outline)"
      opacity={Math.min(1, 3 * Math.cos(rotation))}
    >
      {#each pockets as xy, i (xy)}{@render slip(
          xy[0],
          xy[1] + (9 + 2 * i) * Math.sin(rotation),
          1,
          1,
          roast,
        )}{/each}
    </g>
  {/if}
{/snippet}
{#snippet pulp(i: number, red = 0)}
  <g transform="scale({i % 2 ? -1 : 1} {0.8 + 0.14 * (i % 4)})">
    <path
      d="M-13 2q2 -2 5 -3q-2 -2 2 -2q2 -4 5 -2q3 -2 6 1q5 -1 5 2l4 2l-5 1q2 2 -2 2q-3 3 -6 1q-3 2 -7 0l-5 .3l2 -1.6Z"
      fill={`hsl(${42 - 18 * red} ${47 + 4 * red}% ${68 - 21 * red + (i % 3) * 2}%)`}
      stroke="none"
    />
    <path
      d="M-8 1q2 -2 6 -2t6 -1m-4 5 5 -1.4"
      fill="none"
      stroke="#b69a66"
      stroke-width="1"
    /><ellipse cx="5" cy="1" rx="1.15" ry=".7" fill="#f3deaa" stroke="none" />
  </g>
{/snippet}
<!-- A spoon-shaped heap of roasted pulp. Tomato, pale fibres, seeds and chilli remain visible after folding. -->
{#snippet bharta(red: number, herbs = 0, turn = 0)}
  <path
    d="M-83 2 Q-86 -4 -76 -7 Q-72 -12 -61 -12 Q-55 -17 -45 -16 Q-36 -23 -25 -20 Q-18 -26 -7 -23 Q2 -28 13 -23 Q22 -26 30 -21 Q45 -22 51 -17 Q64 -17 69 -11 Q80 -10 82 -4 Q91 1 81 6 Q78 12 64 12 Q54 19 43 16 Q32 22 17 20 Q6 25 -4 21 Q-16 25 -29 20 Q-43 22 -52 16 Q-65 17 -69 12 Q-82 11 -83 2Z"
    fill={`hsl(${mix(38, 23, red)} 54% ${mix(67, 44, red)}%)`}
    stroke={red > 0.5 ? "#97542f" : "#a58a56"}
    stroke-width="1.5"
  />
  {#each fibres as s (s.i)}
    {@const a = 0.9 * turn}
    <g
      transform="translate({75 * (s.x * Math.cos(a) - s.y * Math.sin(a))} {18 *
        (s.x * Math.sin(a) + s.y * Math.cos(a)) -
        1}) rotate({s.angle * 0.43 + 4 * Math.sin(turn + s.i)})"
      stroke-width="1.2"
    >
      {#if red > 0.4 && s.i % 6 === 0}<path
          d="m-4 -1 3 -2 4 1 .8 2 -4 1.6 -3 -.8Z"
          fill="#c25835"
          stroke="#a74b29"
        /><ellipse
          cx="1"
          cy="-.5"
          rx="1"
          ry=".5"
          fill="#e9b873"
          stroke="none"
        />
      {:else if red > 0.5 && s.i % 11 === 0}<path
          d="M-3 -.5q3 -3 6 .2l-1 1.7q-2 -2 -5 -.5Z"
          fill="#788643"
          stroke="none"
        />
      {:else}<path
          d="M-5 1Q-2 -1.5 1 -.7T6 -2.2"
          fill="none"
          stroke={`hsl(${mix(39, 23, red)} 47% ${mix(57, 36, red)}%)`}
        /><path
          d="M-4 0q1.5 -1.2 4 -.9"
          fill="none"
          stroke={`hsl(${mix(43, 30, red)} 62% ${mix(82, 64, red)}%)`}
        />{#if s.i % 3 === 0}<ellipse
            cx="1"
            cy="1.8"
            rx="1.15"
            ry=".75"
            stroke="none"
            fill="#e4c28a"
          />{/if}{/if}
    </g>
  {/each}
  {#each garnish as s (s.i)}{#if herbs > (s.i + 0.1) / garnish.length}<g
        transform="translate({s.x * 69} {s.y * 16 - 1}) scale(.79)"
        >{@render cilantro(s.i, 0)}</g
      >{/if}{/each}
{/snippet}
{#snippet vapour(
  x: number,
  y: number,
  t: number,
  strength: number,
  smoke = false,
)}
  {#if strength > 0}<g
      transform="translate({x} {y})"
      fill="none"
      stroke={smoke ? "#e4e6df" : "#c6c1ac"}
      stroke-linecap="round"
      opacity={strength}
    >
      {#each [-12, 0, 13] as dx, i (dx)}<path
          d="M{dx} -2 q{-6 + 4 * Math.sin(t * 16 + i)} -7 0 -12 t1 -13 t-2 -10"
          stroke-width={smoke ? 3.2 : 1.9}
          opacity={0.88 - 0.16 * i}
          transform="translate(0 {-2.8 * Math.sin(t * 17 + i)})"
        />{/each}
    </g>{/if}
{/snippet}
