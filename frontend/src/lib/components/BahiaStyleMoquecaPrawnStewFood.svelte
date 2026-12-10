<svelte:options namespace="svg" />

<script module lang="ts">
  import PadThaiBite from "./PadThaiBite.svelte";
  import { measuringCup } from "./CarbonaraFood.svelte";
  import { limeHalf } from "./ThaiSteamedFishFood.svelte";
  import { ease, mix, part, spoon } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  export { prawnInk, prawn, pour, spoonDose, seasoning };
  export type Spice = "salt" | "garlic" | "paprika" | "chilli";
  export const prawns = [
    [-38, -5, -22],
    [-13, -8, 17],
    [16, -6, -26],
    [40, -3, 25],
    [-25, 3, 7],
    [1, 4, 36],
    [28, 5, -12],
  ];
  const pinches = sites(13);
  const colors = {
    salt: "#fffbed",
    garlic: "#f8e5ac",
    paprika: "#c34720",
    chilli: "#882d23",
  };
</script>

<!-- One silhouette and the same segmentation from the chilled bowl through serving. -->
{#snippet prawnInk(id: string, cooked: number)}
  <defs>
    <filter id="{id}-shell" color-interpolation-filters="sRGB">
      <feColorMatrix
        type="matrix"
        values="{mix(0.21, 1, cooked)} {0.35 * (1 - cooked)} {0.1 *
          (1 - cooked)} 0 {mix(0.14, 0.02, cooked)}  {0.21 * (1 - cooked)} {mix(
          0.35,
          0.91,
          cooked,
        )} {0.1 * (1 - cooked)} 0 {mix(0.19, 0.14, cooked)}  {0.21 *
          (1 - cooked)} {0.35 * (1 - cooked)} {mix(0.1, 0.82, cooked)} 0 {mix(
          0.2,
          0.24,
          cooked,
        )}  0 0 0 1 0"
      />
    </filter>
  </defs>
{/snippet}
{#snippet prawn(id: string)}<g filter="url(#{id}-shell)"
    ><PadThaiBite kind="prawn" /></g
  >{/snippet}

{#snippet pour(
  t: number,
  x: number,
  y: number,
  landing: number,
  color: string,
  size: number,
  lime = false,
)}
  {@const tilt = ease(t, 0.06, 0.27) - ease(t, 0.72, 0.91)}
  {@const exit = ease(t, 0.8, 1)}
  {@const head = ease(t, 0.24, 0.35)}
  {@const tail = ease(t, 0.7, 0.79)}
  {#if t < 1}
    <g
      opacity={1 - exit}
      transform="translate({x + 32 * exit} {y - 12 * exit}) rotate({-57 *
        tilt}) scale({size}) translate(27 25)"
    >
      {@render measuringCup(0.87 * (1 - ease(t, 0.24, 0.72)), color)}
      {#if lime}<g transform="translate(-2 -2) scale(.43)"
          >{@render limeHalf()}</g
        >{/if}
    </g>
    {#if head > tail}<path
        d="M{x} {y} q-4 13 -6 {landing - y}"
        pathLength="1"
        stroke-dasharray="{head - tail} 2"
        stroke-dashoffset={-tail}
        fill="none"
        stroke={color}
        stroke-width={5.5 * size}
      />{/if}
  {/if}
{/snippet}
{#snippet seasoning(kind: Spice, i: number)}
  {#if kind === "paprika"}<circle r="1.7" fill={colors.paprika} stroke="none" />
  {:else if kind === "salt"}<path
      d="m-1.6 -.7 2 -1.3 1.3 2 -1.6 1.4Z"
      fill={colors.salt}
      stroke="#b6bca9"
      stroke-width=".45"
    />
  {:else if kind === "chilli"}<path
      d="m-2 -1.1 3.4 -.8 .8 1.8 -2.7 1.6Z"
      fill={i % 4 ? colors.chilli : "#e6ab55"}
      stroke="#8d4127"
      stroke-width=".5"
    />
  {:else}<path
      d="m-2.8 -1.1 2.5 -1.6 3.2 1.6 -.8 2.6 -3.1 .4Z"
      fill={colors.garlic}
      stroke="#b59d70"
      stroke-width=".75"
    />{/if}
{/snippet}

<!-- A measured spoon of distinct solids: they leave its lip, not empty air. -->
{#snippet spoonDose(kind: Spice, t: number, x: number, y: number, endY: number)}
  {@const tilt = ease(t, 0.06, 0.29)}
  {@const leave = ease(t, 0.8, 1)}
  {#if t < 1}
    <g
      transform="translate({x + 24 * leave} {y - 4 * leave}) rotate({-39 *
        tilt *
        (1 - leave)}) scale(.83)"
      opacity={1 - leave}
    >
      {@render spoon()}
      {#if kind === "paprika"}<ellipse
          cy="-1.5"
          rx={11 * (1 - ease(t, 0.24, 0.72))}
          ry={5 * (1 - ease(t, 0.24, 0.72))}
          fill={colors.paprika}
          stroke="none"
        />{/if}
    </g>
    {#each pinches as s (s.i)}
      {@const fall = part(t, 0.2 + s.i * 0.032, 0.44 + s.i * 0.032)}
      {#if fall < 1}<g
          transform="translate({x + mix(s.x * 8, -7 + 11 * s.x, fall)} {mix(
            y - 3 + s.y * 2,
            endY + s.y * 3,
            fall * fall,
          )}) rotate({s.angle - 32 * tilt + 37 * fall})"
          >{@render seasoning(kind, s.i)}</g
        >{/if}
    {/each}
  {/if}
{/snippet}
