<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from "./SoupVessel.svelte";
  import KitchenLadle from "./KitchenLadle.svelte";
  import PaellaCatch from "./PaellaCatch.svelte";
  import { burner, ripples, stream } from "./CarbonaraFood.svelte";
  import { part, ease, mix, sieve } from "./ZucchiniKitchen.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { whole } from "./RatatouilleFood.svelte";
  import { pourWater } from "./MejadraKitchen.svelte";
  import { steam } from "./ChickenCouscousTools.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const solids = [
    [-23, 0, 1.26],
    [19, -3, 0.96],
    [-4, -3, 0.75],
    [16, 5, 0.8],
    [-40, 3, 0.78],
    [34, 2, 0.61],
    [-4, 7, 0.64],
    [5, -6, 0.62],
    [-11, 3, 0.6],
    [23, 1, 0.48],
    [-32, -5, 0.48],
    [4, 2, 0.5],
  ];
</script>

{#snippet solid(i: number)}
  {#if i === 0}<PaellaCatch kind="crab" />
  {:else if i === 1 || i === 2}<PaellaCatch kind="head" />
  {:else if i <= 5}
    <path
      d="M-13 3 Q-9 -10 1 -15 L13 3 Q3 11 -13 3Z"
      fill="#e9deb1"
      stroke="#9c8c68"
    />
    <path
      d="M-7 4 Q-4 -5 1 -10 Q6 -2 8 4 M-2 5 Q0 0 2 -4"
      fill="none"
      stroke="#baac80"
      stroke-width="1.3"
    />
  {:else if i === 6}<path
      d="M-18 7 Q-11 -7 18 -10 Q15 2 -18 7Z"
      fill="#89945a"
      stroke="#687149"
    /><path d="M-16 7L13 -6" stroke="#c5bf79" />
  {:else}<g transform="scale(.61)">{@render whole("garlic")}</g>{/if}
{/snippet}
{#snippet liquid(
  x: number,
  y: number,
  scale: number,
  level: number,
  color: string,
)}
  {#if level > 0}<g transform="translate({x} {y}) scale({scale})"
      ><ellipse
        cy={5 * (1 - level)}
        rx={54 + 6 * level}
        ry={9 + 6 * level}
        fill={color}
        fill-opacity={Math.min(1, level * 3)}
        stroke="#a28561"
        stroke-width="1.4"
      /></g
    >{/if}
{/snippet}
{#snippet pot(
  x: number,
  y: number,
  scale: number,
  level: number,
  color: string,
)}
  <g transform="translate({x} {y}) scale({scale}) translate(-160 -112)"
    ><SoupVessel fill="#837367" /></g
  >
  {@render liquid(x, y, scale, level, color)}
{/snippet}
{#snippet volume(x: number, y: number, value: string)}
  <g transform="translate({x} {y})"
    ><rect
      x="-20"
      y="-11"
      width="40"
      height="20"
      rx="5"
      fill="#efe7cb"
      stroke="#9d7860"
    /><text
      y="3.5"
      fill="#5d4d40"
      stroke="none"
      text-anchor="middle"
      font-size="12"
      font-weight="bold">{value}</text
    ></g
  >
{/snippet}

{#if step === 2 || step === 3}
  {@const prep = step === 2}
  {@const reduction = prep ? 0 : ease(p, 0.08, 0.92)}
  {@const water = prep ? ease(p, 0.57, 0.88) : 1}
  {@const sunken = prep ? 0 : 4 * reduction}
  {@const press = prep
    ? 0
    : Math.pow(Math.sin(Math.PI * 3 * part(p, 0.12, 0.87)), 2)}
  {@render burner(189, 177, prep ? 0 : 0.83)}
  {@render pot(
    189,
    111,
    1.13,
    water * (1 - reduction * 0.52),
    prep ? "#c5d5c6" : `color-mix(in srgb,#c5d5c6,#b7884d ${100 * reduction}%)`,
  )}
  {#if prep && p < 0.65}<g
      transform="translate({65 - 80 * ease(p, 0.43, 0.65)} 91) scale(.57 .63)"
      >{@render plate()}</g
    >{/if}
  {#each solids as s, i (s)}
    {@const t = prep ? ease(p, 0.04 + i * 0.019, 0.24 + i * 0.019) : 1}
    <g
      transform="translate({mix(66 + s[0] * 0.78, 189 + s[0] * 1.09, t)} {mix(
        88 + s[1],
        110 + s[1] + sunken,
        t,
      ) -
        30 * Math.sin(Math.PI * t) +
        press * (i < 3 ? 2.4 : 0)}) rotate({s[0] * 0.62}) scale({s[2] * 0.49})"
    >
      {@render solid(i)}
    </g>
  {/each}
  {#if prep}
    {#if p >= 0.47}{@render pourWater(part(p, 0.47, 1), 214, 115)}{/if}
    {#if water > 0.93}{@render volume(190, 148, "4 L")}{/if}
  {:else}
    <g transform="translate(189 {112 + sunken}) scale(1.0 .75)"
      >{@render ripples(p, 0.88)}</g
    >
    <g opacity={Math.min(1, p * 8 + 0.4)}>{@render steam(200, 88, p)}</g>
    {@render volume(189, 148, p < 0.32 ? "4 L" : p < 0.69 ? "3 L" : "2 L")}
    {#if p < 0.95}<g
        transform="translate({179 +
          Math.sin(p * 8) * 11 +
          30 * ease(p, 0.84, 0.97)} {91 +
          press * 20 -
          36 * ease(p, 0.84, 0.97)}) rotate({-14 + press * 10})"
        ><KitchenLadle full={0.25} /></g
      >{/if}
  {/if}
{:else}
  {@const tilt = ease(p, 0.04, 0.22) - ease(p, 0.64, 0.79)}
  {@const poured = ease(p, 0.19, 0.64)}
  {@const clear = ease(p, 0.68, 0.94)}
  {@const sx = 181 + clear * 68}
  {@const sy = 99 + clear * 35 - 16 * Math.sin(Math.PI * clear)}
  <!-- The amber stream enters the top of the basket. Only liquid emerges from the mesh. -->
  {@render pot(181, 150, 0.84, poured, "#d7ad6e")}
  {#if poured > 0.02}<g opacity={poured}>{@render steam(181, 136, p)}</g>{/if}
  {@render stream("M181 118 Q183 128 181 149", 0.23, 0.66, p, "#e3be80", 4.4)}
  <g transform="translate({sx} {sy}) scale(.62)">{@render sieve()}</g>
  <g
    transform="translate({113 - 53 * clear} {59 +
      6 * tilt -
      28 * clear}) rotate({tilt * 48}) scale(.66) translate(-225 -112)"
    ><SoupVessel fill={poured < 0.91 ? "#bd985d" : "#827068"} /></g
  >
  {@render stream("M113 65 Q137 70 165 99", 0.18, 0.61, p, "#d5a35b", 6.6)}
  {#each solids as s, i (s)}
    {@const t = ease(p, 0.15 + i * 0.023, 0.32 + i * 0.023)}
    <g
      transform="translate({mix(75 + s[0] * 0.49, sx + s[0] * 0.62, t) -
        53 * clear * (1 - t)} {mix(56 + s[1] * 0.45, sy + s[1] * 0.47, t) -
        11 * Math.sin(Math.PI * t)}) rotate({s[0] * 0.64 +
        t * 26}) scale({s[2] * 0.34})">{@render solid(i)}</g
    >
  {/each}
  {#if clear > 0.5}{@render volume(181, 176, "2 L")}{/if}
{/if}
