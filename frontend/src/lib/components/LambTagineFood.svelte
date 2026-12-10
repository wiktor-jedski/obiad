<svelte:options namespace="svg" />

<script module lang="ts">
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { counterBase } from "./CarbonaraFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { onion } from "./ChickenCouscousFood.svelte";
  import { carrotDie } from "./PoultryHeartGoulashFood.svelte";
  import { lamb } from "./LambRoganJoshFood.svelte";
  import { saffron } from "./LambBiryaniFood.svelte";
  import { cube } from "./RoastedPumpkinWithFetaFood.svelte";
  import { plate } from "./PierogiFood.svelte";
  import {
    tipPose,
    feedPose,
  } from "./PastaWithMincedMeatAndSpinachFood.svelte";
  export { tagine, morsel, hotPad };
  export const meat = [
    [-49, -5],
    [-8, -10],
    [43, -8],
    [-59, 8],
    [-18, 10],
    [34, 10],
    [69, 2],
  ];
  export const pumpkins = [
    [-67, -3],
    [9, -8],
    [57, 4],
    [-34, -10],
    [-36, 7],
    [9, 9],
    [64, -6],
    [40, 4],
    [25, -9],
    [-6, 4],
  ];
  export const fruits = [
    [-26, -6],
    [21, 3],
    [56, -5],
    [-75, 1],
    [10, 10],
    [-44, 4],
    [38, -14],
    [-8, -12],
    [65, 8],
    [33, 11],
    [-16, 3],
    [2, -4],
  ];
  const veg = sites(39),
    grit = sites(48),
    flecks = sites(14);
  const colors = ["#eee1b9", "#997343", "#d7b783", "#bd4827", "#965330"];
  export const gravy = "#a75b30";
  export const flipTime = (p: number) => meat.length * part(p, 0.4, 0.94);
  export const swirlTime = (step: number, p: number) =>
    step === 9
      ? part(p, 0.56, 0.94)
      : step === 11
        ? part(p, 0.52, 0.9)
        : step === 12
          ? part(p, 0.69, 0.97)
          : step === 15
            ? part(p, 0.035, 0.68)
            : step === 18
              ? part(p, 0.35, 0.6)
              : 0;
  function pose(
    t: number,
    x: number,
    y: number,
    n: number,
    den: number,
    tx: number,
    ty: number,
  ) {
    return t === 1
      ? `translate(${tx} ${ty})`
      : feedPose(t, 0, -43, 45, x, y, n / den, tx, ty);
  }
</script>

{#snippet hotPad()}
  <!-- Isolate the wooden trivet in the shared stove-to-counter drawing, without its burner. -->
  <svg
    x="-67"
    y="-16"
    width="134"
    height="34"
    viewBox="131.83 149.26 103.18 26.18"
    overflow="hidden">{@render counterBase(1, 0)}</svg
  >
{/snippet}

{#snippet quarter(i: number)}
  <!-- Convex wrinkled skin, with the two flat cut edges meeting at the corner. -->
  <g transform="rotate({(i * 81) % 360})"
    ><path
      d="M-5 4l.2 -9q7 -1 10 5q1 2 .3 4Z"
      fill="#d9843f"
      stroke="#9b532c"
      stroke-width="1.05"
    /><path
      d="M-4.3 2.4V-4q4 -1 6 1M-4 3l8 .2"
      fill="none"
      stroke="#f3ad60"
      stroke-width="1.25"
    /><path
      d="m0 -.7 1.8 1.1 1.2 -.3"
      fill="none"
      stroke="#ad6330"
      stroke-width=".9"
    /></g
  >
{/snippet}
{#snippet morsel(
  kind: "lamb" | "squash" | "fruit",
  i: number,
  brown = 1,
  depth = 0.34,
  coat = 0.45,
)}
  {#if kind === "lamb"}<g transform="scale(.86 .78)"
      >{@render lamb(i, brown, depth, coat)}</g
    >
  {:else if kind === "squash"}<g
      transform="rotate({(i % 3) * 12 - 12}) scale(.78 .67)"
      >{@render cube(0)}<path
        d="m-7 -1 7 3 6 -3"
        fill="none"
        stroke="#bc6b30"
        opacity={coat}
      /></g
    >
  {:else}<g transform="scale(1.05 .85)">{@render quarter(i)}</g>{/if}
{/snippet}
{#snippet source(t: number, visible: number)}
  {#if t < 1 && visible > 0}<g
      transform={tipPose(t, 0, -43, 45, 67)}
      opacity={visible}>{@render plate()}</g
    >{/if}
{/snippet}

<!-- The rim is at (0,0). New additions get the same landing sites they occupy in later shots. -->
{#snippet tagine(step: number, p: number, served = 0)}
  {@const wave = Math.sin(swirlTime(step, p) * Math.PI * 4)}
  {@const oil = step === 9 ? ease(p, 0.04, 0.18) : 1}
  {@const vegT = step === 9 ? part(p, 0.23, 0.55) : 1}
  {@const soft = step === 9 ? ease(p, 0.55, 0.94) : 1}
  {@const spice = step === 11 ? ease(p, 0.55, 0.9) : Number(step > 11)}
  {@const water = step === 14 ? ease(p, 0.22, 0.78) : Number(step > 14)}
  {@const reduction =
    step === 16
      ? 0.18 * ease(p, 0.35, 0.96)
      : step === 17
        ? 0.18 + 0.65 * ease(p, 0.26, 0.95)
        : step === 18
          ? 0.83 + 0.17 * ease(p, 0.51, 0.89)
          : Number(step > 18)}
  {@const depth = water * (0.97 - 0.59 * reduction)}
  {@const wet = water * (1 - 0.07 * reduction)}
  <ellipse
    rx={76 * oil}
    ry={14 * oil}
    cx={-1}
    cy="2"
    fill="#c7a64e"
    stroke="none"
  />
  <path
    d="M-56 0q13 -6 33 -5m42 16q17 0 29 -4"
    stroke="#f1d17f"
    opacity={oil}
    fill="none"
    stroke-width="2"
  />
  {#if wet > 0}
    <ellipse
      cx={10 * (1 - water)}
      cy={4 * (1 - water) + 1.5 * reduction}
      rx={91 * Math.sqrt(wet)}
      ry={20.3 * Math.sqrt(wet)}
      fill={`hsl(${31 - 8 * reduction} 56% ${54 - 16 * reduction}%)`}
      stroke="#ab733c"
      stroke-width="1.2"
    />
  {/if}
  {@const vegVisible = step === 9 ? ease(p, 0.2, 0.245) : 1}
  {@render source(vegT, vegVisible)}
  <g opacity={vegVisible * (1 - 0.39 * depth)}>
    {#each veg as s (s.i)}
      <g
        transform={pose(
          vegT,
          s.x,
          s.y,
          s.i,
          38,
          78 * s.x + 10 * wave * s.y,
          15 * s.y - 2 * wave * s.x,
        )}
        ><g
          transform="rotate({s.angle + 13 * wave}) scale({s.i % 3
            ? 0.86
            : 0.91} {0.88 - 0.18 * soft})"
          >{#if s.i % 3}{@render carrotDie()}{:else}{@render onion(
              soft,
              0.36 * soft,
              0.48 * spice,
            )}{/if}</g
        ></g
      >
    {/each}
  </g>
  {#if step >= 10}
    {@const load = step === 10 ? part(p, 0, 0.4) : 1}
    {@render source(load, 1)}
    {#each meat as m, i (m)}
      {@const turn = step === 10 ? part(flipTime(p) - i, 0.23, 0.73) : 1}
      {@const bounce = Math.sin(Math.PI * turn)}
      {#if i >= served}
        <g
          transform={pose(
            load,
            ((i % 4) - 1.4) * 0.41,
            ((i % 3) - 1) * 0.5,
            i,
            6,
            m[0] + wave * 5 * Math.cos(i),
            m[1] + wave * 3 * Math.sin(i) - 10 * bounce,
          )}
        >
          <g transform="rotate({turn * 360}) scale(1 {1 - 0.38 * bounce})"
            >{@render morsel(
              "lamb",
              i,
              turn,
              depth,
              0.43 * spice + 0.15 * reduction,
            )}</g
          >
        </g>
      {/if}
    {/each}
  {/if}
  {#if step >= 12}
    {@const load = step === 12 ? part(p, 0.29, 0.69) : 1}
    {@const vis = step === 12 ? ease(p, 0.26, 0.31) : 1}
    {@const honey = step === 12 ? ease(p, 0.08, 0.23) : 1}
    <path
      d="M-34 -2q8 -5 16 -1t14 -.2q7 -1 13 1"
      fill="none"
      stroke="#e8ab43"
      stroke-width="3.4"
      opacity={honey * (1 - 0.88 * (step === 12 ? ease(p, 0.68, 0.94) : 1))}
    />
    {@render source(load, vis)}
    <g opacity={vis}
      >{#each fruits as m, i (m)}{#if i >= served}<g
            transform={pose(
              load,
              ((i % 4) - 1.5) * 0.49,
              (Math.floor(i / 4) - 1) * 0.55,
              i,
              11,
              m[0] - wave * 5 * Math.sin(i),
              m[1] - wave * Math.cos(i) * 2,
            )}>{@render morsel("fruit", i)}</g
          >{/if}{/each}</g
    >
  {/if}
  {#if step >= 11}
    {@const load = step === 11 ? part(p, 0.03, 0.5) : 1}
    {@const stir = step === 11 ? ease(p, 0.54, 0.88) : 1}
    {@render source(load, 1)}
    {#each grit as s (s.i)}
      {@const kind = s.i % 5}
      {@const sx = (kind - 2) * 0.34 + 0.14 * s.x}
      {@const sy = s.y * 0.63}
      <g
        transform={pose(
          load,
          sx,
          sy,
          s.i,
          47,
          mix(sx * 80, 78 * s.x, stir) + wave * s.y * 10,
          mix(s.y * 4, 15 * s.y, stir) + wave * s.x * 2,
        )}
        opacity={1 - stir * 0.59 - 0.16 * depth}
      >
        {#if kind === 3}<g transform="scale(.63)">{@render saffron(s.i)}</g>
        {:else}<path
            d={kind === 0
              ? "m-2.7 -.8 2 -1.5 3.2 .9 -.4 2.6 -3.2 .2Z"
              : "m-2 .4 .5 -1.2 1.2 -.8 2 .6 .8 1.5 -2.2 .9Z"}
            fill={colors[kind]}
            stroke={kind === 0 ? "#ab905e" : colors[kind]}
            stroke-width=".65"
          />{/if}
      </g>
    {/each}
  {/if}
  {#if water > 0}
    <!-- Broth goes over the lamb when water is poured; as it reduces, browned faces reappear. -->
    <ellipse
      cx={10 * (1 - water)}
      cy={3 * (1 - water) + 1.3 * reduction}
      rx={91 * Math.sqrt(wet)}
      ry={20.3 * Math.sqrt(wet)}
      fill={gravy}
      opacity={depth * 0.73}
      stroke="none"
    />
    <g stroke="#f0c283" fill="none" stroke-width="1.5" opacity={water}
      ><path
        d="M-82 1q7 -3 13 -4m19 -8q8 -3 14 -2m54 28q8 1 17 -1m29 -15q8 -1 12 1"
      />
      {#each flecks as s (s.i)}<ellipse
          cx={81 * s.x + wave * 3}
          cy={16 * s.y}
          rx={1.4 + (s.i % 3)}
          ry=".65"
          fill="#e2aa5d"
          stroke="none"
        />{/each}
    </g>
  {/if}
  {#if step >= 18}
    {@const load = step === 18 ? part(p, 0.015, 0.35) : 1}
    {@render source(load, 1)}
    {#each pumpkins as m, i (m)}{#if i >= served}<g
          transform={pose(
            load,
            ((i % 5) - 2) * 0.35,
            (Math.floor(i / 5) - 0.5) * 0.9,
            i,
            9,
            m[0] + wave * 7 * Math.cos(i),
            m[1] + wave * 2 * Math.sin(i),
          )}
          ><g
            transform="scale(1 {1 -
              0.12 * (step === 18 ? ease(p, 0.58, 0.9) : 1)})"
            >{@render morsel("squash", i, 1, 0, reduction)}</g
          ></g
        >{/if}{/each}
  {/if}
{/snippet}
