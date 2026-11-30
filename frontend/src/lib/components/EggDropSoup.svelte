<svelte:options namespace="svg" />

<script lang="ts">
  import {
    broth,
    tippedBowl,
    vegetables,
    ribbons,
  } from "./EggDropBroth.svelte";
  import { wok, burner, bowl } from "./KitchenWok.svelte";
  import { timer } from "./PadThai.svelte";
  import { part, ease, mix, spoon } from "./ZucchiniKitchen.svelte";
  import { oilBottle, steam } from "./ChickenCouscousTools.svelte";
  import { eggContents } from "./CrackedEgg.svelte";
  import { fork } from "./CarbonaraFood.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import KitchenLadle from "./KitchenLadle.svelte";
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import PadThaiBite from "./PadThaiBite.svelte";
  import SoupPrep from "./SoupPrep.svelte";
  import PotatoSaladPrep from "./PotatoSaladPrep.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
  const p = $derived(progress);
  const heat = $derived(step === 3 ? ease(p, 0.08, 0.91) : 1);
  const stir = $derived(
    step === 4
      ? part(p, 0.67, 0.95)
      : step === 7
        ? part(p, 0.12, 0.92)
        : step === 10
          ? part(p, 0.04, 0.94)
          : 0,
  );
  const sweep = $derived(Math.sin(stir * Math.PI * 4));
  const seasonings = ["#f9f8e9", "#fff1d2", "#e1d4b8"];
  const scallions = [
    [-32, 2],
    [-12, -5],
    [6, 0],
    [22, -3],
    [31, 4],
    [-8, 4],
    [12, 7],
  ];
</script>

{#snippet mixBowl(egg: boolean)}
  {@const beat = ease(p, 0.12, 0.82)}
  {@const cycle = part(p, 0.12, 0.82) * Math.PI * 6}
  {@const dip = ease(p, 0.01, 0.14) - ease(p, 0.83, 0.97)}
  <g transform="translate(154 125) scale(2.35)">
    {@render bowl(egg ? "#ebd69b" : "#c4d4cb")}
    <g opacity={1 - beat}>
      {#if egg}
        <g transform="scale(.9 .52)">{@render eggContents()}</g>
      {:else}
        <path
          d="M-21 1 Q-17 -3 -12 -3 Q-6 -9 0 -7 Q4 -8 10 -2 Q15 -3 20 1 Q10 6 -4 5 Q-17 5 -21 1Z"
          fill="#f1eddf"
          stroke="#bdb8a8"
          stroke-width=".8"
        />
        <path
          d="M-7 -4 l2 -1 M2 -3 h2 M-12 1 l2 -1"
          stroke="#d5ccba"
          stroke-width=".9"
        />
      {/if}
    </g>
    <ellipse
      rx="24.7"
      ry="5.1"
      fill={egg ? "#edbc4f" : "#eee8d8"}
      stroke="none"
      opacity={beat}
    />
    {#if dip > 0}
      <path
        d="M-17 1 C-13 5 10 5 17 1 C22 -3 0 -4 -4 -1 Q-6 2 4 1"
        stroke={egg ? "#ffe4a0" : "#c3c4b8"}
        stroke-width=".9"
        fill="none"
        opacity={dip}
      />
    {/if}
  </g>
  <g
    transform="translate({155 + Math.sin(cycle) * 24} {101 +
      24 * dip +
      Math.cos(cycle) * 2}) rotate({egg
      ? 7 + Math.sin(cycle) * 9
      : 26 + Math.sin(cycle) * 10})"
    opacity={1 - ease(p, 0.86, 1)}
  >
    {#if egg}{@render fork()}{:else}<BalloonWhisk />{/if}
  </g>
{/snippet}

{#snippet season()}
  {#each seasonings as color, i (color)}
    {@const release = part(p, 0.05 + i * 0.13, 0.18 + i * 0.13)}
    {@const out = ease(p, 0.18 + i * 0.13, 0.27 + i * 0.13)}
    <g
      transform="translate({78 + i * 52} {68 -
        (i % 2) * 13 -
        16 * out}) rotate({-17 + 47 * release}) scale(.69)"
      opacity={1 - out}
    >
      {@render spoon()}
      <path
        d="M-14 3 q3 -10 12 -12 q11 -1 15 3 Q7 5 -14 3Z"
        fill={color}
        stroke="#ada58b"
        stroke-width="1"
        opacity={1 - release}
      />
    </g>
    {#each [0, 1, 2, 3, 4, 5, 6] as j (j)}
      {@const fall = part(
        p,
        0.055 + i * 0.13 + j * 0.006,
        0.2 + i * 0.13 + j * 0.006,
      )}
      {#if fall > 0 && fall < 1}<circle
          cx={78 + i * 52 + Math.sin(j) * 4 + fall * (12 - i * 4)}
          cy={mix(68 - (i % 2) * 13, 119 + (j % 3) * 2, fall * fall)}
          r={1.5}
          fill={color}
          stroke="none"
        />{/if}
    {/each}
  {/each}
  {#if p >= 0.44 && p < 0.75}
    {@render oilBottle((p - 0.44) * 1.02)}
  {/if}
{/snippet}

{#snippet serve()}
  {@const trip = part(p, 0.03, 0.65)}
  {@const up = ease(trip, 0.06, 0.33)}
  {@const reach = ease(trip, 0.28, 0.66)}
  {@const pour = ease(trip, 0.66, 0.85)}
  {@const away = ease(trip, 0.89, 1)}
  {@const full = ease(trip, 0.01, 0.15) * (1 - pour)}
  <g transform="translate(78 119) scale(.71)">
    {@render wok(0)}{@render broth(p, 0.45, 1)}{@render vegetables(
      1,
    )}{@render ribbons(1, 1)}
  </g>
  <g transform="translate(224 132) scale(2.05)">
    {@render bowl("#e2b96b", pour)}
    {#if pour > 0}
      <g transform="scale(.28 .27)" opacity={pour}
        >{@render vegetables(1)}{@render ribbons(1, 1)}</g
      >
    {/if}
  </g>
  {#if trip > 0.64 && trip < 0.87}
    <path
      d="M219 76 Q224 92 221 {mix(76, 132, part(trip, 0.64, 0.7))}"
      fill="none"
      stroke="#e1b665"
      stroke-width="5"
    />
  {/if}
  {#if away < 1}
    <g
      transform="translate({mix(91, 219, reach) + 12 * away} {119 -
        47 * up -
        26 * away}) rotate({pour * 45})"
      opacity={1 - away}
    >
      <KitchenLadle {full} liquid="#e2b96b" />
    </g>
  {/if}
  {#if p > 0.58}
    {@const garnish = part(p, 0.65, 0.95)}
    {@const clear = ease(p, 0.89, 0.98)}
    <g
      transform="translate({262 + 30 * clear} {68 - 23 * clear}) rotate({-24 *
        garnish}) scale(.7)"
      opacity={ease(p, 0.58, 0.67) - clear}>{@render bowl()}</g
    >
    {#each scallions as [x, y], i (x)}
      {@const f = ease(garnish, i * 0.07, 0.45 + i * 0.07)}
      <g
        transform="translate({mix(255 + (i % 3) * 3, 224 + x, f)} {mix(
          65 - Math.floor(i / 3) * 2,
          132 + y,
          f * f,
        )}) rotate({i * 21 * f}) scale(.72)"
        opacity={ease(p, 0.58, 0.67)}><PadThaiBite kind="onion" /></g
      >
    {/each}
  {/if}
{/snippet}

<g
  stroke="#352e29"
  stroke-width="2.3"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step === 1}
    <SoupPrep step={2} progress={p} />
  {:else if step === 2}
    <g transform="translate({-21 * ease(p, 0.82, 1)} 0)"
      ><PotatoSaladPrep step={4} progress={part(p, 0, 0.81)} /></g
    >
  {:else if step === 6 || step === 8}
    {@render mixBowl(step === 8)}
  {:else if step === 11}
    {@render serve()}
  {:else}
    {@render burner(0.25 + 0.75 * heat)}
    <g transform="translate(144 121)">
      {@render wok(0)}
      {@render broth(
        p,
        heat,
        step === 7 ? ease(p, 0.24, 0.77) : Number(step > 7),
      )}
      {#if step === 4 && p > 0.48}
        <g
          fill="none"
          stroke="#a77e36"
          stroke-width="1.7"
          opacity={ease(p, 0.48, 0.62) * (1 - 0.72 * stir)}
          ><ellipse cx="13" cy="-2" rx={4 + 7 * stir} ry="2.1" /><ellipse
            cx={24 + stir * 8}
            cy="3"
            rx="4.3"
            ry="1.8"
          /></g
        >
      {/if}
      {#if step === 5}
        {@const out = ease(p, 0.65, 0.92)}
        <g
          transform="translate({52 + 26 * out} {-65 - 23 * out}) rotate({-29 *
            ease(p, 0.08, 0.4)}) scale(.88)"
          opacity={1 - out}>{@render bowl()}</g
        >
      {/if}
      {#if step >= 5}{@render vegetables(step === 5 ? p : 1, sweep)}{/if}
      {#if step >= 9}{@render ribbons(
          step === 9 ? part(p, 0.24, 0.75) : 1,
          step === 10 ? ease(p, 0.08, 0.93) : 0,
          sweep,
        )}{/if}
    </g>
    <g opacity={heat * 0.73}>{@render steam(111, 88, p)}</g>
    {#if step === 4}{@render season()}{/if}
    {#if step === 7 || step === 9}
      {@render tippedBowl(
        p,
        187,
        51,
        153,
        119,
        step === 7 ? "#eee8d8" : "#edbc4f",
        step === 7 ? 0.16 : 0,
      )}
    {/if}
    {#if step === 4 || step === 7 || step === 10}
      {@const dip =
        step === 4
          ? ease(p, 0.64, 0.71) - ease(p, 0.91, 0.99)
          : ease(p, 0.02, 0.11) - ease(p, 0.89, 0.99)}
      {#if dip > 0}<g opacity={dip}
          ><WoodenSpoon
            x={144 + 34 * sweep}
            y={95 + 27 * dip + 4 * Math.cos(stir * 4 * Math.PI)}
            angle={26 + sweep * 13}
          /></g
        >{/if}
    {/if}
    {#if step === 10}{@render timer("8 s", stir)}{/if}
  {/if}
</g>
