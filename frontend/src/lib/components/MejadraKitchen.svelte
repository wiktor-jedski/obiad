<svelte:options namespace="svg" />

<script module lang="ts">
  import { measuringCup } from "./CarbonaraFood.svelte";
  import { part, ease, mix, spoon } from "./ZucchiniKitchen.svelte";
  export { lentil, strip, pourWater, seasoning, minutes };
  /** Places pieces inside a unit disk with stable spacing and angles. */
  export function sites(n: number) {
    return Array.from({ length: n }, (_, i) => {
      const a = i * 2.4,
        r = Math.sqrt((i + 0.4) / n);
      return {
        i,
        x: Math.cos(a) * r,
        y: Math.sin(a) * r,
        angle: ((i * 37) % 85) - 42,
      };
    });
  }
  /** Positions of the lentils in the pan and serving bowl. */
  export const pulses = sites(65);
  /** Positions of the rice grains before and after folding. */
  export const rice = sites(72);
  /** Positions of the onion strips in the skillet and on the finished dish. */
  export const strips = sites(30);
  const pinch = sites(10);
</script>

{#snippet lentil(i: number, toast: number, cooked: number)}
  <g transform="scale({1 + 0.21 * cooked})" stroke-width=".95">
    <ellipse
      rx="4.7"
      ry="3.15"
      fill={["#9b9556", "#b09c66", "#89915a"][i % 3]}
      stroke="#5d543b"
    />
    <ellipse
      rx="4.5"
      ry="3"
      opacity={toast * (i % 7 === 0 ? 0.9 : 0.2)}
      fill="#674337"
      stroke="none"
    />
    <path d="M-2.6 -.2 q.4-1.6 2.3-1.7" fill="none" stroke="#d6c18a" />
  </g>
{/snippet}

{#snippet strip(i: number, fried: number)}
  <!-- Two faces of a long curved onion strip; narrow dark edges as the moisture cooks away. -->
  <g transform="rotate({i % 2 ? 8 : -8}) scale({i % 3 === 0 ? -1 : 1} 1)">
    <path
      d="M-14 -4 Q-4 4 11 -3 Q14 -5 16 -7 Q14 -1 6 3 Q-6 8 -14 0 Q-16 -2 -14 -4Z"
      fill="#f2e7c2"
      stroke="#a58e63"
      stroke-width="1.1"
    />
    <path
      d="M-14 -4 Q-4 4 11 -3 Q14 -5 16 -7 Q14 -1 6 3 Q-6 8 -14 0 Q-16 -2 -14 -4Z"
      fill={["#bd692b", "#d08630", "#a55826"][i % 3]}
      stroke="#754722"
      stroke-width="1.25"
      opacity={fried}
    />
    <path
      d="M-10 -.6 Q-5 3 2 1.6"
      fill="none"
      stroke={fried > 0.7 ? "#e5a84c" : "#fff5d5"}
      stroke-width="1.2"
    />
  </g>
{/snippet}

{#snippet pourWater(t: number, x: number, y: number, amount = 1)}
  {@const tilt = ease(t, 0, 0.19) - ease(t, 0.74, 0.9)}
  {@const poured = ease(t, 0.2, 0.73)}
  {@const out = ease(t, 0.79, 1)}
  {@const flow = part(t, 0.17, 0.23) - part(t, 0.69, 0.76)}
  {#if out < 1}
    <g
      transform="translate({x + 80 * out} {y - 61 - 68 * out}) rotate({-67 *
        tilt}) scale(.77) translate(27 25)"
      >{@render measuringCup(amount * (1 - poured))}</g
    >
    {#if flow > 0}
      <path
        d="M{x} {y - 60} q-5 10 -4 {flow * 60}"
        fill="none"
        stroke="#97c7d2"
        stroke-width="5.6"
      />
      <path
        d="M{x - 1} {y - 59} q-4 14 -3 {flow * 58}"
        fill="none"
        stroke="#dfefeb"
        stroke-width="1.6"
      />
    {/if}
  {/if}
{/snippet}

{#snippet seasoning(t: number, isRice: boolean, compressed: number)}
  {@const colors = isRice
    ? ["#fff8df", "#4a4134", "#a29c68"]
    : ["#fff8df", "#a45a38", "#97713e", "#a29c68"]}
  {#each colors as color, j (color)}
    {@const sx = 146 + (j - (colors.length - 1) / 2) * 36}
    {@const phase = t * colors.length - j}
    {@const arrive = ease(phase, 0, 0.12)}
    {@const tip = ease(phase, 0.17, 0.48)}
    {@const leave = ease(phase, 0.7, 0.98)}
    {#if phase > 0 && leave < 1}<g
        transform="translate({sx} {55 - 57 * leave}) rotate({25 *
          tip}) scale(.52)"
        opacity={arrive * (1 - leave)}>{@render spoon()}</g
      >{/if}
    {#if phase > 0}
      {#each pinch as p (p.i)}
        {@const fall = part(phase, 0.32 + 0.022 * p.i, 0.66 + 0.022 * p.i)}
        <ellipse
          cx={sx + p.x * mix(5, 15, fall)}
          cy={mix(
            53 + p.y * 2,
            119 + compressed * (12 * p.y + (j % 2) * 4),
            fall * fall,
          )}
          rx={1.5 + fall * 0.2}
          ry="1.15"
          fill={color}
          stroke={j === 0 ? "#ab9b78" : "#655640"}
          stroke-width=".45"
          opacity={arrive}
        />
      {/each}
    {/if}
  {/each}
{/snippet}

{#snippet minutes(value: number, x: number, y: number)}
  <g
    transform="translate({x} {y})"
    fill="#f3e5bf"
    stroke="#5d574b"
    stroke-width="1.5"
  >
    <rect x="-28" y="-12" width="56" height="23" rx="8" />
    <text
      text-anchor="middle"
      y="4.3"
      fill="#494538"
      stroke="none"
      font-size="13"
      font-family="sans-serif"
      font-weight="bold">{value} min</text
    >
  </g>
{/snippet}
