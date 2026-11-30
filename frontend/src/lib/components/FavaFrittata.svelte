<svelte:options namespace="svg" />

<script lang="ts">
  import FavaBeans from "./FavaBeans.svelte";
  import FavaPrep from "./FavaPrep.svelte";
  import {
    round,
    eggs,
    beans,
    bean,
    crumbs,
    crumb,
    greens,
  } from "./FavaFood.svelte";
  import { bowl, part, ease, mix } from "./ZucchiniKitchen.svelte";
  import { ring } from "./PotatoSaladFood.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { burner } from "./CarbonaraFood.svelte";
  import { oilBottle, steam } from "./ChickenCouscousTools.svelte";
  import { pistoOil } from "./PistoPan.svelte";
  import ChefKnife from "./ChefKnife.svelte";
  import KitchenOven from "./KitchenOven.svelte";
  import Skillet from "./Skillet.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const pour = $derived(part(p, 0.19, 0.77));
  const door = $derived(
    step === 13
      ? ease(p, 0.12, 0.27) - ease(p, 0.54, 0.67)
      : ease(p, 0.02, 0.15),
  );
  const retreat = $derived(
    step === 13 ? 1 - ease(p, 0, 0.24) : ease(p, 0.31, 0.52),
  );
  const inOven = $derived(
    step === 13 ? ease(p, 0.29, 0.51) : 1 - ease(p, 0.16, 0.34),
  );
  const pickup = $derived(step === 13 ? ease(p, 0.03, 0.2) : 1);
  const panX = $derived(
    step === 13 ? mix(mix(146, 85, pickup), 146, inOven) : mix(92, 146, inOven),
  );
  const panY = $derived(
    step === 13 ? mix(mix(120, 147, pickup), 95, inOven) : mix(136, 95, inOven),
  );
  const panScale = $derived(
    step === 13
      ? mix(mix(1, 0.75, pickup), 0.61, inOven)
      : mix(0.75, 0.61, inOven),
  );
  const brown = $derived(step === 13 ? ease(p, 0.66, 0.97) : 1);
  const first = $derived(step === 14 ? ease(p, 0.54, 0.64) : 0);
  const second = $derived(step === 14 ? ease(p, 0.67, 0.76) : 0);
  const move = $derived(step === 14 ? ease(p, 0.79, 0.96) : 0);
  const wedge = "M0 0 L135 -29 A145 70 0 0 1 39 61Z";
</script>

{#snippet foodPan(
  amount: number,
  toppings: number,
  set: number,
  browned: number,
)}
  <Skillet metalHandle />
  {#if step === 9 || step === 10}{@render pistoOil(
      step === 9 ? ease(p, 0.04, 0.48) : 1 - 0.7 * amount,
    )}{/if}
  <g transform="translate(146 120)"
    >{@render round(amount, toppings, set, browned)}</g
  >
{/snippet}

{#snippet sendingBowl(feta: boolean, t: number)}
  {@const leave = feta ? ease(t, 0.86, 1) : ease(t, 0.45, 0.6)}
  {@const tilt = feta ? ease(t, 0.35, 0.47) : ease(t, 0, 0.12)}
  {@const lip = feta ? 193 : 98}
  {@const y = feta ? 72 : 69}
  {#if leave < 1}
    <g
      transform="translate({lip + (feta ? 1 : -1) * 57 * leave} {y -
        54 * leave}) rotate({(feta ? -1 : 1) *
        30 *
        tilt}) scale(.42 .29) translate({feta ? 71 : -71} 0)"
      opacity={1 - leave}
    >
      {@render bowl()}
      {#each feta ? crumbs : beans as s (s)}
        {@const at = feta ? 0.46 + s.i * 0.018 : 0.04 + s.i * 0.022}
        {@const slide = ease(t, at - 0.075, at)}
        {#if t < at}
          <g
            transform="translate({mix(s.x * 0.61, feta ? -71 : 71, slide)} {mix(
              s.y * 0.49,
              -2,
              slide,
            )}) rotate({s.a}) scale(1.42 1.8)"
          >
            {#if feta}{@render crumb(s.i)}{:else}{@render bean()}{/if}
          </g>
        {/if}
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet bakedPan()}
  <g
    transform="translate({panX} {panY}) scale({panScale}) translate(-146 -120)"
  >
    <Skillet metalHandle />
    <g
      transform="translate(146 120)"
      clip-path={second >= 1 ? `url(#${id}-remainder)` : undefined}
    >
      {@render round(1, 1, mix(0.32, 1, brown), brown)}
      {#if first > 0}<path
          d="M0 0 L{78 * first} {-17 * first}"
          fill="none"
          stroke="#976b3d"
          stroke-width="2"
        />{/if}
      {#if second > 0}<path
          d="M0 0 L{17 * second} {27 * second}"
          fill="none"
          stroke="#976b3d"
          stroke-width="2"
        />{/if}
    </g>
    {#if step === 14 && p > 0.11 && p < 0.48}
      {@const grip = ease(p, 0.11, 0.17) - ease(p, 0.38, 0.48)}
      <g
        transform="translate({281 + 20 * (1 - grip)} {91 -
          22 * (1 - grip)}) rotate(-28)"
        opacity={grip}
      >
        <path
          d="M-21 -10 l32 -1 5 18 -9 3 -27 -3Z"
          fill="#d5b79e"
          stroke="#856e60"
        />
        <path
          d="M-16 -9 l4 15 m3 -16 3 16 M7 -8 l4 13"
          fill="none"
          stroke="#ab7465"
          stroke-width="2.3"
        />
      </g>
    {/if}
    {#if step === 14 && p > 0.48 && p < 0.8}
      {@const cut = p < 0.66 ? first : second}
      {@const down =
        p < 0.66
          ? ease(p, 0.49, 0.54) - ease(p, 0.64, 0.66)
          : ease(p, 0.65, 0.67) - ease(p, 0.76, 0.8)}
      <ChefKnife
        transform="translate({146 + cut * (p < 0.66 ? 78 : 17)} {120 +
          cut * (p < 0.66 ? -17 : 27) -
          34 * (1 - down)}) rotate({p < 0.66
          ? -13
          : 50}) scale(.76) translate(48 22)"
      />
    {/if}
  </g>
{/snippet}

<g
  stroke="#42382e"
  stroke-width="2"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step <= 3}
    <FavaBeans {step} progress={p} />
  {:else if step <= 7}
    <FavaPrep {step} progress={p} />
  {:else if step === 8}
    <KitchenOven heat={ease(p, 0.13, 0.86)} setting="180°C" />
  {:else if step <= 12}
    {@render burner(146, 169, step === 9 ? ease(p, 0.05, 0.6) * 0.8 : 0.8)}
    {@render foodPan(
      step === 9 ? 0 : step === 10 ? pour : 1,
      step <= 10 ? 0 : step === 11 ? p : 1,
      step === 12 ? 0.32 * ease(p, 0.04, 0.96) : 0,
      0,
    )}
    {#if step === 9}
      {@render oilBottle(part(p, 0, 0.64) * 0.305)}
      {#if p > 0.58}<g opacity={ease(p, 0.58, 0.85) * 0.6}
          >{@render steam(141, 109, p)}</g
        >{/if}
    {:else if step === 10}
      {@const leave = ease(p, 0.78, 0.97)}
      {@const tilt = ease(p, 0.04, 0.26) - ease(p, 0.8, 0.98)}
      {#if leave < 1}
        <g
          transform="translate({110 - 100 * leave} {66 -
            21 * leave}) rotate({tilt * 36}) scale(.68 .45) translate(-71 0)"
        >
          {@render bowl()}
          {#if pour < 1}
            <g transform="translate({44 * pour} -1) scale(.68 .5)"
              >{@render eggs(1 - pour, 0, 0)}</g
            >
            {#each greens as s (s)}
              {#if s.i / greens.length >= pour}<g
                  transform="translate({mix(s.x * 0.62, 65, pour)} {s.y *
                    0.36 *
                    (1 - pour)}) rotate({s.a}) scale(.7)">{@render ring(s.i)}</g
                >{/if}
            {/each}
          {/if}
        </g>
      {/if}
      {@const stream = ease(p, 0.15, 0.23) - ease(p, 0.72, 0.81)}
      {#if stream > 0}<path
          d="M110 66 Q126 72 146 117"
          fill="none"
          stroke="#e9b848"
          stroke-width={5.5 * stream}
        />{/if}
    {:else if step === 11}
      {@render sendingBowl(false, p)}{@render sendingBowl(true, p)}
    {:else}
      <g opacity={0.45 + 0.4 * p}>{@render steam(142, 94, p)}</g>
    {/if}
  {:else}
    <defs>
      <clipPath id="{id}-remainder"
        ><path
          d={"M-98 -36 H98 V36 H-98Z " + wedge}
          clip-rule="evenodd"
        /></clipPath
      >
      <clipPath id="{id}-slice"><path d={wedge} /></clipPath>
    </defs>
    <g transform="translate({(step === 13 ? 342 : 348) * retreat} 0)">
      <KitchenOven heat={1} {door} setting="180°C" timing="15 min">
        {#if inOven >= 1}{@render bakedPan()}{/if}
      </KitchenOven>
    </g>
    {#if step === 13 && p < 0.3}
      <g transform="translate({-236 * ease(p, 0.09, 0.3)} 0)"
        >{@render burner(146, 169, 0.8 * (1 - ease(p, 0.02, 0.17)))}</g
      >
    {/if}
    {#if step === 14 && p > 0.24}
      {@const show = ease(p, 0.24, 0.49)}
      <g transform="translate({230 + 150 * (1 - show)} 141) scale(.82)">
        {@render plate()}
        {#each [0, 1, 2] as i (i)}
          <g
            transform="translate({35 + i * 6} {-8 + i * 4}) rotate({i * 28 -
              31})"
          >
            <path
              d="M-8 9 q-10 -2 -6 -8 q-7 -4 -2 -9 q4 -4 7 -1 q2 -8 8 -6 q6 1 5 7 q7 -4 9 2 q3 8 -9 12 l-11 5Z"
              fill={i % 2 ? "#91b763" : "#a9c77a"}
              stroke="#668653"
              stroke-width="1.3"
            />
            <path
              d="M-7 9 L6 -9 M-1 0 l-7 -3 m10 -1 6 -1"
              fill="none"
              stroke="#d0de9f"
              stroke-width="1.2"
            />
          </g>
        {/each}
      </g>
    {/if}
    {#if inOven < 1}{@render bakedPan()}{/if}
    {#if second >= 1}
      {@const x = mix(panX, 200, move)}
      {@const y = mix(panY, 134, move) - 29 * Math.sin(Math.PI * move)}
      <g transform="translate({x} {y}) scale(.75)">
        {#if move > 0 && move < 1}
          <path
            d="M9 10 l45 -12 12 4 22 -21 7 4 -25 28 -39 7Z"
            fill="#a8b8b8"
            stroke="#5d6e74"
          />
        {/if}
        <g clip-path="url(#{id}-slice)">{@render round(1, 1, 1, 1)}</g>
        <path
          d="M77 -16 L0 0 L17 27 l1 4 L-1 4 L-1 0Z"
          fill="#e5b763"
          stroke="#a77b46"
          stroke-width="1.3"
        />
      </g>
    {/if}
  {/if}
</g>
