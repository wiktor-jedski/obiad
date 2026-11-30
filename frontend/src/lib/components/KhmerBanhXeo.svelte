<svelte:options namespace="svg" />

<script lang="ts">
  import PancakeBatter, {
    batterBowl,
    cupPour,
    beat,
  } from "./PancakeBatter.svelte";
  import KhmerBanhXeoCuts, { porkBelly } from "./KhmerBanhXeoCuts.svelte";
  import ThinPancake from "./ThinPancake.svelte";
  import PadThaiBite from "./PadThaiBite.svelte";
  import Skillet from "./Skillet.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import { burner, fat } from "./CarbonaraFood.svelte";
  import { timer } from "./PadThai.svelte";
  import { cover, oilBottle, steam } from "./ChickenCouscousTools.svelte";
  import { spatula } from "./ZucchiniFrying.svelte";
  import { plate } from "./PierogiFood.svelte";
  import { strip } from "./MejadraKitchen.svelte";
  import { part, ease, mix, bowl, spoon } from "./ZucchiniKitchen.svelte";
  let { step, progress: t }: { step: number; progress: number } = $props();
  const meatSites = [
    [-49, -5],
    [-13, 3],
    [21, -8],
    [43, 7],
  ];
  const onionSites = [
    [-28, 2],
    [5, -14],
    [17, -4],
    [42, -6],
    [49, 2],
    [28, 4],
    [12, -9],
  ];
  const sproutSites = [
    [-53, -7],
    [-34, -16],
    [-13, -11],
    [13, -16],
    [40, -8],
    [57, -4],
    [-31, -2],
    [-8, -5],
    [21, -2],
    [40, -14],
    [-7, -18],
  ];
  const repeated = $derived(step === 12);
  // The repeated batch uses the same pan, deposits, steam and fold, alongside the first pancake.
  const ends = [0.09, 0.26, 0.38, 0.55, 0.69, 0.79, 1];
  const stageIndex = $derived(repeated ? ends.findIndex((end) => t < end) : 0);
  const index = $derived(stageIndex < 0 ? ends.length - 1 : stageIndex);
  const s = $derived(repeated ? 5 + index : step);
  const u = $derived(
    repeated ? part(t, index === 0 ? 0 : ends[index - 1], ends[index]) : t,
  );
  const reframe = $derived(
    repeated ? 1 : step === 11 ? ease(t, 0.54, 0.73) : 0,
  );
  const px = $derived(mix(146, 78, reframe)),
    py = $derived(mix(120, 119, reframe));
  const size = $derived(mix(1, 0.7, reframe)),
    plateX = $derived(mix(403, 235, reframe));
  const panTilt = $derived(
    s === 8
      ? 5 *
          Math.sin(2 * Math.PI * part(u, 0.38, 0.91)) *
          Math.sin(Math.PI * part(u, 0.38, 0.91))
      : 0,
  );
  const pan = $derived(
    `translate(${px} ${py}) scale(${size}) rotate(${panTilt}) translate(-146 -120)`,
  );
  const pushed = $derived(s === 6 ? ease(u, 0.66, 0.9) : s > 6 ? 1 : 0);
  const browned = $derived(s === 6 ? ease(u, 0.32, 0.71) : Number(s > 6));
  const set = $derived(
    s === 8
      ? ease(u, 0.77, 1) * 0.12
      : s === 9
        ? 0.12 + 0.13 * ease(u, 0.62, 0.97)
        : s >= 10
          ? 0.25
          : 0,
  );
  const crisp = $derived(s === 10 ? ease(u, 0.29, 0.97) : s > 10 ? 1 : 0);
  const fold = $derived(s === 11 ? ease(u, 0.14, 0.53) : 0);
  const trip = $derived(s === 11 ? ease(u, 0.69, 0.96) : 0);
  const lid = $derived(
    s === 9 ? 1 - ease(u, 0.49, 0.73) : s === 10 ? ease(u, 0, 0.32) : 1,
  );
</script>

{#snippet meat(i: number, cooked: number)}
  <g transform="rotate({[-8, 4, -3, 10][i]}) scale(.39 .49)"
    >{@render porkBelly(cooked)}</g
  >
{/snippet}
{#snippet onions(soft: number)}
  {#each onionSites as [x, y], i (x)}<g
      transform="translate({x} {y}) rotate({((i % 4) - 2) * 15}) scale(.66 {mix(
        0.79,
        0.6,
        soft,
      )})">{@render strip(i, 0.16 * soft)}</g
    >{/each}
{/snippet}
{#snippet sprouts(amount: number)}
  {#each sproutSites as [x, y], i (sproutSites[i])}
    {@const drop = ease(amount, i * 0.034, 0.45 + i * 0.034)}
    {#if drop > 0}<g
        transform="translate({x + 36 * (1 - drop)} {y -
          67 * (1 - drop)}) rotate({((i % 4) - 1.6) * 19 +
          34 * (1 - drop)}) scale(.84)"><PadThaiBite kind="sprout" /></g
      >{/if}
  {/each}
{/snippet}
{#snippet filling()}
  {#each meatSites as _, i (i)}<g
      transform="translate({-55 + i * 8} {-12 + i * 4})">{@render meat(i, 1)}</g
    >{/each}
  {@render onions(1)}
{/snippet}
{#snippet folded(f: number)}
  <ThinPancake brown={0.67} turmeric half="back" crisp={1} />
  {@render filling()}{@render sprouts(1)}
  <!-- The far half stays on the skillet. The near rim swings up and away over the sprouts. -->
  <g transform="scale(1 {Math.cos(Math.PI * f) - 1.9 * Math.sin(Math.PI * f)})"
    ><ThinPancake brown={0.67 + 0.26 * f} turmeric half="front" crisp={1} /></g
  >
  {#if f > 0.86}<path
      d="M-85 0 Q-60 -3 -48 -1 T-11 -.4 T23 -1 T61 -1 Q76 0 84 -3"
      fill="none"
      stroke="#c18737"
      stroke-width={1.6 * ease(f, 0.86, 1)}
    />{/if}
{/snippet}
{#snippet portionTray(kind: "meat" | "onion" | "sprout")}
  {@const leave = ease(
    u,
    kind === "sprout" ? 0.4 : 0.38,
    kind === "sprout" ? 0.56 : 0.56,
  )}
  {#if leave < 1}<g
      transform="translate({kind === 'sprout' ? 177 : 149} {54 -
        72 * leave}) scale(1.02 .69)"
      opacity={1 - leave}>{@render plate()}</g
    >{/if}
{/snippet}

<g
  stroke="#41382d"
  stroke-width="2"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step === 1}
    <PancakeBatter mode="khmer" progress={t} />
  {:else if step === 2}
    <g transform="translate(146 120) scale(1.13)"
      >{@render batterBowl("#f0ce54")}
      {#each [-38, -10, 11, 36, 22] as x, i (x)}<ellipse
          cx={x}
          cy={(i % 3) * 3 - 3}
          rx="2.2"
          ry=".9"
          fill="#ffea97"
          stroke="#bf9c48"
          stroke-width=".6"
          opacity={1 - ease(t, i * 0.065, 0.56 + i * 0.07)}
        />{/each}
    </g>
    {@render timer("15 min", t)}
  {:else if step === 3 || step === 4}
    <KhmerBanhXeoCuts onion={step === 3} progress={t} />
  {:else if step <= 12}
    <g transform="translate({px} {py}) scale({size}) translate(-146 -120)"
      >{@render burner(146, 177, s === 5 ? ease(u, 0, 0.23) * 0.9 : 0.9)}</g
    >
    <g transform={pan}>
      <Skillet />
      {@render fat(s === 5 ? ease(u, 0.24, 0.71) : 1)}
      {#if s === 8 || s === 9 || s === 10}
        {@const deposited = s === 8 ? ease(u, 0.36, 0.68) : 1}
        {@const spread = s === 8 ? ease(u, 0.47, 0.86) : 1}
        {#if deposited > 0}<g
            transform="translate({146 +
              14 * (1 - spread)} 120) scale({deposited *
              (0.46 + 0.54 * spread)} {deposited * (0.51 + 0.49 * spread)})"
            ><ThinPancake turmeric brown={set + 0.42 * crisp} {crisp} /></g
          >{/if}
      {/if}
      {#if s >= 6 && s <= 10}
        {#if s === 6}{@render portionTray("meat")}{/if}
        {#each meatSites as [x, y], i (x)}
          {@const land =
            s === 6 ? ease(u, 0.045 + i * 0.055, 0.23 + i * 0.055) : 1}
          <g
            transform="translate({146 +
              mix(x * 0.75, mix(x, -55 + i * 8, pushed), land)} {mix(
              52 + y * 0.5,
              120 + mix(y, -12 + i * 4, pushed),
              land,
            ) -
              7 * Math.sin(Math.PI * land)})">{@render meat(i, browned)}</g
          >
        {/each}
        {#if s === 6 && u > 0.5 && u < 0.96}
          {@const touch = ease(u, 0.51, 0.66) - ease(u, 0.9, 0.96)}
          <WoodenSpoon
            x={204 - 68 * pushed + 17 * (1 - touch)}
            y={124 - 42 * (1 - touch) - 5 * pushed}
            angle={38}
          />
        {/if}
      {/if}
      {#if s === 7}
        {@render portionTray("onion")}
        {#each onionSites as [x, y], i (x)}
          {@const land = ease(u, 0.025 + i * 0.031, 0.22 + i * 0.035)}
          {@const cook = ease(u, 0.43, 0.98)}
          <g
            transform="translate({146 + x} {mix(
              53 + y * 0.4,
              120 + y,
              land * land,
            )}) rotate({((i % 4) - 2) * 15}) scale(.66 {mix(0.79, 0.6, cook)})"
            >{@render strip(i, 0.16 * cook)}</g
          >
        {/each}
      {:else if s >= 8 && s <= 10}
        <g transform="translate(146 120)">{@render onions(1)}</g>
      {/if}
      {#if s === 8}
        {@const stir = ease(u, 0, 0.21)}
        {@const gone = ease(u, 0.17, 0.34)}
        {#if gone < 1}<g transform="translate({65 - 80 * gone} 63) scale(.43)"
            >{@render batterBowl("#f0ce54")}{@render beat(0, 0, stir)}</g
          >{/if}
        {#if u >= 0.26}{@render cupPour(
            part(u, 0.26, 0.83),
            167,
            119,
            "#f0ce54",
            0.5,
          )}{/if}
      {:else if s === 9 || s === 10}
        {#if s === 9}
          {@render portionTray("sprout")}
          <!-- Sprouts move off the plate, not from nowhere above the pan. -->
          {#each sproutSites as [x, y], i (sproutSites[i])}
            {@const drop = ease(part(u, 0, 0.56), i * 0.034, 0.45 + i * 0.034)}
            <g
              transform="translate({mix(177 + x * 0.67, 146 + x, drop)} {mix(
                52 + y * 0.42,
                120 + y,
                drop * drop,
              )}) rotate({((i % 4) - 1.6) * 19 + 34 * (1 - drop)}) scale(.84)"
              ><PadThaiBite kind="sprout" /></g
            >
          {/each}
        {:else}<g transform="translate(146 120)">{@render sprouts(1)}</g>{/if}
        {@render cover(lid, s === 9 ? ease(u, 0.7, 1) : 1 - ease(u, 0, 0.32))}
        {#if s === 10 && u < 0.5}<g
            opacity={Math.sin(Math.PI * part(u, 0.05, 0.5))}
            >{@render steam(147, 92, u)}</g
          >{/if}
      {/if}
      {#if s === 5}{@render oilBottle(part(u, 0.21, 0.9) * 0.3)}{/if}
    </g>
    {#if !repeated && s === 5}
      <text
        x="19"
        y="39"
        font-size="15"
        font-weight="bold"
        font-family="sans-serif"
        fill="#f2d394"
        stroke="none"
        opacity={ease(u, 0, 0.25)}>375°F / 190°C</text
      >
    {/if}
    {#if !repeated && (s === 6 || s === 7 || s === 9 || s === 10)}
      {@render timer(
        s === 7 ? "1 min" : s === 9 ? "2 min" : "3–4 min",
        s === 9
          ? part(u, 0.7, 1)
          : s === 10
            ? part(u, 0.28, 1)
            : part(u, 0.36, 0.93),
      )}
    {/if}
    {#if repeated || s === 11}
      <g transform="translate({plateX} 140) scale(1.15 .98)"
        >{@render plate()}</g
      >
      {#if repeated}<g
          transform="translate({plateX - 4} 139) rotate(-5) scale(.70)"
          >{@render folded(1)}</g
        >{/if}
    {/if}
    {#if s === 11}
      {@const approach = ease(u, 0, 0.18)}
      {@const cx = mix(px, plateX + (repeated ? 3 : 0), trip)}
      {@const cy =
        mix(py, 137 - (repeated ? 5 : 0), trip) - 18 * Math.sin(Math.PI * trip)}
      {@const surface = mix(size, 0.7, trip)}
      <g transform="translate({cx} {cy}) scale({surface})">
        <g
          transform="translate({30 -
            12 * approach +
            35 * ease(u, 0.92, 1)} {28 -
            12 * approach -
            30 * Math.sin(Math.PI * fold) -
            30 * fold}) rotate({-10 - 12 * fold}) scale(.93)"
          opacity={1 - ease(u, 0.93, 1)}>{@render spatula()}</g
        >
        {@render folded(fold)}
      </g>
    {/if}
  {:else}
    {@const serve = ease(t, 0, 0.48)}
    {@const dip = ease(t, 0.48, 0.76)}
    <g
      transform="translate({mix(235, 133, serve)} {mix(
        140,
        126,
        serve,
      )}) scale({mix(1, 1.42, serve)})"
    >
      <g transform="scale(1.15 .98)">{@render plate()}</g>
      <g transform="translate(-4 -1) rotate(-5) scale(.70)"
        >{@render folded(1)}</g
      >
      <g transform="translate(3 -8) scale(.70)">{@render folded(1)}</g>
    </g>
    <g transform="translate({mix(354, 253, serve)} 146) scale(.5)">
      {@render bowl()}
      {#if dip > 0}<ellipse
          rx={57 * dip}
          ry={10 * dip}
          fill="#9a542d"
          stroke="#72391f"
          stroke-width="1.7"
        /><path
          d="M-35 0 q10 -4 23 -4"
          stroke="#d99855"
          fill="none"
          opacity={dip}
        />{/if}
    </g>
    {#if t >= 0.28 && t < 0.95}
      {@const load = 1 - ease(t, 0.46, 0.74)}
      {@const tip = ease(t, 0.38, 0.51) - ease(t, 0.75, 0.9)}
      {@const out = ease(t, 0.78, 0.95)}
      <g
        transform="translate({249 + 51 * out} {92 - 38 * out}) rotate({-34 *
          tip}) scale(.83)"
        opacity={ease(t, 0.28, 0.39) - out}
        >{@render spoon()}
        {#if load > 0}<ellipse
            cy="-1.5"
            rx={11 * load}
            ry={4.6 * load}
            transform="rotate(-20)"
            fill="#a25a31"
            stroke="none"
          />{/if}
      </g>
      {#if t > 0.46 && t < 0.78}<path
          d="M241 96 q3 20 9 50"
          fill="none"
          stroke="#b97a45"
          stroke-width={3.6 * Math.sin(Math.PI * part(t, 0.46, 0.78))}
        />{/if}
    {/if}
  {/if}
</g>
