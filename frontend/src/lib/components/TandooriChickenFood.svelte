<svelte:options namespace="svg" />

<script module lang="ts">
  import { thigh } from "./PolloEnSalsaFood.svelte";
  import { tin, onionBit } from "./RadishPieFood.svelte";
  import { tray } from "./FalafelPitaFood.svelte";
  import Rack from "./TonkatsuPorkRack.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { ease, part } from "./ZucchiniKitchen.svelte";

  export { joint, shallowDish, rackTray, yogurtSurface, shreds, brood };
  export const onion = sites(46);
  export const batch = [3, 5, 5, 3].flatMap((cols, r) =>
    Array.from({ length: cols }, (_, c) => ({
      x: (c - (cols - 1) / 2) * (cols === 3 ? 50 : 44),
      y: (r - 1.5) * 17.2,
      angle: (((r * 3 + c * 5) % 7) - 3) * 2.1,
    })),
  );
  export const rackSites = Array.from({ length: 16 }, (_, i) => ({
    x: ((i % 4) - 1.5) * 47,
    y: (Math.floor(i / 4) - 1.5) * 20.5,
  }));
  export const slitStarts = [-12, -3, 6];
  export const spiceColor = "#e3ad71";
  const glaze =
    "M-21 2 Q-19 -3 -12 -3 Q-9 -11 -2 -11 Q7 -14 15 -9 Q22 -8 23 -2 Q24 3 17 7 Q14 12 4 11 Q-6 14 -14 8 Q-21 8 -21 2Z";
  const pepper = sites(18);
  // The first complete gesture gets time to read before the remaining batch follows.
  export function batchClock(t: number, n: number) {
    return part(t, 0, 0.24) + (n - 1) * part(t, 0.24, 1);
  }
</script>

{#snippet joint(
  slits: number,
  lemon = 0,
  yogurt = 0,
  oil = 0,
  roast = 0,
  underside = 0,
)}
  {@render thigh(roast, 0, underside)}
  {#if lemon > 0}<g opacity={lemon}
      ><path d={glaze} fill="#c56536" fill-opacity=".79" stroke="none" /><path
        d="M-15 1q3 -4 7 -3 m8 -5q6 -3 11 0 m-7 12q5 .5 11 -3"
        fill="none"
        stroke="#e79c60"
        stroke-width="1.7"
      /></g
    >{/if}
  {#if yogurt > 0}<g opacity={yogurt}>
      <path
        d={glaze}
        fill={`hsl(${26 - 15 * roast} ${65 + 3 * roast}% ${68 - 27 * roast}%)`}
        stroke={`hsl(18 49% ${55 - 24 * roast}%)`}
        stroke-width=".9"
      />
      <path
        d="M-16 1 q2 -4 7 -4 m5 -4 q6 -5 14 -1 m-13 13 q7 2 17 -4"
        fill="none"
        stroke={roast > 0.6 ? "#dc8150" : "#f1cb92"}
        stroke-width="1.7"
      />
      {#each pepper as s (s.i)}<ellipse
          cx={16.7 * s.x}
          cy={8 * s.y}
          rx=".76"
          ry=".59"
          fill="#955034"
          stroke="none"
        />{/each}
    </g>{/if}
  {#each slitStarts as x, i (x)}
    {@const cut = part(slits - i)}
    {#if cut > 0}
      <path
        d="M{x} {-3.5 - i * 0.8} l6.8 7.8"
        fill="none"
        stroke={roast > 0.55 ? "#753b28" : yogurt > 0.6 ? "#ae683e" : "#ac655f"}
        stroke-width="2.65"
        pathLength="1"
        stroke-dasharray="{cut} 2"
      />
      <path
        d="M{x - 0.6} {-2.7 - i * 0.8} l6.6 7.2"
        fill="none"
        stroke={roast > 0.55 ? "#eea466" : "#f4c3a9"}
        stroke-width=".9"
        pathLength="1"
        stroke-dasharray="{cut} 2"
      />
    {/if}
  {/each}
  {#if oil > 0}<path
      opacity={oil * (1 - 0.65 * roast)}
      d="M-15 1 q2 -2 5 -2 m8 -7 q3 -1.5 6 -.8 m3 12 q3 -.5 5 -2"
      fill="none"
      stroke="#ffe0a2"
      stroke-width="2.1"
    />{/if}
  {#if roast > 0}<g
      opacity={ease(roast, 0.24, 0.96)}
      fill="#533326"
      stroke="none"
      ><path
        d="M-18 2q2 -5 5 -5l.8 1.7-3 3.8Z M-5 -9q3 -2 6 -1.4l-.5 1.6-4.3 1.1Z M11 -4q3 -4 6 -2l-1.5 2-3.4 1.2Z M11 7q4 -.2 6 -3.4l1.8 .2-1.3 2.8-4 1.9Z M-10 7l4 1.4-.8 1.3-3.8-1Z"
      /><path
        d="M-19 4q.8 2 4 3m15 4q4 1 7 -.7"
        stroke="#673a28"
        fill="none"
        stroke-width="1.65"
      /></g
    >{/if}
{/snippet}

{#snippet shallowDish(
  juice: number,
  spiced = 0,
  bits = 0,
  yogurt = 0,
  spin = 0,
)}
  <g transform="scale(1.38 1.29)">{@render tin()}</g>
  {#if juice > 0}
    {@const radius = Math.sqrt(juice)}
    <g transform="translate({33 * (1 - radius)} 0) scale({radius})">
      <ellipse
        rx="129"
        ry="40"
        fill={`hsl(${50 - 34 * spiced} ${78 - 9 * spiced}% ${76 - 24 * spiced}%)`}
        stroke={spiced > 0.5 ? "#b66a44" : "#c3ab65"}
        stroke-width="1.1"
      />
      <path
        d="M-64 -19q12 -4 25 -4m55 48q8 1 24 -3"
        fill="none"
        stroke="#efd28e"
        stroke-width="1.9"
        opacity={juice}
      />
    </g>
  {/if}
  {#if yogurt > 0}<ellipse
      rx={128 * Math.sqrt(yogurt)}
      ry={39 * Math.sqrt(yogurt)}
      fill={spiceColor}
      stroke="none"
    />{/if}
  {#if bits > 0}{#each onion as s (s.i)}
      <g
        transform="translate({113 *
          (s.x * Math.cos(spin) - s.y * Math.sin(spin))} {32 *
          (s.y * Math.cos(spin) + s.x * Math.sin(spin))}) rotate({s.angle +
          spin * 40}) scale(.67)"
        opacity={bits * (1 - 0.42 * yogurt)}>{@render onionBit()}</g
      >
    {/each}{/if}
{/snippet}

{#snippet brood()}
  {#each batch as s (s)}<g
      transform="translate({s.x} {s.y}) rotate({s.angle}) scale(.79 .67)"
      >{@render joint(3, 1, 1)}</g
    >{/each}
{/snippet}

{#snippet rackTray()}
  <g transform="translate(0 10) scale(1.01 1.36) translate(-157 -111)"
    >{@render tray()}</g
  >
  <g transform="scale(.99 1.50)"><Rack /></g>
{/snippet}

{#snippet yogurtSurface(blend: number, amount = 1)}
  <g transform="scale({Math.sqrt(amount)})"
    ><ellipse
      rx="63"
      ry="14"
      fill={`hsl(${44 - 14 * blend} ${46 + 19 * blend}% ${92 - 25 * blend}%)`}
      stroke="none"
    />
    <path
      d="M-54 .2q6 -4 17 -5q14 -.5 20 -4m-2 17q10 3 23 .5q11 -4 24 -3m11 -10 8 1.2"
      fill="none"
      stroke={blend > 0.5 ? "#f4d099" : "#d7cdb7"}
      stroke-width="2"
    />
    {#if blend > 0}<g opacity={blend}
        >{#each pepper as s (s.i)}<ellipse
            cx={56 * s.x}
            cy={10.8 * s.y}
            rx="1"
            ry=".72"
            fill="#a97853"
            stroke="none"
          />{/each}</g
      >{/if}
  </g>
{/snippet}

{#snippet shreds()}
  <path
    d="M-5 1q2 -3 4 -.6t5 -2"
    stroke="#b5904f"
    stroke-width="2.6"
    fill="none"
  /><path
    d="M-5 .3q2 -3 4 -.6t5 -2"
    stroke="#f2d594"
    stroke-width="1.65"
    fill="none"
  />
{/snippet}
