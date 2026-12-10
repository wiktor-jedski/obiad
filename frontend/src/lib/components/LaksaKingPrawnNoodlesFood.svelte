<svelte:options namespace="svg" />

<script module lang="ts">
  import NoodleNest from "./NoodleNest.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  import { chopped } from "./ChickenCouscousFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { plate } from "./PierogiFood.svelte";
  import { tipped, transfer } from "./KungPoPrawnsFood.svelte";
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { prawn } from "./BahiaStyleMoquecaPrawnStewFood.svelte";

  export {
    pot,
    ring,
    chillies,
    noodles,
    shellfish,
    garnish,
    scatter,
    brothSurface,
    swirl,
    jet,
  };
  export const broth = "#e49b57",
    stock = "#cfab66",
    fried = "#b3482e";
  export const pods = sites(13),
    leaves = sites(22),
    specks = sites(35);
  export const shrimp = [
    [-52, -3, -12],
    [-17, -7, 14],
    [-27, 7, -24],
    [13, 4, 22],
    [38, -7, -13],
    [57, 4, 8],
  ];
  const saucer = { x: 132, y: 66, r: 67, s: 0.69 };
  export function asPlate(t: number) {
    return tipped(t, saucer);
  }
  export function offPlate(
    t: number,
    x: number,
    y: number,
    dx: number,
    dy: number,
    i: number,
  ) {
    return transfer(t, saucer, x, y, dx, dy, i);
  }
</script>

{#snippet pot(fill: string)}<g
    transform="translate(160 110) scale(1.28) translate(-160 -112)"
    ><SoupVessel {fill} /></g
  >{/snippet}
{#snippet ring(i: number, cooked = 0)}
  <g
    fill="none"
    stroke-width="2.8"
    stroke={`rgb(${190 - 24 * cooked} ${57 - 6 * cooked} ${43 - 11 * cooked})`}
  >
    <ellipse rx="6.4" ry="3.8" /><path
      d="M-5 -2 Q-2 -4.5 .8 -3.8"
      stroke="#f18c5a"
      stroke-width="1.3"
    />
    {#if i % 3 !== 0}<path
        d="M3.3 .3 l1.6 -.9"
        stroke="#f5d394"
        stroke-width="1.8"
      />{/if}
  </g>
{/snippet}
{#snippet chillies(turn = 0, cooked = 1, wet = 0, load = 1)}
  {#each pods as s (s.i)}
    {@const theta = turn * 4 * Math.PI}
    {@const x = 160 + 61 * (s.x * Math.cos(theta) - s.y * Math.sin(theta))}
    {@const y = 111 + 13 * (s.x * Math.sin(theta) + s.y * Math.cos(theta))}
    {@const pos = offPlate(load, s.x * 53, s.y * 13, x, y, s.i)}
    <g
      transform="translate({pos.x} {pos.y}) rotate({s.angle * 0.4 +
        pos.turn +
        18 * turn}) scale(.74 .71)"
      opacity={1 - 0.41 * wet}>{@render ring(s.i, cooked * pos.fall)}</g
    >
  {/each}
{/snippet}
{#snippet noodles(soft = 1, load = 1, portion = -1)}
  {#each [-1, 1] as side, i (side)}
    {@const t = ease(load, 0.1 * i, 0.86 + 0.1 * i)}
    {@const wet = ease(soft, 0.04, 1)}
    {#if portion < 0 || portion === i}
      <g
        transform="translate({160 + side * mix(14, 32, t)} {mix(
          45 + i * 6,
          110 + side * 2,
          t,
        ) -
          4 * Math.sin(Math.PI * t)}) rotate({mix(
          -28,
          side * 8,
          t,
        )}) scale({mix(1.04, 0.91, t)} {mix(0.79, 0.66, t)})"
        ><NoodleNest bend={wet} /></g
      >
    {/if}
  {/each}
{/snippet}
{#snippet shellfish(id: string, load = 1, portion = -1)}
  {#each shrimp as a, i (a)}
    {@const pos = offPlate(
      load,
      a[0] * 0.85,
      a[1] * 1.45,
      160 + a[0],
      110 + a[1],
      i,
    )}
    {#if portion < 0 || Math.floor(i / 3) === portion}
      <g
        transform="translate({pos.x} {pos.y}) rotate({a[2] +
          pos.turn}) scale({mix(0.54, 0.65, pos.fall)} {mix(
          0.48,
          0.57,
          pos.fall,
        )})">{@render prawn(id)}</g
      >
    {/if}
  {/each}
{/snippet}
{#snippet scatter(t: number)}
  {#if t < 1}<g transform={asPlate(t)} opacity={1 - ease(t, 0.83, 1)}
      >{@render plate()}</g
    >{/if}
{/snippet}
{#snippet garnish(load = 1, portion = -1)}
  {#each leaves as s (s.i)}
    {@const pos = offPlate(
      load,
      46 * s.x,
      12 * s.y,
      160 + s.x * 66,
      110 + s.y * 14,
      s.i,
    )}
    {#if portion < 0 || Number(s.x > 0) === portion}
      <g
        transform="translate({pos.x} {pos.y}) rotate({s.angle +
          pos.turn}) scale(.72)">{@render chopped()}</g
      >
    {/if}
  {/each}
{/snippet}
{#snippet brothSurface(milk: number)}
  <ellipse
    cx="160"
    cy="110"
    rx="77.3"
    ry="19.4"
    fill={broth}
    stroke="none"
    opacity={milk}
  />
  {#each specks as s (s.i)}
    <ellipse
      cx={160 + 72 * s.x}
      cy={110 + 16 * s.y}
      rx={1 + (s.i % 3) * 0.55}
      ry={0.48 + (s.i % 2) * 0.3}
      fill={s.i % 3 ? "#a25735" : "#f7ce87"}
      opacity=".8"
      stroke="none"
    />
  {/each}
{/snippet}
{#snippet swirl(t: number, color: string, strength: number, cx = 160, cy = 110)}
  <g
    transform="translate({cx} {cy}) scale(1 .26) rotate({t * 716})"
    opacity={strength}
    stroke={color}
    fill="none"
    stroke-width="4"
  >
    <path
      d="M-42 -12 Q-35 -44 9 -34 Q52 -25 44 6 Q41 25 7 28 Q-22 31 -21 10 Q-20 -4 -2 -5 M-48 5 Q-40 24 -25 32"
    />
  </g>
{/snippet}
{#snippet jet(
  t: number,
  at: number,
  end: number,
  x: number,
  y: number,
  tx: number,
  ty: number,
  color: string,
  width: number,
)}
  {@const head = part(t, at, at + 0.07)}
  {@const tail = part(t, end, end + 0.07)}
  {#if head > tail}<path
      d="M{x} {y} Q{mix(x, tx, 0.56)} {y + 5} {tx} {ty}"
      fill="none"
      stroke={color}
      stroke-width={width}
      pathLength="1"
      stroke-dasharray="{head - tail} 2"
      stroke-dashoffset={-tail}
    />{/if}
{/snippet}
