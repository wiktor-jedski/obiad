<svelte:options namespace="svg" />

<script module lang="ts">
  import { bean } from "./EasyWhiteBeanSoupFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { pan } from "./BlackBeanMeatStewFeijoadaFood.svelte";
  import { pancetta } from "./CarbonaraFood.svelte";
  import { cookedDie } from "./MeatCroquettesFood.svelte";
  import { bowl, ease, mix } from "./ZucchiniKitchen.svelte";
  import { cupPour } from "./OssobucoFood.svelte";

  export {
    navy,
    beansInPot,
    liquid,
    fat,
    baconBit,
    bacon,
    onionBit,
    onion,
    stockBowl,
    bakedPot,
    quantity,
    waterPour,
  };
  export const beans = sites(44),
    cubes = sites(18),
    dice = sites(32);
  export const water = "#a4cdd1",
    stock = "#d5bd85";
  // All food and liquid surfaces are drawn about the Dutch oven's inner rim at (0,0).
  export function point(
    x: number,
    y: number,
    scale: number,
    angle: number,
    dx: number,
    dy: number,
  ) {
    const a = (angle * Math.PI) / 180;
    return [
      x + scale * (dx * Math.cos(a) - dy * Math.sin(a)),
      y + scale * (dx * Math.sin(a) + dy * Math.cos(a)),
    ];
  }
</script>

{#snippet quantity(x: number, y: number, text: string)}
  {@const width = 8 * text.length + 12}
  <g transform="translate({x} {y})">
    <rect
      x={-width / 2}
      y="-10"
      {width}
      height="20"
      rx="6"
      fill="#f5e7cc"
      stroke="#766446"
      stroke-width="1.5"
    />
    <text
      y="4.3"
      text-anchor="middle"
      fill="#44392e"
      stroke="none"
      font-family="system-ui,sans-serif"
      font-size="12.5"
      font-weight="700">{text}</text
    >
  </g>
{/snippet}
{#snippet waterPour(t: number, x: number, y: number, amount = "")}
  {#if t < 1}<g opacity={1 - ease(t, 0.83, 1)}>
      {@render cupPour(t, x, y - 50, x - 4, y, water, 1, 0.72)}
      {#if amount}{@render quantity(x + 77, y - 57, amount)}{/if}
    </g>{/if}
{/snippet}

{#snippet navy(i: number, plump = 1, coated = 0, baked = 0)}
  {@render bean(i, plump)}
  {#if coated > 0}
    <g opacity={coated}>
      <path
        d="M-7 1C-9 -2 -6 -6 -2 -6Q3 -7 7 -3Q9 0 6 3Q4 6 1 4Q-1 1 -3 3Q-6 5 -7 1Z"
        fill={`hsl(${31 - 9 * baked + (i % 3)} 57% ${57 - 13 * baked - (i % 4)}%)`}
        stroke="#804325"
        stroke-width="1.15"
      />
      <path
        d="M-3.8 1q2-2.8 4.3-1.6"
        stroke="#9b5b32"
        stroke-width="1.15"
        fill="none"
      /><path
        d="M-.6 -4q2.5 -.8 4 .3"
        stroke="#ecba84"
        stroke-width="1.2"
        fill="none"
      />
    </g>
  {/if}
{/snippet}
{#snippet beansInPot(plump = 1, coated = 0, baked = 0, angle = 0)}
  {#each beans as b (b.i)}
    <g
      transform="translate({74 *
        (b.x * Math.cos(angle) - b.y * Math.sin(angle))} {15 *
        (b.y * Math.cos(angle) + b.x * Math.sin(angle))}) rotate({b.angle +
        15 * Math.sin(angle)}) scale(.79 .70)"
      >{@render navy(b.i, plump, coated, baked)}</g
    >
  {/each}
{/snippet}
{#snippet liquid(amount: number, color: string, opacity = 1, startX = 22)}
  {#if amount > 0}
    <g
      transform="translate({startX * (1 - amount)} {2 *
        (1 - amount)}) scale({amount})"
      {opacity}
    >
      <ellipse rx="81" ry="18.7" fill={color} stroke="none" />
      <path
        d="M-65 -3q8 -3 15 -3m21 19q8 1.5 15 1m49 -25q8 .3 14 2m4 15 10 -2"
        fill="none"
        stroke="#fff0cf"
        stroke-width="1.45"
        opacity=".77"
      />
    </g>
  {/if}
{/snippet}
{#snippet baconBit(i: number, brown: number)}
  <g
    transform="rotate({i % 2 ? 7 : -7}) scale({0.99 - 0.11 * brown} {0.91 -
      0.11 * brown})">{@render pancetta(brown)}</g
  >
{/snippet}
{#snippet bacon(brown: number, angle = 0)}
  {#each cubes as b (b.i)}<g
      transform="translate({69 *
        (b.x * Math.cos(angle) - b.y * Math.sin(angle))} {13 *
        (b.y * Math.cos(angle) + b.x * Math.sin(angle))}) rotate({b.angle *
        0.34})">{@render baconBit(b.i, brown)}</g
    >{/each}
{/snippet}
{#snippet fat(rendered: number)}
  {#if rendered > 0}
    {#each cubes as c (c.i)}<ellipse
        cx={63 * c.x}
        cy={12 * c.y}
        rx={(11 + (c.i % 3) * 3) * rendered}
        ry={(4 + (c.i % 3)) * rendered}
        fill="#deaf69"
        opacity=".82"
        stroke="none"
      />{/each}
    <g opacity={rendered * 0.85}
      ><ellipse
        rx={73 * rendered}
        ry={15 * rendered}
        fill="#d5a35b"
        stroke="none"
      /><path
        d="M-63 2q6 -3 14 -3m23 10q8 1.5 14 .7m31 -17 13 1m8 13 9 -2"
        stroke="#f6daa1"
        fill="none"
        stroke-width="1.8"
      /></g
    >
  {/if}
{/snippet}
{#snippet onionBit(soft: number)}<g
    transform="scale({0.71 - 0.035 * soft} {0.71 - 0.22 * soft})"
    >{@render cookedDie(0.48 * soft)}</g
  >{/snippet}
{#snippet onion(soft: number, angle = 0)}
  {#each dice as d (d.i)}<g
      transform="translate({71 *
        (d.x * Math.cos(angle) - d.y * Math.sin(angle))} {14 *
        (d.y * Math.cos(angle) + d.x * Math.sin(angle))}) rotate({d.angle})"
      >{@render onionBit(soft)}</g
    >{/each}
{/snippet}
{#snippet stockBowl(level: number)}
  {@render bowl()}
  {#if level > 0}<g
      transform="translate(0 {5 * (1 - level)}) scale({Math.sqrt(level)})"
      ><ellipse rx="64" ry="13.8" fill={stock} stroke="none" /><path
        d="M-48 -3q10 -4 23 -4m39 14q10 1 19 -3"
        stroke="#f4e3b8"
        stroke-width="1.8"
        fill="none"
      /></g
    >{/if}
{/snippet}
{#snippet bakedPot(baked: number, dry = 0, added = 0)}
  {@render pan(0, 0, "#59331f")}
  <!-- The glossy sauce contracts toward the middle, leaving a dark sticky tide mark. -->
  <ellipse rx="80.6" ry="18.8" fill="#6c3823" stroke="none" />
  <ellipse
    cy={1.4 * baked}
    rx={80 - 6 * baked - 9 * dry + 8 * added}
    ry={18.2 - 3 * baked - 3.5 * dry + 3 * added}
    fill={`hsl(${22 + 5 * added} 53% ${34 - 8 * baked - 5 * dry + 10 * added}%)`}
    stroke="none"
  />
  {#if baked > 0}<path
      d="M-77 -1q1 -6 21 -10l12 -1 4 -2m61 -2q18 1 28 4l13 3m-118 20q11 6 29 6l12 1m30 -1 13 -2"
      stroke="#4c291e"
      stroke-width={1 + 2 * baked}
      fill="none"
      opacity={baked}
    />{/if}
  {@render bacon(1)}{@render onion(1)}{@render beansInPot(1, 1, baked)}
  {#if dry > 0}<g fill="#a96a41" opacity={dry * (1 - added)} stroke="none"
      ><path
        d="M-49 0q8 -7 17 -6l7 3 -8 3 -7 -1 -6 3Zm73 -4 8 -4 13 2 -3 3 -10 -1 -4 2Zm-28 15 6 -4 9 1 -4 2Z"
      /></g
    >{/if}
  <path
    d="M-70 2q4 2 11 1m40 -13q6 -1 11 0m18 18q7 1 15 -1m18 -10 8 -1"
    stroke="#ecb579"
    fill="none"
    stroke-width={mix(1.1, 2.1, baked)}
    opacity={0.88 - 0.6 * dry + 0.42 * added}
  />
{/snippet}
