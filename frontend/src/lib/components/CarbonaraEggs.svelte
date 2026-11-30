<svelte:options namespace="svg" />

<script module lang="ts">
  /** Separated egg yolk with a domed surface, centered at (x, y). */
  export { yolk };
</script>

<script lang="ts">
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import { bowl, ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { fork, grated, measuringCup, stream } from "./CarbonaraFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const yolks = [
    [-23, -2],
    [-9, -5],
    [6, -4],
    [20, -1],
    [-1, 4],
  ];
</script>

{#snippet liquid(amount: number, cheese = 0)}
  {#if amount > 0}
    <ellipse
      cx="0"
      cy="1"
      rx={57 * amount}
      ry={10 * amount}
      fill={`hsl(${42 + 3 * cheese} 82% ${60 + 13 * cheese}%)`}
      stroke="#b88c4d"
      stroke-width="1.3"
    />
    <path
      d="M-36 3q8 3 19 2 M19 -4 q8 0 13 1"
      fill="none"
      stroke="#ffebac"
      stroke-width="1.8"
      opacity={amount}
    />
  {/if}
{/snippet}

{#snippet yolk(x: number, y: number, r: number)}
  {#if r > 0.01}
    <g transform="translate({x} {y}) scale({r})">
      <ellipse
        rx="8.5"
        ry="6.4"
        fill="#edaa37"
        stroke="#bb7e33"
        stroke-width="1.2"
      />
      <path
        d="M-5 -2q1 -2 4 -2"
        fill="none"
        stroke="#ffdf8d"
        stroke-width="2.3"
      />
    </g>
  {/if}
{/snippet}

{#if step === 7}
  {@const tilt = ease(p, 0.025, 0.13) - ease(p, 0.3, 0.39)}
  {@const whisk = ease(p, 0.39, 0.5) - ease(p, 0.89, 0.99)}
  {@const turn = part(p, 0.44, 0.91) * Math.PI * 5}
  {@const mixed = ease(p, 0.515, 0.88)}
  {@const pour = ease(p, 0.4, 0.48) - ease(p, 0.77, 0.89)}
  {@const half = ease(p, 0.5, 0.8)}
  <g transform="translate(153 123)">{@render bowl()}{@render liquid(mixed)}</g>
  <g
    transform="translate(83 55) rotate({35 * tilt}) scale(.51)"
    opacity={1 - ease(p, 0.32, 0.42)}>{@render bowl()}</g
  >
  {#each yolks as [x, y], i (x)}
    {@const drop = ease(p, 0.08 + i * 0.026, 0.23 + i * 0.026)}
    {@render yolk(
      mix(83 + x * 0.45, 153 + x, drop),
      mix(54 + y * 0.5, 122 + y, drop * drop),
      (0.6 + 0.4 * drop) * (1 - mixed),
    )}
  {/each}
  <g
    transform="translate({164 + 20 * Math.sin(turn) * whisk} {55 +
      67 * whisk -
      2 * Math.cos(turn)}) rotate({10 +
      12 * Math.sin(turn) * whisk}) scale(.77)"
    opacity={ease(p, 0.35, 0.42) * (1 - ease(p, 0.92, 1))}><BalloonWhisk /></g
  >
  {@render stream("M210 59 Q215 83 180 121", 0.465, 0.825, p, "#c7dace", 3.3)}
  <g
    transform="translate(210 59) rotate({-46 *
      pour}) scale(.78) translate(27 25)"
    >{@render measuringCup(1 - 0.5 * half)}</g
  >
{:else}
  {@const stir = ease(p, 0.45, 0.57) - ease(p, 0.89, 0.98)}
  {@const angle = part(p, 0.5, 0.93) * Math.PI * 6}
  {@const blended = ease(p, 0.54, 0.91)}
  <g transform="translate(153 123)"
    >{@render bowl()}{@render liquid(1, blended)}</g
  >
  {#each [true, false] as light, i (light)}
    {@const t = i * 0.18}
    {@const tip = ease(p, 0.02 + t, 0.12 + t) - ease(p, 0.31 + t, 0.4 + t)}
    {@const drop = ease(p, 0.1 + t, 0.3 + t)}
    {@const x = light ? 88 : 218}
    {@const direction = light ? 1 : -1}
    <g
      transform="translate({x} 59) rotate({direction * 47 * tip}) scale(.46)"
      opacity={1 - ease(p, 0.36 + t, 0.48 + t)}
    >
      {@render bowl()}{@render grated(0, -2, 1 - drop, light)}
    </g>
    {#each [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] as n (n)}
      {@const fall = part(p, 0.095 + t + n * 0.012, 0.2 + t + n * 0.012)}
      {#if fall > 0 && fall < 1}
        <path
          d="M{x + direction * (19 + fall * 30) + (n % 3) * 3} {68 +
            49 * fall * fall} l{3 + (n % 3)} {-3 + (n % 4)}"
          stroke={light ? "#fff3d4" : "#f6d495"}
          stroke-width="2.6"
        />
      {/if}
    {/each}
    <g
      transform="translate({153 +
        (light ? -16 : 16) +
        Math.sin(angle) * 5 * stir} 122)"
      >{@render grated(
        0,
        0,
        ease(p, 0.2 + t, 0.31 + t) * (1 - blended),
        light,
      )}</g
    >
  {/each}
  <g
    transform="translate({155 + Math.sin(angle) * 24 * stir} {67 +
      56 * stir +
      Math.cos(angle) * 2 * stir}) rotate({-8 + 14 * Math.sin(angle) * stir})"
    opacity={ease(p, 0.4, 0.5) * (1 - ease(p, 0.91, 0.99))}>{@render fork()}</g
  >
  <g transform="translate(264 135) scale(.7)">{@render measuringCup(0.5)}</g>
{/if}
