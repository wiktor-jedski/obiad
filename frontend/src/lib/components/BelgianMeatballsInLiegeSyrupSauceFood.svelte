<svelte:options namespace="svg" />

<script module lang="ts">
  import Skillet from "./Skillet.svelte";
  import { burner } from "./CarbonaraFood.svelte";
  import { meatball } from "./MeatballsInTomatoSauceWithMozzarellaFood.svelte";
  import { crescent } from "./BakedWhiteSausageWithOnionAndApplesFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { plate } from "./PierogiFood.svelte";
  import { spoon, mix, ease } from "./ZucchiniKitchen.svelte";
  import { bowl } from "./KitchenWok.svelte";
  import { bay } from "./OssobucoFood.svelte";

  export {
    hob,
    fat,
    fond,
    onions,
    sauce,
    leaf,
    boule,
    sidePlate,
    spoonPour,
    syrupCrock,
  };
  export const balls = [
    [104, 107],
    [145, 100],
    [188, 107],
    [78, 121],
    [118, 131],
    [168, 131],
    [210, 122],
  ];
  export const restX = (x: number) => 244 + (x - 146) * 0.59;
  export const restY = (y: number) => 49 + (y - 119) * 0.58;
  export const syrupColor = "#512814";
  export const mustardColor = "#d7a338";
  export const gravyColor = "#85482a";
  const fondSites = sites(24).sort((a, b) => a.x - b.x);
  const arcs = sites(28);
</script>

{#snippet hob(heat: number)}
  {@render burner(146, 170, heat)}<Skillet />
{/snippet}

{#snippet fat(butter: number, amber = 0)}
  <ellipse cx="146" cy="120" rx="83" ry="26" fill="#bda359" />
  {#if butter > 0}
    <ellipse
      cx={mix(130, 146, butter)}
      cy="120"
      rx={88 * Math.sqrt(butter)}
      ry={28 * Math.sqrt(butter)}
      fill={`hsl(${46 - 18 * amber} 61% ${68 - 20 * amber}%)`}
      stroke="none"
    />
    <path
      d="M72 127 q7 5 17 6 m84 -35 q8 0 16 3"
      fill="none"
      stroke="#fff0a1"
      opacity={butter * (1 - 0.66 * amber)}
    />
  {/if}
{/snippet}

<!-- The bit on the far left lifts before the bit on the far right: the scrape travels left to right. -->
{#snippet fond(release = 0, visible = 1)}
  {#each fondSites as v (v.i)}
    {@const freed = ease(release, (v.x + 1) * 0.39, (v.x + 1) * 0.39 + 0.22)}
    {#if freed < 1}<path
        d="M-4 0 l2 -2 4 .3 1 1.8 -4 1Z"
        transform="translate({146 + 85 * v.x + 11 * freed} {120 +
          26 * v.y -
          4 * freed}) rotate({v.angle + 68 * freed}) scale({0.76 +
          0.18 * (v.i % 3)})"
        fill="#623c26"
        stroke="#805437"
        stroke-width=".8"
        opacity={visible * (1 - freed)}
      />{/if}
  {/each}
{/snippet}

{#snippet onions(soft: number, caramel: number, spin = 0, depth = 0, add = 1)}
  {@const tilt = 36 * (ease(add, 0.01, 0.17) - ease(add, 0.78, 0.97))}
  {@const rad = (tilt * Math.PI) / 180}
  {@const leave = ease(add, 0.78, 1)}
  {@const bx = 74 - 66 * leave}
  {@const by = 52 - 52 * leave}
  {#if leave < 1}<g
      transform="translate({bx} {by}) rotate({tilt})"
      opacity={1 - leave}>{@render bowl()}</g
    >{/if}
  {#each arcs as v (v.i)}
    {@const start = 0.11 + 0.22 * (1 - v.x)}
    {@const slide = ease(add, start, start + 0.11)}
    {@const drop = ease(add, start + 0.1, start + 0.32)}
    {@const sx = mix(21 * v.x, 27, slide)}
    {@const sy = mix(4 * v.y - 3, 0, slide)}
    {@const a = 0.56 * Math.sin(spin)}
    {@const px = 146 + 79 * (v.x * Math.cos(a) - v.y * Math.sin(a))}
    {@const py = 120 + 24 * (v.x * Math.sin(a) + v.y * Math.cos(a))}
    <g
      transform="translate({mix(
        bx + sx * Math.cos(rad) - sy * Math.sin(rad),
        px,
        drop,
      )} {mix(
        by + sx * Math.sin(rad) + sy * Math.cos(rad),
        py,
        drop * drop,
      )}) rotate({v.angle * 0.8 + (1 - drop) * tilt + 14 * a}) scale({mix(
        0.49,
        0.81,
        drop,
      )})"
      opacity={1 - 0.52 * depth}
    >
      {@render crescent(soft, caramel)}
    </g>
  {/each}
{/snippet}

{#snippet glossMarks(amount: number)}
  <g opacity={amount} stroke="#dea76a" stroke-width="2.15" fill="none"
    ><path d="M-73 7 q6 5 20 6 m86 -29 q15 -.2 24 4 M7 17 l11 -1" /></g
  >
{/snippet}

<!-- Vinegar, mustard and syrup first cling to the onions. Stock surrounds the ribbons;
     only the final stir dissolves them into the smooth brown gravy. -->
{#snippet sauce(
  stock: number,
  smooth: number,
  reduced = 0,
  spin = 0,
  mustard = 1,
  syrup = 1,
  folded = 1,
)}
  {@const sw = 0.56 * Math.sin(spin)}
  <ellipse
    cx="146"
    cy="120"
    rx={86 + 8 * stock - 4 * reduced}
    ry={26 + 4 * stock - 3 * reduced}
    fill={`hsl(${35 - 12 * smooth - 3 * reduced} ${47 + 8 * smooth}% ${54 - 16 * smooth - 4 * reduced}%)`}
    stroke="#ab7949"
    stroke-width="1.1"
  />
  {@render onions(1, 0.75, spin, 0.34 * stock + 0.55 * smooth)}
  {#each [0, 1] as kind (kind)}
    {@const amount = kind ? syrup : mustard}
    {@const color = kind ? syrupColor : mustardColor}
    {#if amount > 0 && smooth < 1}
      <g
        transform="translate({(kind ? 167 : 120) + sw * 19} {(kind
          ? 125
          : 114) -
          sw * 5}) scale({Math.sqrt(amount)} {Math.sqrt(amount)})"
        opacity={1 - smooth}
      >
        <path
          d="M-15 2 Q-19 -3 -12 -7 Q-5 -13 3 -8 Q11 -8 16 -4 Q22 2 14 5 Q3 9 -10 6Z"
          fill={color}
          stroke="none"
          opacity={1 - 0.83 * folded}
        />
        <g
          transform="scale({0.4 + folded * 0.75} {0.45 +
            0.39 * folded}) rotate({kind ? -8 : 7})"
          opacity={folded}
        >
          <path
            d="M-44 4 Q-25 -9 -6 -3 T38 -4 M-16 9 Q-3 3 12 7"
            fill="none"
            stroke={color}
            stroke-width={5.5 - 2 * stock}
          />
          <path
            d="M-37 1 q10 -5 19 -4"
            fill="none"
            stroke={kind ? "#b57b45" : "#f1cb73"}
            stroke-width="1.6"
          />
        </g>
      </g>
    {/if}
  {/each}
  <g transform="translate(146 120)">{@render glossMarks(smooth)}</g>
{/snippet}

{#snippet leaf(x = 196, y = 134, angle = -12, size = 1)}
  <g transform="translate({x} {y}) rotate({angle}) scale({size})"
    >{@render bay()}</g
  >
{/snippet}

{#snippet boule(brown: number, glaze = 0)}
  {@render meatball(1, brown)}
  {#if glaze > 0}<g opacity={glaze}>
      <path
        d="M-14 3 Q-8 9 -2 7 Q4 3 9 4 Q13 3 15 0 Q16 10 5 13 Q-9 16 -14 5Z"
        fill="#844526"
        stroke="none"
      />
      <path
        d="M-11 5 q4 4 8 3 m7 -2 4 -1 M-8 -7 q2 -3 5 -3"
        fill="none"
        stroke="#ddab6e"
        stroke-width="1.6"
      />
    </g>{/if}
{/snippet}

{#snippet sidePlate(full = true)}
  <g transform="translate(244 52) scale(.91 .89)">{@render plate()}</g>
  {#if full}{#each balls as xy (xy)}<g
        transform="translate({restX(xy[0])} {restY(xy[1])}) scale(.61)"
        >{@render boule(1)}</g
      >{/each}{/if}
{/snippet}

<!-- Pivot the spoon about its low edge. The viscous syrup draws a longer, thinner
     thread at the end of the pour than the mustard does. -->
{#snippet spoonPour(
  t: number,
  x: number,
  y: number,
  color: string,
  thick: boolean,
)}
  {@const down = ease(t, 0, 0.19) - ease(t, 0.78, 1)}
  {@const tip = ease(t, 0.12, 0.34) - ease(t, 0.8, 1)}
  {@const empty = ease(t, 0.28, 0.76)}
  {@const flow = ease(t, 0.27, 0.39) - ease(t, 0.65, 0.79)}
  {@const spoutY = y - 33 - 16 * (1 - down)}
  {#if flow > 0}
    <path
      d="M{x} {spoutY} Q{x + 4} {spoutY + 6} {x} {mix(
        spoutY,
        y,
        ease(t, 0.27, 0.38),
      )}"
      fill="none"
      stroke={color}
      stroke-width={(thick ? 5.5 : 7) * flow}
    />
  {/if}
  {#if t < 1}<g
      transform="translate({x} {spoutY}) rotate({-46 *
        tip}) scale(.84) translate(12 -3)"
      opacity={1 - ease(t, 0.8, 1)}
    >
      {@render spoon()}
      {#if empty < 1}<path
          d="M-12 1 Q-13 -6 -6 -7 Q-1 -11 5 -7 Q13 -7 12 -3 Q5 1 -10 3Z"
          fill={color}
          stroke="none"
          transform="translate({-7 * empty} {2 * empty}) scale({1 -
            0.72 * empty} {1 - empty})"
        />{/if}
    </g>{/if}
{/snippet}

{#snippet syrupCrock(amount: number)}
  {@render bowl(syrupColor, amount)}
  <g transform="translate(-3 11) scale(.6)">
    <path
      d="M0 -6 q-4 -4 -8 -1 q-6 7 0 14 q4 4 7 1 q5 4 9 -3 q4 -10 -3 -12Z"
      fill="#d5b577"
      stroke="#796b46"
      stroke-width="1.5"
    />
    <path d="M0 -6 q0 -5 5 -6" stroke="#586d40" fill="none" />
  </g>
{/snippet}
