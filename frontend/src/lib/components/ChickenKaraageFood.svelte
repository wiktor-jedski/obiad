<svelte:options namespace="svg" />

<script module lang="ts">
  import { cube } from "./ChickenCouscousFood.svelte";
  import { bowl, ease, mix } from "./ZucchiniKitchen.svelte";
  import { pot } from "./OssobucoFood.svelte";
  import { burner } from "./CarbonaraFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import Rack from "./TonkatsuPorkRack.svelte";
  import { paper } from "./ExtraCrispyChickenWingsFood.svelte";

  export { bite, liquidBowl, oilPot, linedRack, towelSheet };
  export const bits = sites(34);
  export const pieces = Array.from({ length: 12 }, (_, i) => {
    const col = i % 4,
      row = Math.floor(i / 4),
      batch = Math.floor(i / 6),
      slot = i % 6;
    return {
      i,
      batch,
      slot,
      a: ((i * 17) % 43) - 21,
      size: slot === 3 ? 1.22 : 1 - (i % 3) * 0.035,
      bx: (col - 1.5) * 32 + (row % 2) * 5,
      by: (row - 1) * 11,
      px: (col - 1.5) * 29 + (row % 2) * 3,
      py: (row - 1) * 11,
      ox: ((slot % 3) - 1) * 52 + (slot < 3 ? -9 : 9),
      oy: slot < 3 ? -8 : 8,
      rx: ((i % 4) - 1.5) * 44 + (row % 2) * 7,
      ry: (row - 1) * 14,
      sx: (col - 1.5) * 35 + (row % 2) * 9,
      sy: (row - 1) * 18,
    };
  });
  const crust =
    "M-10 -4 -8 -6.3 -6.3 -6 -5 -8.7 -2 -8.3 0 -9.5 2.4 -8.5 4 -8.9 6 -6.8 8.3 -6.6 8.6 -4.7 10.4 -3.2 9.9 -1 11 .8 9.6 3.2 9.5 5.3 6.8 6.2 5 7.9 2.4 7.4 .3 9 -2.3 8.2 -4.4 8.7 -6.1 6.8 -8.7 6.3 -8.9 4.6 -10.6 3 -9.8 .8 -11 -.8Z";
</script>

{#snippet bite(i: number, marinade = 0, starch = 0, fried = 0, twice = 0)}
  <g transform="rotate({pieces[i].a}) scale({pieces[i].size})">
    {#if starch < 1}
      {@render cube(0, 0)}
      {#if marinade > 0}<g opacity={marinade}>
          <path
            d="M-9 -4 L-3 -8 Q-1 -9 2 -8 L9 -5 Q11 -3 10 0 L8 6 L-2 8 L-9 4Z"
            fill="#854527"
            fill-opacity=".49"
            stroke="#92563e"
            stroke-width="1"
          />
          <path
            d="M-7 -4q3 -4 7 -3 m2 1 4 1 M5 3l2 -3"
            fill="none"
            stroke="#efba95"
            stroke-width="1.45"
          />
          <path
            d="m-5 .3 1.3 -.35 m4 -4 1.2 .3"
            stroke="#dfbd83"
            stroke-width="1.35"
          />
        </g>{/if}
    {/if}
    {#if starch > 0}<g opacity={starch}>
        <path
          d={crust}
          fill={`hsl(${42 - 15 * fried - 3 * twice} ${31 + 28 * fried}% ${91 - 43 * fried - 14 * twice}%)`}
          stroke={`hsl(${36 - 12 * fried} 38% ${54 - 24 * fried - 7 * twice}%)`}
          stroke-width="1.5"
        />
        <path
          d="M-8 -3 -5 -6 -2.5 -6.1 -.7 -7.3 1.4 -6.1 4.2 -6.6 6.8 -5.3 4.7 -3.9 3.7 -2.1 1.4 -2.8 -1.3 -.7 -3.6 -1.6 -5.1 -.8Z M-6.1 3.4 -4.8 1.4 -3.4 2.6 -2.3 2 -1.6 3.9 -3.6 5Z"
          fill={`hsl(${46 - 11 * fried - 4 * twice} 77% ${98 - 31 * fried - 16 * twice}%)`}
          stroke="none"
        />
        <path
          d="m-6 -3 1.5 -1.8 1.9 .1 m3.5 2.7 1.6 -1.4 1.4 .2 M7 -.4 5.7 1.4 6 3 M-1 6l1.5 -1.4 2.2 .3"
          fill="none"
          stroke={`hsl(${37 - 12 * fried} 49% ${78 - 42 * fried - 11 * twice}%)`}
          stroke-width="1.3"
        />
        <path
          d="m-6.5 1 .8 -.5 M2 -5.5l.8 -.2 M2.3 2.2l1 -.7"
          stroke={`hsl(39 71% ${98 - 20 * fried - 14 * twice}%)`}
          stroke-width="1.25"
        />
      </g>{/if}
  </g>
{/snippet}

{#snippet liquidBowl(level = 1, diluted = 1, blended = 1)}
  <g transform="scale(1.34 1.08)">{@render bowl()}</g>
  {#if level > 0}
    <g transform="translate({-16 * (1 - level)} 0) scale({Math.sqrt(level)})">
      <ellipse
        rx="86"
        ry="15"
        fill={`hsl(${21 + 3 * diluted} 48% ${22 + 8 * diluted}%)`}
        stroke="none"
      />
      <path
        d="M-70 -4q6 -3 17 -4m67 18q16 -1 27 -3"
        fill="none"
        stroke="#c1855d"
        stroke-width="1.5"
        opacity=".8"
      />
      {#if blended > 0}<g opacity={blended}
          >{#each bits as b (b.i)}<path
              transform="translate({78 * b.x} {11 * b.y}) rotate({b.angle})"
              d="m-1.4 .4 1.1 -1 1.7 .3"
              stroke={b.i % 3 ? "#d3a568" : "#e5c798"}
              stroke-width="1.45"
              fill="none"
            />{/each}</g
        >{/if}
    </g>
  {/if}
{/snippet}

{#snippet oilPot(id: string, level: number, heat: number, t: number)}
  {@render burner(160, 179, heat)}
  {@render pot("#776951")}
  <clipPath id="{id}-oil"
    ><ellipse cx="160" cy="93" rx="94.3" ry="23.2" /></clipPath
  >
  <g clip-path="url(#{id}-oil)">
    <ellipse
      cx="160"
      cy="93"
      rx="94.2"
      ry="23.2"
      fill="#746650"
      stroke="none"
    />
    {#if level > 0}<g
        transform="translate({mix(158, 160, level)} {mix(
          106,
          100,
          level,
        )}) scale({Math.sqrt(level)})"
      >
        <ellipse
          rx="91"
          ry="17.5"
          fill="#d5ab4d"
          stroke="#a5843c"
          stroke-width="1.3"
        />
        <path
          d="M-79 -5q15 -7 33 -7m33 26q18 2 32 -1m18 -20 11 1"
          fill="none"
          stroke="#edd58b"
          stroke-width="2.1"
        />
        {#if heat > 0}<g
            opacity={ease(heat, 0.22, 0.93)}
            stroke="#f9e8ab"
            fill="none"
            stroke-width="1.6"
          >
            <path
              d="M-60 1q8 -3 16 -1t14 -.8 M22 4q6 -2 12 -.8t12 -1.1"
              transform="translate({2 * Math.sin(16 * t)} {Math.sin(20 * t)})"
            />
          </g>{/if}
      </g>{/if}
  </g>
{/snippet}

{#snippet towelSheet(index: number, descend: number, wet: number)}
  {@const x = (index ? 45 : -45) + (index ? -6 : 26) * (1 - descend)}
  <g
    transform="translate({x} {-4 - 60 * (1 - descend)}) rotate({(index
      ? -4
      : 3) +
      (index ? 5 : -5) * (1 - descend)}) scale(.89 1.56)"
  >
    {@render paper(wet)}
  </g>
{/snippet}
{#snippet linedRack(wet = 0)}
  <Rack />{@render towelSheet(0, 1, wet)}{@render towelSheet(1, 1, wet)}
{/snippet}
