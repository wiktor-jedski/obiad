<svelte:options namespace="svg" />

<script lang="ts">
  import PancakeBatter, { batterBowl, cupPour } from "./PancakeBatter.svelte";
  import ThinPancake from "./ThinPancake.svelte";
  import Skillet from "./Skillet.svelte";
  import { burner } from "./CarbonaraFood.svelte";
  import { fridge } from "./BreadOmeletteLeftovers.svelte";
  import { timer } from "./PadThai.svelte";
  import { brushHead } from "./StuffedPeppers.svelte";
  import { spatula } from "./ZucchiniFrying.svelte";
  import { plate } from "./PierogiFood.svelte";
  import { ease, part, mix } from "./ZucchiniKitchen.svelte";
  let { step, progress: t }: { step: number; progress: number } = $props();
  const rows = [-13, 0, 13];
  const brushTime = $derived(part(t, 0.15, 0.86) * 3);
  const row = $derived(Math.min(2, Math.floor(brushTime)));
  const pour = $derived(step === 6 ? part(t, 0, 0.6) : 1);
  const swirl = $derived(step === 6 ? part(t, 0.28, 0.84) : 0);
  const reframe = $derived(step === 8 ? ease(t, 0, 0.3) : 0);
  const px = $derived(mix(146, 78, reframe));
  const py = $derived(mix(120, 119, reframe));
  const scale = $derived(mix(1, 0.7, reframe));
  function brushX(i: number, u: number) {
    const width = i === 1 ? 76 : 62;
    return 146 + width * (i % 2 === 0 ? -1 : 1) * (1 - 2 * ease(u, 0, 0.84));
  }
</script>

{#snippet oilCoat()}
  {#each rows as dy, i (dy)}
    {@const u = step === 5 ? part(brushTime - i) : 1}
    {#if u > 0}<path
        d="M{brushX(i, 0)} {120 + dy} Q{(brushX(i, 0) + brushX(i, u)) /
          2} {123 + dy} {brushX(i, u)} {120 + dy}"
        fill="none"
        stroke="#c6b174"
        stroke-opacity=".66"
        stroke-width="10"
      />{/if}
  {/each}
{/snippet}

<g
  stroke="#41382d"
  stroke-width="2"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step <= 3}
    <PancakeBatter
      mode={step === 1 ? "dry" : step === 2 ? "water" : "oil"}
      progress={t}
    />
  {:else if step === 4}
    {@const slide = ease(t, 0.06, 0.57)}
    {@render fridge()}
    <g
      transform="translate({mix(86, 219, slide)} {mix(131, 111, slide) -
        15 * Math.sin(Math.PI * slide)}) scale({mix(1, 0.52, slide)})"
      >{@render batterBowl("#e8ca85")}</g
    >
    {@render timer("≥ 1 h", part(t, 0.54, 1))}
  {:else}
    {@const tilt =
      5.5 * Math.sin(2 * Math.PI * swirl) * Math.sin(Math.PI * swirl)}
    {@const pan = `translate(${px} ${py}) scale(${scale}) rotate(${tilt}) translate(-146 -120)`}
    <g transform="translate({px} {py}) scale({scale}) translate(-146 -120)"
      >{@render burner(
        146,
        177,
        step === 5 ? 0.82 * ease(t, 0.01, 0.14) : 0.82,
      )}</g
    >
    <g transform={pan}>
      <Skillet />{@render oilCoat()}
      {#if step === 5}
        {@const local = brushTime - row}
        {@const leave = ease(t, 0.86, 1)}
        {@const down = ease(t, 0.01, 0.15) - leave}
        {@const x = mix(
          brushX(row, local),
          row < 2 ? brushX(row + 1, 0) : brushX(row, 1),
          ease(local, 0.84, 1),
        )}
        <g
          transform="translate({x + 32 * leave} {120 +
            rows[row] +
            (row < 2 ? 13 * ease(local, 0.84, 1) : 0) -
            35 * (1 - down)}) rotate({row % 2 ? -12 : 12}) scale(.89)"
          opacity={1 - leave}>{@render brushHead()}</g
        >
      {:else if step === 6}
        {@const poured = ease(pour, 0.19, 0.68)}
        {@const spread = poured * (0.43 + 0.57 * ease(swirl))}
        {#if spread > 0}<g
            transform="translate({146 +
              14 * (1 - ease(swirl))} 120) scale({spread} {poured *
              (0.53 + 0.47 * ease(swirl))})"
            ><ThinPancake brown={0.06 + 0.16 * ease(t, 0.77, 0.99)} /></g
          >{/if}
      {:else if step === 7}
        {@const under = ease(t, 0.03, 0.35) - ease(t, 0.74, 0.96)}
        {@const lift = ease(t, 0.31, 0.52) - ease(t, 0.63, 0.77)}
        {@const rot = ease(t, 0.43, 0.69)}
        {@const skim = Math.sin(Math.PI * part(t, 0.03, 0.34))}
        <g
          transform="translate({240 - 51 * under} {121 -
            42 * lift -
            22 * (1 - under) -
            11 * skim}) rotate({-14 * skim + 8 * lift})"
          opacity={1 - ease(t, 0.84, 0.99)}>{@render spatula()}</g
        >
        <g
          transform="translate(146 {120 - 42 * lift}) rotate({4 *
            lift}) scale(1 {Math.cos(Math.PI * rot)})"
          ><ThinPancake brown={rot < 0.5 ? 0.22 : 0.84} /></g
        >
      {/if}
    </g>
    {#if step === 6}{@render cupPour(pour, 165, 120, "#e8ca85", 0.64)}{/if}
    {#if step === 8}
      {@const plateX = mix(407, 231, reframe)}
      {@const travel = ease(t, 0.31, 0.62)}
      {@const cover = ease(t, 0.67, 0.95)}
      {@const cx = mix(px, plateX, travel)}
      {@const cy = mix(py, 128, travel) - 34 * Math.sin(Math.PI * travel)}
      <g transform="translate({plateX} 141) scale(1.17)">{@render plate()}</g>
      {#each [0, 1, 2] as layer (layer)}<g
          transform="translate({plateX + (layer % 2 ? 1 : -1)} {137 -
            layer * 3}) scale(.73)"
          ><ThinPancake brown={0.78 - 0.05 * layer} /></g
        >{/each}
      {#if t < 0.69}<g
          transform="translate({cx +
            50 * scale +
            22 * ease(t, 0.61, 0.69)} {cy -
            1 -
            12 * ease(t, 0.61, 0.69)}) scale(.75)"
          opacity={1 - ease(t, 0.61, 0.69)}>{@render spatula()}</g
        >{/if}
      <g transform="translate({cx} {cy}) scale({mix(scale, 0.73, travel)})"
        ><ThinPancake brown={0.84} /></g
      >
      {#if t > 0.62}<g
          transform="translate({plateX + 40 * (1 - cover)} {mix(
            36,
            126,
            cover,
          )}) rotate({-18 * (1 - cover)}) scale(1.17 -.97)"
          opacity={ease(t, 0.62, 0.7)}
        >
          {@render plate()}<ellipse
            rx="28"
            ry="6.4"
            fill="#d3dfd8"
            stroke="#97ada7"
            stroke-width="1.3"
          />
        </g>{/if}
    {/if}
  {/if}
</g>
