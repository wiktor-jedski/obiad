<svelte:options namespace="svg" />

<script lang="ts">
  import {
    board,
    bowl,
    spoon,
    sieve,
    ease,
    mix,
    part,
  } from "./ZucchiniKitchen.svelte";
  import { oilBottle, steam, thermometer } from "./ChickenCouscousTools.svelte";
  import { burner, measuringCup, fat, ripples } from "./CarbonaraFood.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import {
    whole,
    transfer,
    feeder,
    dishTilt,
    retreat,
  } from "./PotatoSaladFood.svelte";
  import {
    gratin,
    round,
    bacon,
    breast,
    pea,
    spinach,
    helping,
    leaves,
    rounds,
  } from "./ChickenGratinFood.svelte";
  import Slices from "./GratinPitaSlices.svelte";
  import ChickenCouscousPrep from "./ChickenCouscousPrep.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  import Skillet from "./Skillet.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import BoxGrater from "./BoxGrater.svelte";
  import KitchenOven from "./KitchenOven.svelte";
  import Leftovers from "./BreadOmeletteLeftovers.svelte";

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const rashers = [
    [100, 103, -6],
    [169, 105, 4],
    [110, 125, 6],
    [181, 128, -5],
  ];
  const servings = [
    [83, 85],
    [228, 85],
    [83, 151],
    [228, 151],
  ];
  const peas = Array.from({ length: 34 }, (_, i) => {
    const a = i * 2.4,
      r = Math.sqrt((i + 0.5) / 34);
    return {
      x: 160 + 52 * r * Math.cos(a),
      y: 111 + 12 * r * Math.sin(a),
      angle: 0,
    };
  });
  const potatoes = rounds.map((_, i) => ({
    x: 118 + (i % 6) * 16 + 3 * (Math.floor(i / 6) % 2),
    y: 104 + Math.floor(i / 6) * 6,
    angle: ((i * 17) % 26) - 13,
  }));
</script>

{#snippet potatoBody()}<g transform="scale(1.82 1.53)">{@render whole()}</g
  >{/snippet}
{#snippet potatoFace()}
  <ellipse
    rx="13"
    ry="18"
    fill="#eed09b"
    stroke="#ae7858"
    stroke-width="2"
  /><path d="M-7 -7 q2 -6 6 -7" fill="none" stroke="#fae2ad" />
{/snippet}
{#snippet season(n: number)}
  {@const swing = ease(n, 0, 0.2) - ease(n, 0.78, 1)}
  {#if n > 0 && n < 1}<g
      transform="translate({155 + 80 * (1 - swing)} {67 -
        31 * (1 - swing)}) rotate({-130 + 12 * Math.sin(n * 32)})"
    >
      <rect x="-9" y="-24" width="19" height="25" rx="6" fill="#d5b39a" /><rect
        x="-10"
        y="-3"
        width="21"
        height="7"
        rx="2"
        fill="#9a9e97"
      />
      <path d="M-5 2h2m5 0h2" fill="none" stroke="#605747" />
    </g>{/if}
  {#each [0, 1, 2, 3, 4, 5, 6, 7, 8] as i (i)}{@const f = part(
      n,
      0.17 + 0.048 * i,
      0.32 + 0.048 * i,
    )}{#if f > 0 && f < 1}<circle
        cx={mix(155, 99 + i * 15, f)}
        cy={mix(71, 116, f)}
        r="1.3"
        fill={i % 2 ? "#e7d8c0" : "#73634c"}
        stroke="none"
      />{/if}{/each}
{/snippet}

{#snippet simmer(green: boolean)}
  {@const a = part(p, 0, 0.62)}
  {@render burner(160, 168, 0.8)}<SoupVessel fill="#a9bdb2" />
  {@render feeder(a)}
  {#each green ? peas : potatoes as s, i (s)}
    <g
      transform={transfer(
        a,
        i,
        green ? peas.length : potatoes.length,
        s.x,
        s.y,
        s.angle,
        green ? 1 : 0.66,
      )}
    >
      {#if green}{@render pea()}{:else}{@render round()}{/if}
    </g>
  {/each}
  <g transform="translate(160 110)">{@render ripples(p, 0.63)}</g>
  <g opacity={ease(p, 0.12, 0.43)}>{@render steam(162, 94, p)}</g>
{/snippet}

{#snippet drain(green: boolean, n: number)}
  {@const tilt = ease(n, 0, 0.32) - ease(n, 0.78, 1)}
  {@const away = ease(n, 0.78, 1)}
  {@const cx = mix(224, 144, tilt) - 233 * away}
  {@const cy = mix(112, 82, tilt) - 80 * away}
  {@const scale = 1 - 0.3 * tilt}
  {@const angle = 55 * tilt}
  {@const theta = (angle * Math.PI) / 180}
  {@const container = ease(n, 0.01, 0.27)}
  {@const drop = ease(n, 0.24, 0.31) - ease(n, 0.75, 0.86)}
  <g transform="translate({190 + 184 * (1 - container)} 154) scale(.8 .65)"
    >{@render bowl()}</g
  >
  <g transform="translate({184 + 190 * (1 - container)} 115) scale(.82)"
    >{@render sieve()}</g
  >
  {#if n > 0 && n < 0.89}<g fill="none" stroke="#b0d0cc" opacity={drop}>
      <path d="M{cx} {cy} q13 3 19 29" stroke-width="5" /><path
        d="M169 143 l-1 8 m9 -10 l1 14 m8 -13 l1 7"
        stroke-width="2.3"
      />
    </g>{/if}
  <g
    transform="translate({cx} {cy}) rotate({angle}) scale({scale}) translate(-224 -112)"
    ><SoupVessel fill="#acbcb1" /></g
  >
  {#each green ? [...peas, ...leaves] : potatoes as s, i (s)}
    {@const at =
      0.31 +
      (0.4 * i) / (green ? peas.length + leaves.length : potatoes.length)}
    {@const slide = ease(n, at - 0.14, at)}
    {@const f = part(n, at, at + 0.135)}
    {@const x = (s.x - 224) * (1 - slide) * scale}
    {@const y = (s.y - 112) * (1 - slide) * scale}
    {@const sx = cx + x * Math.cos(theta) - y * Math.sin(theta)}
    {@const sy = cy + x * Math.sin(theta) + y * Math.cos(theta)}
    {@const tx = 185 + (s.x - 160) * 0.76}
    {@const ty = 114 + (s.y - 111) * 0.68}
    <g
      transform="translate({f === 0 ? sx : mix(144, tx, f)} {f === 0
        ? sy
        : mix(82, ty, f * f)}) rotate({s.angle}) scale({green
        ? mix(1, 0.86, f)
        : 0.66})"
    >
      {#if !green}{@render round()}{:else if i < peas.length}{@render pea()}{:else}{@render spinach(
          1,
        )}{/if}
    </g>
  {/each}
{/snippet}

{#snippet gratinScene()}
  {@const load = step === 4 ? part(p, 0.12, 0.51) : 1}
  {@const stock = step === 4 ? ease(p, 0.47, 0.63) : 1}
  {@const seasonTime = step === 6 ? part(p, 0.71, 1) : Number(step > 6)}
  {@const pot = step === 6 ? part(p, 0, 0.72) : step > 6 ? 1 : -1}
  {@const cream = step === 7 ? ease(p, 0.19, 0.82) : Number(step > 7)}
  {@const cheese = step === 8 ? part(p, 0.06, 0.88) : Number(step > 8)}
  {@const stir = step === 4 ? ease(p, 0.66, 0.72) - ease(p, 0.88, 0.99) : 0}
  {#if step === 4}{@render burner(158, 150, 0.8)}{/if}
  {#if step === 4}{@render feeder(load)}{/if}
  {#if step === 6 && pot < 1}<g
      transform="translate({125 - 174 * retreat(pot)} {67 -
        20 * retreat(pot)}) rotate({dishTilt(pot)}) scale(.57) translate(-60 0)"
      >{@render sieve()}</g
    >{/if}
  {@render gratin(id, load, stock, pot, seasonTime, cream, cheese, 0, stir)}
  {#if step === 4}
    {@render oilBottle(part(p, 0, 0.61))}
    {@const pour = ease(p, 0.41, 0.49) - ease(p, 0.62, 0.7)}
    {#if pour > 0}<g
        transform="translate(166 66) rotate({-43 *
          pour}) scale(.66) translate(27 25)"
        >{@render measuringCup(1 - stock)}</g
      >
      {#if stock > 0 && stock < 1}<path
          d="M166 66 Q158 81 163 112"
          fill="none"
          stroke="#e1c387"
          stroke-width="4"
        />{/if}
    {/if}
    {#if stir > 0}<g opacity={stir}
        ><WoodenSpoon
          x={158 + 54 * Math.sin(part(p, 0.65, 0.95) * Math.PI * 2)}
          y={113 + 5 * Math.cos(p * 21) - 15 * (1 - stir)}
          angle={33}
        /></g
      >{/if}
    <g opacity={ease(p, 0.61, 0.8)}>{@render steam(158, 92, p)}</g>
  {:else if step === 6}{@render season(seasonTime)}
  {:else if step === 7}
    {@const down = ease(p, 0, 0.19) - ease(p, 0.82, 1)}
    {#if p < 1}<g
        transform="translate({mix(62, 256, cream)} {112 -
          54 * (1 - down) +
          6 * Math.sin(cream * 18)}) rotate(-9)"
        >{@render spoon()}
        {#if cream < 0.97}<ellipse
            rx={12 - 5 * cream}
            ry={5 - 2 * cream}
            fill="#f9ebce"
            stroke="#cdbb98"
            stroke-width="1"
          />{/if}
      </g>{/if}
  {:else if step === 8}
    {@const x = mix(73, 245, part(cheese, 0.05, 0.82))}
    {@const away = ease(p, 0.88, 1)}
    {@const rub = (1 - Math.cos(cheese * Math.PI * 10)) / 2}
    {#if away < 1}<g
        transform="translate({x + 65 * away} {74 -
          90 * away}) scale(.48) translate(-166 -149)"
      >
        <BoxGrater />
        <g transform="translate({170 - 10 * rub} {63 + 42 * rub}) rotate(7)">
          <path
            d="M{-42 + 19 * cheese} -5 l16 -16 L9 -12 L5 3Z"
            fill="#ebce7d"
            stroke="#9b824b"
          />
          <path
            d="M{-42 + 19 * cheese} -5 L5 3 L4 14 L{-41 + 19 * cheese} 6Z"
            fill="#d5b166"
          />
        </g>
      </g>{/if}
  {/if}
{/snippet}

{#snippet grill()}
  {@const inside = ease(p, 0.04, 0.3) - ease(p, 0.78, 0.99)}
  {@const closed = ease(p, 0.31, 0.43) - ease(p, 0.68, 0.78)}
  <KitchenOven heat={1} door={1 - closed} setting="Grill">
    <g
      transform="translate({mix(150, 160, inside)} {mix(
        150,
        112,
        inside,
      )}) scale({mix(0.78, 0.6, inside)}) translate(-158 -117)"
    >
      {@render gratin(id, 1, 1, 1, 1, 1, 1, ease(p, 0.4, 0.73))}
    </g>
  </KitchenOven>
{/snippet}

{#snippet frying(chicken: boolean)}
  {@render burner(146, 169, 0.77)}<Skillet />
  {@render fat(chicken ? 1 : ease(p, 0.15, 0.57), 1)}
  <g transform="translate(269 151) scale(.51)">{@render plate()}</g>
  {#each rashers as site, i (site)}
    {@const take = chicken ? 1 : ease(p, 0.58 + 0.068 * i, 0.77 + 0.068 * i)}
    <g
      transform="translate({mix(site[0], 262 + i * 3, take)} {mix(
        site[1],
        145 + i * 1.6,
        take,
      ) -
        39 * Math.sin(Math.PI * take)}) rotate({mix(
        site[2],
        -9 + i * 4,
        take,
      )}) scale({1 - 0.24 * take})"
      >{@render bacon(chicken ? 1 : ease(p, 0.08, 0.54))}</g
    >
    {#if !chicken && take > 0 && take < 1}<g
        transform="translate({mix(site[0], 262 + i * 3, take)} {mix(
          site[1],
          145 + i * 1.6,
          take,
        ) -
          39 * Math.sin(Math.PI * take)})"
        ><path
          d="M-5 -3 L14 -45 Q17 -49 22 -44 L7 -2"
          fill="none"
          stroke="#b7c8c8"
          stroke-width="3.4"
        /></g
      >{/if}
  {/each}
  {#if chicken}
    {#each rashers as s, i (s)}
      {@const flip = ease(p, 0.18 + 0.07 * i, 0.42 + 0.07 * i)}
      <g
        transform="translate({s[0]} {s[1] -
          14 * Math.sin(Math.PI * flip)}) rotate({s[2]}) scale(1 {Math.max(
          0.09,
          Math.abs(Math.cos(Math.PI * flip)),
        )})">{@render breast(flip >= 0.5)}</g
      >
      {#if flip > 0 && flip < 1}<path
          d="M{s[0] + 15} {s[1] -
            14 * Math.sin(Math.PI * flip)} l9 -5 l29 -39 M{s[0] + 18} {s[1] -
            5 -
            14 * Math.sin(Math.PI * flip)} l36 -40"
          fill="none"
          stroke="#bbc8c4"
          stroke-width="3"
        />{/if}
    {/each}
    <g transform="translate(4 -7)">{@render thermometer(p)}</g>
  {/if}
{/snippet}

{#snippet greens()}
  {#if p < 0.58}
    {@render burner(160, 168, 0.72)}<SoupVessel fill="#a9bdb2" />
    {#each peas as s (s)}<g transform="translate({s.x} {s.y})"
        >{@render pea()}</g
      >{/each}
    {@const n = part(p, 0, 0.4)}
    {@render feeder(n)}
    {#each leaves as l, i (l)}<g
        transform={transfer(n, i, leaves.length, l.x, l.y, l.angle, 1)}
        >{@render spinach(ease(p, 0.28, 0.54))}</g
      >{/each}
    {@render steam(160, 94, p)}
  {:else}{@render drain(true, part(p, 0.58, 1))}{/if}
{/snippet}
{#snippet plated(t: number)}
  {@const a = ease(t, 0, 0.48)}
  {@const b = ease(t, 0.23, 0.69)}
  {@const c = ease(t, 0.41, 0.86)}
  {@const d = ease(t, 0.57, 1)}
  <g
    transform="translate({mix(-29, -25, a)} {-6 - 77 * (1 - a)})"
    opacity={Math.min(1, 8 * a)}>{@render breast(true)}</g
  >
  <g
    transform="translate({mix(42, 27, b)} {-8 - 77 * (1 - b)})"
    opacity={Math.min(1, 8 * b)}>{@render helping()}</g
  >
  <g
    transform="translate(-18 {2 - 74 * (1 - c)}) rotate(-10) scale(.85)"
    opacity={Math.min(1, 8 * c)}>{@render bacon(1)}</g
  >
  <g
    transform="translate(22 {8 - 55 * (1 - d)}) scale(.73)"
    opacity={Math.min(1, 8 * d)}
  >
    <g transform="rotate(-20)">{@render spinach(1)}</g><g
      transform="translate(10 1) rotate(26)">{@render spinach(1)}</g
    >
    {#each peas.slice(0, 12) as s (s)}<g
        transform="translate({(s.x - 160) * 0.58 - 8} {(s.y - 111) * 0.5 + 2})"
        >{@render pea()}</g
      >{/each}
  </g>
{/snippet}
{#snippet leftovers()}<g transform="scale(.73)">{@render plated(1)}</g
  >{/snippet}

<g
  stroke="#423b30"
  stroke-width="1.9"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step === 1}{@render board()}<g transform="translate(164 119) scale(1.32)"
      ><Slices progress={p} whole={potatoBody} section={potatoFace} /></g
    >
  {:else if step === 2 || step === 12}{@render simmer(step === 12)}
  {:else if step === 3}<ChickenCouscousPrep step={1} progress={p} />
  {:else if step === 4 || (step >= 6 && step <= 8)}{@render gratinScene()}
  {:else if step === 5}{@render drain(false, p)}
  {:else if step === 9}{@render grill()}
  {:else if step === 10 || step === 11}{@render frying(step === 11)}
  {:else if step === 13}{@render greens()}
  {:else if step === 14}{#each servings as s, i (s)}<g
        transform="translate({s[0]} {s[1]}) scale(.79)"
        >{@render plate()}{@render plated(
          part(p, 0.048 * i, 0.848 + 0.048 * i),
        )}</g
      >{/each}
  {:else if step === 15}<Leftovers step={6} progress={p} {leftovers} />{/if}
</g>
