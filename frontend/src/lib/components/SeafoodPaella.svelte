<svelte:options namespace="svg" />

<script lang="ts">
  import PaellaPrep from "./PaellaPrep.svelte";
  import PaellaStock from "./PaellaStock.svelte";
  import PaellaCatch from "./PaellaCatch.svelte";
  import PaellaShellfish from "./PaellaShellfish.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import {
    burner,
    counterBase,
    panToCounter,
    ripples,
    fat,
  } from "./CarbonaraFood.svelte";
  import { oilBottle, stockpot, steam } from "./ChickenCouscousTools.svelte";
  import { ease, mix, part, bowl, spoon } from "./ZucchiniKitchen.svelte";
  import { rice, sites, minutes } from "./MejadraKitchen.svelte";
  import { grain } from "./RisottoPot.svelte";
  import { salt, towel } from "./RatatouilleFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const squid = sites(15),
    shrimp = sites(9),
    garlic = sites(23),
    tomato = sites(28),
    dust = sites(22),
    threads = sites(9);
  const move = $derived(step === 22 ? ease(p, 0.02, 0.28) : 0);
  const dry = $derived(step > 21 ? 1 : step === 21 ? ease(p, 0.03, 0.92) : 0);
  const broth = $derived(step === 18 ? ease(p, 0.13, 0.45) : Number(step > 18));
  const saffron = $derived(
    step === 18 ? ease(p, 0.54, 0.88) : Number(step > 18),
  );
  const pulse = $derived(
    step >= 12 && step <= 17
      ? part(p, 0.4, 0.96)
      : step === 18
        ? part(p, 0.65, 0.9)
        : 0,
  );
  const turn = $derived(2 * Math.PI * ease(pulse));
  const cos = $derived(Math.cos(turn)),
    sin = $derived(Math.sin(turn));
  const heat = $derived(
    step === 9
      ? ease(p, 0.08, 0.42) * 0.8
      : step === 21
        ? 0.74 - 0.42 * dry
        : step === 22
          ? 0
          : 0.8,
  );
  function drop(which: number, i = 0, n = 1) {
    return step > which
      ? 1
      : step < which
        ? 0
        : ease(p, 0.08 + (0.14 * i) / n, 0.25 + (0.14 * i) / n);
  }
  function position(
    s: { x: number; y: number },
    t: number,
    rx: number,
    ry: number,
  ) {
    const x = (s.x * cos - s.y * sin) * rx,
      y = (s.x * sin + s.y * cos) * ry;
    return `translate(${mix(146 + s.x * 22, 146 + x, t)} ${mix(54 + s.y * 4, 120 + y, t) - 8 * Math.sin(Math.PI * t)})`;
  }
</script>

{#snippet paellera()}
  <!-- Wide, shallow steel paellera with two riveted loop handles, not a long-handled skillet. -->
  <g stroke="#344043" stroke-width="2.3">
    {#each [-1, 1] as side (side)}<g
        transform="translate(146 120) scale({side} 1)"
      >
        <path
          d="M104 -10 Q106 -22 119 -23 l12 4 q7 5 5 12 l-20 8 -5 -5 16 -9 -7 -4 q-8 -2 -12 9Z"
          fill="#b4644d"
        />
        <path d="M113 -18 q8 -5 16 1" fill="none" stroke="#d99878" />
      </g>{/each}
    <path
      d="M29 119 Q31 143 60 153 Q145 185 231 153 Q260 141 263 119Z"
      fill="#647477"
    />
    <path
      d="M45 140 Q74 159 120 161 M189 160 Q216 157 235 146"
      stroke="#9fadb0"
      fill="none"
      stroke-width="2.8"
    />
    <ellipse cx="146" cy="120" rx="117" ry="37" fill="#bac6c2" /><ellipse
      cx="146"
      cy="120"
      rx="111"
      ry="32.6"
      fill="#536166"
      stroke-width="1.5"
    />
    {#each [45, 247] as x (x)}<circle
        cx={x}
        cy="115"
        r="2.1"
        fill="#c3cfca"
        stroke="#728285"
      /><circle
        cx={x + 2}
        cy="122"
        r="1.8"
        fill="#bac4bf"
        stroke="#798783"
      />{/each}
  </g>
{/snippet}
{#snippet ingredientDish()}
  {@const tip = ease(p, 0.025, 0.13)}{@const leave = ease(p, 0.36, 0.48)}
  {#if leave < 1}<g
      transform="translate({145 - 36 * leave} {57 - 72 * leave}) rotate({-24 *
        tip}) scale(.54 .49)">{@render bowl()}</g
    >{/if}
{/snippet}
{#snippet mixingSpoon()}
  {@const inPan = ease(p, 0.36, 0.49) - ease(p, 0.88, 1)}
  {#if inPan > 0}<g opacity={Math.min(1, inPan * 2)}
      ><WoodenSpoon
        x={146 + 56 * cos}
        y={114 + 12 * sin - 46 * (1 - inPan)}
        angle={36 - 18 * sin}
      /></g
    >{/if}
{/snippet}
{#snippet tomatoPulp()}
  {@const reduced = step === 15 ? ease(p, 0.4, 0.96) : 1}
  {#if step >= 15}
    {@const pool = drop(15)}
    {#if pool > 0}<ellipse
        cx="146"
        cy="120"
        rx={102 * pool}
        ry={28 * pool}
        fill={reduced > 0.7 ? "#b75837" : "#ce7652"}
        stroke="#9d543f"
        stroke-width="1.2"
      />{/if}
    {#each tomato as s (s.i)}
      {@const t = drop(15, s.i, 28)}
      <g transform={position(s, t, 94, 23)}
        ><path
          d="M-6 0 Q-3 -3 1 -2 l5 1 -1 3 -8 0Z"
          transform="rotate({s.angle})"
          fill={s.i % 3 ? "#d5774b" : "#e39a61"}
          stroke="#b96240"
          stroke-width=".7"
        /></g
      >
    {/each}
  {/if}
{/snippet}
{#snippet riceLayer()}
  {#if step >= 16}
    {@const coated = step === 16 ? ease(p, 0.43, 0.95) : 1}
    {@const spread = drop(16, 35, 72)}
    {#if spread > 0}<ellipse
        cx="146"
        cy="120"
        rx={101 * spread}
        ry={28.4 * spread}
        fill={`color-mix(in srgb,#e8c898,#cb8c49 ${coated * 100}%)`}
        fill-opacity={coated * 0.77}
        stroke="none"
      />{/if}
    {#each rice as r (r.i)}
      {@const t = drop(16, r.i, 72)}
      <g transform={position(r, t, 104, 27.5)}
        ><g transform="rotate({r.angle}) scale(.88)">
          {@render grain(coated, 0.62 * dry)}
          {#if coated > 0}<ellipse
              rx={3.5 + dry * 0.7}
              ry={1.6 + dry * 0.3}
              fill={saffron > 0 ? "#df9f3c" : "#d99a64"}
              fill-opacity={0.69 * coated}
              stroke="none"
            />{/if}
        </g></g
      >
    {/each}
  {/if}
{/snippet}
{#snippet seafoodPieces()}
  {#if step >= 12}{#each squid as s (s.i)}
      <g transform={position(s, drop(12, s.i, 15), 92, 22)}
        ><g transform="rotate({s.angle}) scale(.80)"
          ><PaellaCatch kind="squid" /></g
        ></g
      >
    {/each}{/if}
  {#if step >= 13}{#each shrimp as s (s.i)}
      <g transform={position(s, drop(13, s.i, 9), 91, 22)}
        ><g transform="rotate({s.angle + 90}) scale(.59)"
          ><PaellaCatch
            kind="shrimp"
            cooked={step === 13
              ? ease(p, 0.32 + s.i * 0.018, 0.78 + s.i * 0.018)
              : 1}
          /></g
        ></g
      >
    {/each}{/if}
  {#if step >= 14}{#each garlic as s (s.i)}
      <g transform={position(s, drop(14, s.i, 23), 94, 23)}
        ><path
          d="M-2.4 -1 l1.6 -1.5 2.8 .7 .8 2.4 -4 .6Z"
          fill={step === 14 && p < 0.65 ? "#f4e3b1" : "#debb73"}
          stroke="#b9905a"
          stroke-width=".7"
        /></g
      >
    {/each}{/if}
{/snippet}
{#snippet paprika()}
  {#if step === 17}
    {@const leave = ease(p, 0.29, 0.45)}
    {#if leave < 1}<g
        transform="translate({147 + 74 * leave} {54 - 40 * leave}) rotate({22 *
          ease(p, 0.02, 0.14)}) scale(.83)"
        >{@render spoon()}
        {#if p < 0.27}<path
            d="M-12 -1 Q-8 -10 1 -8 Q8 -8 12 -5 Q6 2 -8 3Z"
            fill="#b95a39"
            stroke="#96412c"
            opacity={1 - ease(p, 0.06, 0.27)}
          />{/if}
      </g>{/if}
  {/if}
  {#if step >= 17}
    {#each dust as s (s.i)}
      {@const t = drop(17, s.i, 22)}
      <g transform={position(s, t, 92, 24)}
        ><circle
          r={step === 17 && p < 0.43 ? 2.5 : 1.55}
          fill="#b55e35"
          stroke="none"
        /></g
      >
    {/each}
  {/if}
{/snippet}
{#snippet liquidSurface()}
  {#if broth > 0}
    {@const deep = broth * (1 - dry)}
    <ellipse
      cx="146"
      cy="120"
      rx={108 * Math.sqrt(broth) * (1 - 0.11 * dry)}
      ry={31 * Math.sqrt(broth) * (1 - 0.13 * dry)}
      fill={`color-mix(in srgb,#bf935e,#d5a248 ${saffron * 100}%)`}
      opacity={deep * 0.86}
      stroke="#f3bb6c"
      stroke-opacity={deep * 0.9}
    />
    <g transform="translate(146 121) scale(1.42 1.25)"
      >{@render ripples(p, (0.2 + 0.65 * (1 - dry)) * broth)}</g
    >
  {/if}
  {#if step >= 18}
    {#each threads as s (s.i)}
      {@const t =
        step > 18 ? 1 : ease(p, 0.44 + s.i * 0.008, 0.56 + s.i * 0.008)}
      {#if step > 18 || p > 0.4}<path
          d="M-4 0 q3 -3 5 -1 l2 -2"
          transform="translate({mix(
            149 + s.x * 9,
            146 + (s.x * cos - s.y * sin) * 71,
            t,
          )} {mix(
            62 + s.y * 3,
            120 + (s.x * sin + s.y * cos) * 18,
            t,
          )}) rotate({s.angle})"
          stroke="#a95330"
          opacity={1 - 0.58 * saffron}
          fill="none"
          stroke-width="1.5"
        />{/if}
    {/each}
  {/if}
{/snippet}
{#snippet taste(t: number, isRice: boolean)}
  {@const dip = ease(t, 0.05, 0.38)}{@const lift = ease(t, 0.41, 0.83)}
  <g
    transform="translate({198 - 26 * dip + 34 * lift} {80 +
      39 * dip -
      48 * lift}) rotate({10 - 14 * lift}) scale(.81)"
  >
    {@render spoon()}
    {#if t > 0.36}
      {#if isRice}
        {#if dry > 0.8}<path
            d="M-9 0 q3 -4 7 -3 q4 -4 10 -2 l-2 4 q-4 3 -13 3Z"
            fill="#b87835"
            stroke="#92582c"
          />{/if}
        <g transform="rotate(-20)">{@render grain(0.7, 0.75)}</g><g
          transform="translate(5 -4)">{@render grain(0.8, 0.65)}</g
        >
      {:else}<ellipse
          cy="-1.6"
          rx="11.5"
          ry="4.7"
          transform="rotate(-21)"
          fill="#d5a256"
          stroke="none"
        />{/if}
    {/if}
  </g>
{/snippet}

<g
  stroke="#473e35"
  stroke-width="1.75"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step === 1 || (step >= 5 && step <= 8)}<PaellaPrep {step} progress={p} />
  {:else if step >= 2 && step <= 4}<PaellaStock {step} progress={p} />
  {:else}
    {#if step === 22}{@render counterBase(move, 0)}{:else}{@render burner(
        146,
        175,
        heat,
      )}{/if}
    <g
      transform={step === 22
        ? `${panToCounter(move)} translate(${146 * move} ${-7 * Math.sin(Math.PI * move)})`
        : undefined}
    >
      {@render paellera()}
      <g transform="translate(146 120) scale(1.40 1.65) translate(-146 -120)"
        >{@render fat(step === 9 ? ease(p, 0.18, 0.66) : 1)}</g
      >
      {#if step >= 12 && step <= 16}{@render ingredientDish()}{/if}
      {@render tomatoPulp()}
      {@render riceLayer()}
      {@render seafoodPieces()}
      {@render paprika()}
      {@render liquidSurface()}
      <PaellaShellfish {step} progress={p} />
      {#if step === 9}{@render oilBottle(0.31 * p)}
      {:else if step >= 12 && step <= 17}
        {@render mixingSpoon()}
        {#if p > 0.77 && step !== 16}{@render minutes(
            step === 14 ? 1 : step === 15 ? 4 : 2,
            151,
            43,
          )}{/if}
      {:else if step === 18}
        {@render stockpot(p)}
        {#if p > 0.88}{@render minutes(3, 146, 55)}{/if}
      {:else if step === 19}
        {#if p < 0.64}<g opacity={1 - ease(p, 0.51, 0.64)}
            >{@render taste(part(p, 0, 0.53), false)}</g
          >{/if}
        {@const season = part(p, 0.55, 0.92)}
        {@render salt(172, 68, season)}
        {#each threads as s (s.i)}
          {@const f = part(season, 0.1 + s.i * 0.04, 0.57 + s.i * 0.04)}
          {#if f > 0 && f < 1}<circle
              cx={172 + s.x * mix(7, 26, f)}
              cy={mix(69, 118 + s.y * 9, f * f)}
              r="1.5"
              fill="#fff7de"
              stroke="none"
            />{/if}
        {/each}
        {#if p > 0.6}<g opacity={ease(p, 0.66, 1)}>{@render taste(1, false)}</g
          >{/if}
      {:else if step === 21}
        {#if p > 0.02}<g opacity={0.75}>{@render steam(141, 88, p)}</g>{/if}
        {#if p > 0.24}
          {@const second = p > 0.57}
          {@render taste(
            second ? part(p, 0.57, 0.95) : part(p, 0.24, 0.57),
            true,
          )}
          {@render minutes(second ? 30 : 20, 59, 61)}
        {/if}
      {:else if step === 22}
        {@const covered = ease(p, 0.24, 0.41) - ease(p, 0.79, 0.97)}
        {#if covered > 0}<g
            transform="translate(146 {117 -
              86 * (1 - covered)}) scale(2.22 2.02)"
            opacity={Math.min(1, covered * 4)}>{@render towel(0)}</g
          >{/if}
        {#if p > 0.45}{@render minutes(5, 146, 56)}{/if}
      {/if}
    </g>
  {/if}
</g>
