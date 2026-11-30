<svelte:options namespace="svg" />

<script lang="ts">
  import RatatouillePrep from "./RatatouillePrep.svelte";
  import { chunk, type Vegetable } from "./RatatouilleFood.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  import Skillet from "./Skillet.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import { part, ease, mix, spoon } from "./ZucchiniKitchen.svelte";
  import { steam, cover, oilBottle } from "./ChickenCouscousTools.svelte";
  import { pistoOil, pistoBite } from "./PistoPan.svelte";
  import { burner } from "./CarbonaraFood.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { feeder, transfer } from "./PotatoSaladFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const tau = Math.PI * 2;
  const kinds: Vegetable[] = [
    "onion",
    "zucchini",
    "pepper",
    "eggplant",
    "tomato",
  ];
  const count = 9;
  const batches = kinds.map((kind, b) =>
    Array.from({ length: count }, (_, i) => {
      const a = 2.4 * i,
        r = Math.sqrt((i + 0.5) / count),
        rot = a + b * 1.41;
      return {
        i,
        kind: b === 0 && i % 3 === 0 ? ("garlic" as const) : kind,
        a: 28 * Math.sin(a),
        x: 86 + 44 * r * Math.cos(a),
        y: 128 + 13 * r * Math.sin(a),
        px: 234 + 37 * r * Math.cos(rot),
        py: 113 + 9 * r * Math.sin(rot) - b * 0.95,
        plateX: 101 + 49 * r * Math.cos(rot),
        plateY: 133 + 12 * r * Math.sin(rot),
      };
    }),
  );
  const batch = $derived(
    step === 11 ? 0 : step === 12 ? 1 : step === 13 ? 2 : step === 15 ? 3 : 4,
  );
  const cooking = $derived([11, 12, 13, 15].includes(step));
  const load = $derived(part(p, 0.14, 0.4));
  const stir = $derived(part(p, 0.4, 0.66));
  const lift = $derived(
    cooking ? ease(p, 0.665, 0.77) - ease(p, 0.91, 0.995) : 0,
  );
  const angle = $derived(35 * lift);
  const rimX = $derived(150 + 63 * lift),
    rimY = $derived(128 - 48 * lift);
  const old = $derived(cooking ? batch : step === 16 ? 4 : 5);
  const scoops = 3;
  function pick(b: number, i: number) {
    return (b * 3 + i * 2) % 5 < 3 ? (b + i) % scoops : -1;
  }
</script>

{#snippet pot()}
  <g transform="translate(234 115) scale(.8) translate(-160 -112)"
    ><SoupVessel fill={step >= 17 ? "#ac7556" : "#9e8c74"} /></g
  >
{/snippet}
{#snippet season(t: number)}
  {#each ["thyme", "oregano", "salt", "blackPepper", "thyme", "oregano", "salt", "blackPepper"] as k, i (i)}
    {@const f = ease(t, 0.06 + i * 0.066, 0.43 + i * 0.066)}
    {#if f > 0}<g
        transform="translate({mix(218 + i * 2, 213 + ((i * 19) % 45), f)} {mix(
          62,
          107 + ((i * 5) % 9),
          f * f,
        )}) rotate({18 * i}) scale(.57)"
        >{@render pistoBite(
          k as "thyme" | "oregano" | "salt" | "blackPepper",
        )}</g
      >{/if}
  {/each}
{/snippet}

<g
  stroke="#42382e"
  stroke-width="2"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step <= 10 || step === 14}
    <RatatouillePrep {step} progress={p} />
  {:else}
    {#if cooking || step === 16}
      {@render burner(85, 163, cooking ? 0.82 : 0)}
      <g
        transform="translate({rimX} {rimY}) rotate({angle}) scale(.66) translate(-243 -120)"
      >
        <Skillet />
        {#if cooking}{@render pistoOil(
            ease(p, 0.025, 0.13) * (1 - ease(p, 0.76, 0.9)),
          )}{/if}
      </g>
    {:else if step === 17}
      {@render burner(234, 159, 1 - 0.49 * ease(p, 0.21, 0.39))}
    {:else}
      <g transform="translate(100 134)">{@render plate()}</g>
    {/if}
    {@render pot()}
    {#if step === 18}
      {@const t = p >= 1 ? 1 : (p * scoops) % 1}
      {@const travel = ease(t, 0.25, 0.69)}
      {@const leave = ease(t, 0.82, 1)}
      {#if p < 1}
        <g
          transform="translate({mix(228, 101, travel) + 45 * leave} {mix(
            112,
            122,
            travel,
          ) -
            34 * Math.sin(travel * Math.PI) -
            42 * (1 - ease(t, 0, 0.15) + leave)}) rotate({13 * travel +
            17 * ease(t, 0.69, 0.83)}) scale(.83)"
          opacity={1 - leave}>{@render spoon()}</g
        >
      {/if}
    {/if}
    {#each batches.slice(0, old) as pieces, b (pieces)}
      {#each pieces as s (s)}
        {@const k = pick(b, s.i)}
        {@const phase = step === 18 && k >= 0 ? part(p * scoops - k) : 0}
        {@const carry = ease(phase, 0.25, 0.69)}
        {@const release = ease(phase, 0.69, 0.83)}
        {@const gathering = ease(phase, 0.1, 0.25)}
        {@const turn =
          step === 17
            ? (Math.sin(tau * part(p, 0.12, 0.25)) +
                Math.sin(tau * part(p, 0.55, 0.69))) *
              0.12
            : 0}
        {@const onSpoonX = 228 + (s.px - 234) * 0.29}
        {@const onSpoonY = 109 + (s.py - 111) * 0.27}
        <g
          transform="translate({mix(
            mix(s.px, onSpoonX, gathering),
            mix(101 + (s.px - 234) * 0.3, s.plateX, release),
            carry,
          ) +
            (111 - s.py) * turn * 1.7} {mix(
            mix(s.py, onSpoonY, gathering),
            mix(120 + (s.py - 111) * 0.3, s.plateY, release),
            carry,
          ) -
            34 * Math.sin(carry * Math.PI) +
            (s.px - 234) * turn * 0.15}) rotate({s.a}) scale({mix(
            0.62,
            0.85,
            carry,
          )})"
        >
          {@render chunk(s.kind, s.i, 1)}
        </g>
      {/each}
    {/each}
    {#if cooking}
      {@const lap = stir * tau * 1.5}
      {#if p < 0.41}<g transform="translate(-18 -8)">{@render feeder(load)}</g
        >{/if}
      {#each batches[batch] as s (s)}
        {@const drift = Math.sin(lap) * Math.sin(Math.PI * stir)}
        {@const panX = s.x + (s.y - 126) * drift * 0.85}
        {@const panY = s.y - (s.x - 85) * drift * 0.12}
        {@const start = 0.765 + s.i * 0.009}
        {@const slide = ease(p, start - 0.045, start)}
        {@const fall = part(p, start, start + 0.11)}
        {@const dx = (panX - 150) * (1 - slide)}
        {@const dy = (panY - 128) * (1 - slide)}
        {@const rad = (angle * Math.PI) / 180}
        {@const x =
          fall === 0
            ? rimX + dx * Math.cos(rad) - dy * Math.sin(rad)
            : mix(213, s.px, fall)}
        {@const y =
          fall === 0
            ? rimY + dx * Math.sin(rad) + dy * Math.cos(rad)
            : mix(80, s.py, fall * fall)}
        {#if p < 0.4}
          <g transform="translate(-18 -8)"
            ><g
              transform={transfer(
                load,
                s.i,
                count,
                s.x + 18,
                s.y + 8,
                s.a,
                0.8,
              )}>{@render chunk(s.kind, s.i)}</g
            ></g
          >
        {:else}
          <g
            transform="translate({x} {y}) rotate({s.a +
              angle * (1 - fall)}) scale({mix(0.8, 0.62, fall)})"
            >{@render chunk(s.kind, s.i, ease(p, 0.4, 0.66))}</g
          >
        {/if}
      {/each}
      {#if p < 0.17}
        <g transform="translate(86 127) scale(.78) translate(-159 -120)"
          >{@render oilBottle(part(p, 0, 0.17) * 0.301)}</g
        >
      {/if}
      {#if stir > 0 && stir < 1}
        {@const dip = ease(stir, 0, 0.15) - ease(stir, 0.85, 1)}
        <WoodenSpoon
          x={86 + 29 * Math.cos(lap)}
          y={128 + 8 * Math.sin(lap) - 65 * (1 - dip)}
          angle={33 + 9 * Math.sin(lap)}
        />
        <g opacity={dip}>{@render steam(90, 105, stir)}</g>
      {/if}
    {:else if step === 16}
      {@const add = part(p, 0, 0.61)}
      {#if add < 1}<g transform="translate(61 -9)">{@render feeder(add)}</g
        >{/if}
      {#each batches[4] as s (s)}
        <g transform="translate(61 -9)"
          ><g
            transform={transfer(
              add,
              s.i,
              count,
              s.px - 61,
              s.py + 9,
              s.a,
              0.62,
            )}>{@render chunk("tomato", s.i)}</g
          ></g
        >
      {/each}
      {@render season(part(p, 0.54, 1))}
    {:else if step === 17}
      {@render season(1)}
      {#each [0, 1, 2, 3, 4, 5] as i (i)}
        {@const size =
          (0.3 + (0.7 * (1 - Math.cos(p * 32 + i * 2))) / 2) *
          ease(p, 0, 0.1) *
          (1 - 0.6 * ease(p, 0.2, 0.4))}
        <ellipse
          cx={206 + i * 10}
          cy={112 + 3 * Math.sin(i)}
          rx={4.5 * size}
          ry={2.2 * size}
          fill="none"
          stroke="#e1b580"
          stroke-width="1.2"
        />
      {/each}
      {@const lid =
        1 - ease(p, 0.24, 0.39) + ease(p, 0.43, 0.54) - ease(p, 0.7, 0.82)}
      {@const dip =
        ease(p, 0.07, 0.12) -
        ease(p, 0.24, 0.28) +
        (ease(p, 0.5, 0.56) - ease(p, 0.68, 0.72))}
      {#if dip > 0}<WoodenSpoon
          x={235 +
            22 * Math.sin(tau * (part(p, 0.12, 0.25) + part(p, 0.55, 0.69)))}
          y={113 - 52 * (1 - dip)}
          angle={26}
        />{/if}
      <g transform="translate(234 114) scale(.53 .47) translate(-146 -120)"
        >{@render cover(lid, ease(p, 0.24, 0.49))}</g
      >
      <g opacity={ease(p, 0.04, 0.22) * 0.85}>{@render steam(227, 87, p)}</g>
    {/if}
  {/if}
</g>
