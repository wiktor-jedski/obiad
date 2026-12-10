<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { ease, mix } from "./ZucchiniKitchen.svelte";
  import { crystals, mill } from "./IrishStewFood.svelte";
  import { feedPose } from "./PastaWithMincedMeatAndSpinachFood.svelte";
  import { grains, longGrain } from "./CurryRiceWithChickenFood.svelte";
  import { cube } from "./BeefStewFood.svelte";
  import { mince } from "./CabbageRollFood.svelte";
  import { prune } from "./BigosFood.svelte";
  import { allium, onions } from "./BeefPumpkinStewFood.svelte";
  import { garlicMash } from "./PaprikaCreamPorkStewFood.svelte";

  export {
    raisin,
    chunk,
    fruit,
    onionLayer,
    meatLayer,
    riceLayer,
    surfaceGrains,
    fruitLayer,
    seasoned,
    finished,
  };
  export const dryFruit = sites(19).map((s) => ({ ...s, plum: s.i % 3 === 0 }));
  export const clumps = [
    [111, 91],
    [143, 101],
    [176, 84],
    [212, 95],
  ];
  const cubes = [
    [103, 87],
    [137, 76],
    [179, 79],
    [212, 86],
    [113, 101],
    [151, 98],
    [187, 105],
    [224, 98],
  ];
  const ground = sites(38);
  const garlic = sites(7);
  const garnish = sites(26);
  const topGrains = sites(29);
  const seasoning = sites(20).map((s) => [160 + 77 * s.x, 95 + 15 * s.y]);
</script>

{#snippet raisin()}
  <path
    d="M-7 -1Q-7 -5 -3 -5Q0 -7 4 -5Q8 -5 7 -1Q9 2 4 4Q1 7 -3 4Q-7 5 -7 -1Z"
    fill="#8f522c"
    stroke="#5d3925"
    stroke-width="1.1"
  />
  <path
    d="M-5 0q1 -3 4 -2q3 1 4 -2M-2 2q2 -2 5 -1"
    stroke="#c0894e"
    fill="none"
    stroke-width="1.15"
  />
{/snippet}
{#snippet chunk(i: number)}
  <g transform="rotate({(i % 3) * 16 - 15})"
    ><path
      d="M-6 2l1 -7 8 -3q5 3 4 9l-5 5Z"
      fill="#51313e"
      stroke="#382733"
      stroke-width="1.1"
    /><path
      d="M-5 -5L3 -8 6 -4 0 1 -6 2Z"
      fill="#9d6870"
      stroke="#714650"
      stroke-width=".7"
    /><path
      d="m-3 -3 3 -2m2 6 2 -1"
      fill="none"
      stroke="#c48e8d"
      stroke-width="1"
    /></g
  >
{/snippet}
{#snippet fruit(plum: boolean, i: number, soak = 1)}
  <g transform="rotate({((i % 4) - 1.5) * 13}) scale({0.83 + 0.17 * soak})">
    {#if plum}<g transform="scale(.48 .40)">{@render prune()}</g
      >{:else}{@render raisin()}{/if}
  </g>
{/snippet}

{#snippet onionLayer(load: number, soft: number, wave = 0, depth = 0)}
  <g opacity={1 - 0.58 * depth}>
    {#each onions as s (s.i)}
      {@const x = 160 + 78 * s.x + 5 * wave * Math.cos(s.i)}
      {@const y = 93 + 16 * s.y + wave * Math.sin(s.i)}
      <g
        transform={load === 1
          ? `translate(${x} ${y})`
          : feedPose(load, 145, 54, 39, s.x, s.y, s.i / 33, x, y)}
        ><g transform="rotate({s.angle + soft * 12})"
          >{@render allium(s.i, soft)}</g
        ></g
      >
    {/each}
  </g>
{/snippet}

{#snippet meatLayer(
  load: number,
  loose: number,
  brown: number,
  depth: number,
  wave = 0,
)}
  {#each ground as s (s.i)}
    {@const group = s.i % 4}
    {@const at = clumps[group]}
    {@const split = ease(loose * 4, group + 0.21, group + 0.8)}
    {@const x =
      mix(at[0] + s.x * 12, 160 + 79 * s.x, split) + 4 * wave * Math.cos(s.i)}
    {@const y =
      mix(at[1] + s.y * 5, 94 + 17 * s.y, split) + 1.4 * wave * Math.sin(s.i)}
    <g
      transform={load === 1
        ? `translate(${x} ${y})`
        : feedPose(
            load,
            146,
            52,
            48,
            -0.44 + s.x * 0.42,
            s.y * 0.62,
            0.3 + group * 0.15,
            x,
            y,
          )}
    >
      <g
        transform="rotate({s.angle}) scale({0.69 + (s.i % 3) * 0.065} {0.71 -
          0.22 * depth})"
        opacity={1 - 0.31 * depth}>{@render mince(brown)}</g
      >
    </g>
  {/each}
  {#each clumps as at, i (at)}
    {@const split = ease(loose * 4, i + 0.21, i + 0.8)}
    {#if split < 1}<g
        transform={feedPose(
          load,
          146,
          52,
          48,
          -0.42,
          (i - 1.5) * 0.24,
          0.3 + i * 0.15,
          at[0],
          at[1],
        )}
        opacity={1 - split}
      >
        <path
          d="M-11 0q-1 -8 3 -7q3 0 1 6q-1 6 2 5q2 0 4 -9q2 -6 5 -2q1 2 -1 7q0 3 2 2l4 -8"
          stroke="#a65e59"
          stroke-width="5"
          fill="none"
        /><path
          d="M-11 -1q1 -5 3 -5m4 8q2 1 4 -6m4 4 3 -6"
          stroke="#eaa19a"
          stroke-width="2"
          fill="none"
        />
      </g>{/if}
  {/each}
  {#each cubes as at, i (at)}
    {@const x = at[0] + 6 * wave * Math.cos(i)}
    {@const y = at[1] + 2 * wave * Math.sin(i)}
    <g
      transform={load === 1
        ? `translate(${x} ${y})`
        : feedPose(
            load,
            146,
            52,
            48,
            0.23 + (i % 3) * 0.23,
            ((i % 4) - 1.5) * 0.34,
            i / 10,
            x,
            y,
          )}
    >
      <g transform="rotate({((i % 3) - 1) * 9}) scale(.63 .56)"
        ><svg
          x="-17"
          y="-14"
          width="34"
          height={33 - 17 * depth}
          overflow="hidden"
          ><g transform="translate(17 14)"
            >{@render cube(brown, depth * 0.42)}</g
          ></svg
        ></g
      >
    </g>
  {/each}
  {#each garlic as s (s.i)}
    {@const x = 160 - 63 * s.x + wave * 4}
    {@const y = 92 + 12 * s.y}
    <g
      transform={load === 1
        ? `translate(${x} ${y})`
        : feedPose(
            load,
            146,
            52,
            48,
            0.22 * s.x,
            -0.74 + 0.14 * s.y,
            0.85 + (0.14 * s.i) / 6,
            x,
            y,
          )}
      ><g
        transform="scale({0.55 - 0.25 * brown} {0.51 - 0.27 * brown})"
        opacity={1 - 0.57 * depth}>{@render garlicMash()}</g
      ></g
    >
  {/each}
{/snippet}

{#snippet riceLayer(load: number, cook: number, gold: number, wave = 0)}
  {#if cook > 0}<path
      d="M66 95Q66 86 82 83Q92 76 109 76Q123 69 143 72Q155 66 172 70Q188 68 200 74Q220 72 234 82Q250 83 253 91Q257 99 241 103Q229 112 210 110Q197 118 174 114Q157 119 141 114Q123 117 108 111Q91 112 81 105Q67 105 66 95Z"
      fill="#e6bb65"
      stroke="#bd9649"
      stroke-width="1"
      opacity={cook}
    />{/if}
  {#each grains as s (s.i)}
    {@const x = 160 + (81 + 6 * cook) * s.x + 4 * wave * Math.cos(s.i)}
    {@const y =
      93 +
      (17 + 2 * cook) * s.y -
      cook * (2 + 3 * (1 - s.x * s.x - s.y * s.y)) +
      wave * 1.6 * Math.sin(s.i)}
    <g
      transform={load === 1
        ? `translate(${x} ${y})`
        : feedPose(load, 146, 60, 38, s.x, s.y, s.i / 85, x, y)}
      ><g transform="rotate({s.angle + 17 * wave}) scale({0.87 + 0.22 * cook})"
        >{@render longGrain(s.i, cook, gold * (0.6 + 0.12 * (s.i % 4)))}</g
      ></g
    >
  {/each}
{/snippet}

{#snippet surfaceGrains(cook: number, wave = 0)}
  {#if cook > 0}<g opacity={cook}>
      {#each topGrains as s (s.i)}
        <g
          transform="translate({160 + 88 * s.x + 4 * wave * Math.cos(s.i)} {91 +
            18 * s.y +
            1.6 * wave * Math.sin(s.i)}) rotate({s.angle +
            17 * wave}) scale(1.10)"
        >
          {@render longGrain(s.i, cook, 0.23 + 0.1 * (s.i % 4))}
        </g>
      {/each}
    </g>{/if}
{/snippet}

{#snippet fruitLayer(load: number, fold: number, wave = 0)}
  {#each garnish as s (s.i)}
    {@const x = 160 + s.x * mix(40, 81, fold) + wave * 8 * Math.cos(s.i)}
    {@const y = 91 + s.y * mix(6, 18, fold) - Math.abs(wave) * (3 + (s.i % 4))}
    <g
      transform={load === 1
        ? `translate(${x} ${y})`
        : feedPose(load, 146, 50, 42, s.x, s.y, s.i / 25, x, y)}
      ><g
        transform="rotate({s.angle + 14 * wave}) scale({s.i % 3 === 0
          ? 0.81
          : 0.7})"
        >{#if s.i % 3 === 0}{@render chunk(
            s.i,
          )}{:else}{@render raisin()}{/if}</g
      ></g
    >
  {/each}
{/snippet}

{#snippet seasoned(salt: number, pepper: number)}
  {#if salt > 0}<g transform="translate(32 18.6) scale(.8)"
      >{@render crystals(salt, 149, 63, 91, 55, false, seasoning)}</g
    >{/if}
  {#if pepper > 0}{@render mill(pepper, 166, 60, 92, 56, seasoning)}{/if}
{/snippet}

{#snippet finished()}
  {@render riceLayer(1, 1, 1)}{@render onionLayer(
    1,
    1,
    0,
    0.48,
  )}{@render meatLayer(1, 1, 1, 0.48)}{@render surfaceGrains(
    1,
  )}{@render fruitLayer(1, 1)}
  {@render seasoned(1, 1)}
{/snippet}
