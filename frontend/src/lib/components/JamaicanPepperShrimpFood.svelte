<svelte:options namespace="svg" />

<script module lang="ts">
  import { prawn } from "./KungPoPrawnsFood.svelte";
  import { sprig } from "./BeefPumpkinStewFood.svelte";
  import { burner } from "./CarbonaraFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { ease, mix, onionDie } from "./ZucchiniKitchen.svelte";
  import { seasoning } from "./BahiaStyleMoquecaPrawnStewFood.svelte";
  import Skillet from "./Skillet.svelte";

  export { shrimp, stockPan, aromatic, thyme, broth };
  // Centre of each shell (the rostrum points to the left), from back to front.
  export const shells = [
    [114, 103, 7],
    [156, 101, 173],
    [194, 106, 16],
    [91, 119, 164],
    [151, 119, 5],
    [196, 128, 165],
    [134, 137, 174],
  ];
  export const herbs = [
    [149, 108, 14],
    [115, 126, -24],
    [167, 134, 6],
  ];
  export const bits = sites(34);
  const bubbles = sites(14);
  const flecks = [
    [-32, -4],
    [-28, -9],
    [-21, -7],
    [-13, -10],
    [-5, -6],
    [2, -10],
    [9, -4],
    [16, 1],
    [19, 8],
  ];

  export function brothColor(seasoned: number) {
    return `rgb(${mix(220, 162, seasoned)} ${mix(161, 78, seasoned)} ${mix(87, 42, seasoned)})`;
  }
  export function onPlate(i: number) {
    const [x, y, a] = shells[i];
    return { x: (x - 146) * 0.77, y: (y - 120) * 0.79, a };
  }
  // Move bits and shells around the elliptical surface, returning them to their original sites.
  export function stirAt(x: number, y: number, turn: number) {
    const a = turn * 2 * Math.PI,
      dx = x - 146,
      dy = (y - 120) * 3.2;
    return {
      x: 146 + dx * Math.cos(a) - dy * Math.sin(a),
      y: 120 + (dx * Math.sin(a) + dy * Math.cos(a)) / 3.2,
    };
  }
</script>

{#snippet shrimp(cooked: number, spice: number)}
  {@const shell = `rgb(${mix(149 + 12 * spice, 249, cooked)} ${mix(171 - 9 * spice, 137, cooked)} ${mix(173 - 12 * spice, 62, cooked)})`}
  {@const seam = `rgb(${mix(91, 160, cooked)} ${mix(111, 72, cooked)} ${mix(114, 39, cooked)})`}
  <g stroke={seam} stroke-linecap="round" stroke-linejoin="round">
    <path
      d="M-30 2 Q-32 10 -41 13 M-26 3 Q-28 11 -35 14 M-21 4 Q-20 10 -27 13 M-15 3 Q-15 9 -21 12"
      stroke-width="1.7"
      fill="none"
    />
    {@render prawn(0, cooked)}
    <path
      d="M-25 -8 Q-17 -17 -4 -14 Q11 -15 20 -3 Q25 4 21 11 L17 11 Q19 2 12 -3 Q2 -10 -10 -4 Q-19 0 -25 4Z"
      fill={shell}
      stroke="none"
    />
    <path
      d="M-17 -12 q5 4 5 10 m5 -12 q5 4 4 9 m6 -8 q5 4 4 8 m5 -4 q4 4 3 8"
      fill="none"
      stroke-width="1.45"
    />
    <path
      d="M-25 -8 Q-33 -12 -40 -5 L-53 -8 L-43 -.7 Q-42 5 -34 5 L-22 4 Q-18 -1 -25 -8Z"
      fill={shell}
      stroke-width="1.5"
    />
    <path
      d="M-40 -3 Q-49 -1 -54 -6 T-64 -9 M-42 -2 Q-52 -1 -57 3"
      fill="none"
      stroke-width="1.15"
    />
    <circle cx="-40" cy="-4.8" r="1.9" fill="#302b26" stroke="none" />
    <path
      d="M-34 -7 l6 1 M-21 -10 l6 -2"
      fill="none"
      stroke="#fff2d6"
      stroke-width="1.6"
    />
    <path
      d="M-20 3 Q-9 -3 -2 -2 L-5 .3 Q-13 3 -18 4Z"
      opacity={cooked}
      fill="#fff0d6"
      stroke="none"
    />
    <g opacity={spice} stroke="none">
      {#each flecks as f, i (f)}<path
          d="m-1.6 -.8 2.4 -.8 1.2 1.4 -2.3 1.1Z"
          transform="translate({f[0]} {f[1]}) rotate({23 * i})"
          fill={["#be4521", "#884428", "#d87c2d"][i % 3]}
        />{/each}
    </g>
  </g>
{/snippet}

{#snippet thyme(wilt: number)}{@render sprig(wilt)}{/snippet}

{#snippet aromatic(i: number, soft: number)}
  {#if i % 3 !== 0}
    <g
      transform="scale({0.65 - 0.07 * soft} {0.58 - 0.13 * soft})"
      opacity={1 - 0.26 * soft}>{@render onionDie()}</g
    >
  {:else}<g transform="scale(.82)" opacity={1 - 0.2 * soft}
      >{@render seasoning("garlic", i)}</g
    >{/if}
{/snippet}

{#snippet broth(amount: number, seasoned: number, t: number, simmer: number)}
  {#if amount > 0}
    <g transform="translate(146 120) scale({Math.sqrt(amount)})">
      <ellipse
        rx="93"
        ry="29.5"
        fill={brothColor(seasoned)}
        stroke="#955f38"
        stroke-width="1.3"
      />
      <path
        d="M-77 -5 q12 -10 32 -13 m57 39 q18 1 32 -4"
        stroke="#ffd290"
        opacity=".8"
        stroke-width="2"
        fill="none"
      />
      {#if simmer > 0}{#each bubbles as b (b.i)}
          {@const f = (t * 4 + 0.31 * b.i) % 1}
          <ellipse
            cx={83 * b.x}
            cy={23 * b.y}
            rx={1 + 2.7 * f}
            ry={0.8 + 1.3 * f}
            fill="none"
            stroke="#ffe2a8"
            stroke-width="1.25"
            opacity={simmer * (1 - f * f)}
          />
        {/each}{/if}
    </g>
  {/if}
{/snippet}

{#snippet stockPan(
  amount: number,
  seasoned: number,
  t: number,
  simmer: number,
  heat = 0.66,
)}
  {@render burner(146, 171, heat)}<Skillet />{@render broth(
    amount,
    seasoned,
    t,
    simmer,
  )}
{/snippet}
