<svelte:options namespace="svg" />

<script lang="ts">
  import { bean, skin, beans } from "./FavaFood.svelte";
  import { ease, part, mix, sieve } from "./ZucchiniKitchen.svelte";
  import { feeder, transfer } from "./PotatoSaladFood.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { burner, ripples } from "./CarbonaraFood.svelte";
  import { steam, cover } from "./ChickenCouscousTools.svelte";
  import { shower, salt } from "./RatatouilleFood.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const tip = $derived(
    step === 2 ? ease(p, 0.04, 0.22) - ease(p, 0.55, 0.72) : 0,
  );
  const rad = $derived(tip * 0.87);
  const lipX = $derived(171 + 41 * tip);
  const lipY = $derived(121 - 44 * tip);
</script>

{#if step <= 2}
  {@render burner(116, 166, step === 1 ? 0.74 : 0)}
  {#if step === 2}<g transform="translate(223 141) scale(.8)"
      >{@render sieve()}</g
    >{/if}
  <g
    transform="translate({lipX} {lipY}) rotate({(rad * 180) /
      Math.PI}) scale(.9) translate(-221 -112)"
  >
    <SoupVessel fill="#a3c6c7" />
    {#if step === 1}<g transform="translate(160 111)"
        >{@render ripples(p, 0.9)}</g
      >{/if}
  </g>
  {#if step === 1}
    {@const load = part(p, 0.12, 0.43)}
    {#if load < 1}<g transform="translate(-37 -5)">{@render feeder(load)}</g
      >{/if}
    {#each beans as s (s)}
      <g transform="translate(-37 -5)"
        ><g
          transform={transfer(
            load,
            s.i,
            beans.length,
            153 + s.x * 0.56,
            126 + s.y * 0.48,
            s.a,
            0.53,
          )}>{@render skin()}</g
        ></g
      >
    {/each}
    {@const season = part(p, 0, 0.2)}
    {#if season < 1}
      {@render salt(167, 63, season)}
      {#each [0, 1, 2, 3, 4, 5] as i (i)}
        {@const drop = part(season, i * 0.08, i * 0.08 + 0.37)}
        {#if drop > 0 && drop < 1}<circle
            cx={167 - (24 + i * 3) * drop}
            cy={63 + 58 * drop * drop}
            r="1.5"
            fill="#fff7de"
            stroke="none"
          />{/if}
      {/each}
    {/if}
    {@const lid = 1 - ease(p, 0.42, 0.55) + ease(p, 0.86, 0.98)}
    <g transform="translate(116 121) scale(.6 .48) translate(-146 -120)"
      >{@render cover(lid, ease(p, 0.55, 0.8))}</g
    >
    <g opacity={0.55 + 0.3 * ease(p, 0.48, 0.8)}>{@render steam(111, 95, p)}</g>
  {:else}
    {@const flow = ease(p, 0.15, 0.25) - ease(p, 0.52, 0.62)}
    {#if flow > 0}<path
        d="M{lipX} {lipY} Q{lipX + 4} {lipY + 10} 222 138"
        fill="none"
        stroke="#90bac3"
        stroke-width={5 * flow}
      />{/if}
    {#each beans as s (s)}
      {@const at = 0.24 + s.i * 0.018}
      {@const slide = ease(p, at - 0.14, at)}
      {@const fall = part(p, at, at + 0.13)}
      {@const dx = (-55 + s.x * 0.56) * (1 - slide)}
      {@const dy = s.y * 0.48 * (1 - slide)}
      {@const x = lipX + dx * Math.cos(rad) - dy * Math.sin(rad)}
      {@const y = lipY + dx * Math.sin(rad) + dy * Math.cos(rad)}
      <g
        transform="translate({mix(
          fall > 0 ? 212 : x,
          223 + s.x * 0.47,
          fall,
        )} {mix(
          fall > 0 ? 77 : y,
          138 + s.y * 0.35,
          fall * fall,
        )}) rotate({s.a}) scale(.53)">{@render skin()}</g
      >
    {/each}
    {#if p > 0.52}{@render shower(
        223,
        55,
        67,
        ease(p, 0.57, 0.67) - ease(p, 0.86, 0.97),
      )}{/if}
    {#each [-1, 0, 1] as i (i)}
      {@const wet = flow + ease(p, 0.57, 0.67) - ease(p, 0.86, 0.97)}
      <path
        d="M{223 + i * 13} 171 q0 6 -1 9"
        fill="none"
        stroke="#87b5c3"
        stroke-width="2"
        opacity={wet}
      />
    {/each}
  {/if}
{:else}
  <g transform="translate(223 141) scale(.8)">{@render sieve()}</g>
  <g transform="translate(88 138) scale(.68)">{@render plate()}</g>
  <g transform="translate(266 92) scale(.46)">{@render plate()}</g>
  {#each beans as s (s)}
    {@const t =
      s.i === 0
        ? part(p, 0, 0.49)
        : part(p, 0.45 + 0.033 * (s.i - 1), 0.63 + 0.032 * (s.i - 1))}
    {@const middleX = s.i === 0 ? 161 : 161 + s.x * 0.37}
    {@const middleY = s.i === 0 ? 79 : 85 + s.y * 0.26}
    {@const lift = ease(t, 0, 0.28)}
    {@const split = ease(t, 0.28, 0.62)}
    {@const lay = ease(t, 0.66, 0.97)}
    {@const startX = 223 + s.x * 0.47}
    {@const startY = 138 + s.y * 0.35}
    {@const size = mix(0.53, 1.22, lift)}
    {@const sx = mix(mix(startX, middleX, lift), 266 + s.x * 0.31, lay)}
    {@const sy = mix(mix(startY, middleY, lift), 91 + s.y * 0.25, lay)}
    <!-- The hull stays visible after the green seed has slid out. -->
    {#if split > 0}
      <g
        transform="translate({mix(
          middleX - 26 * split,
          88 + s.x * 0.5,
          lay,
        )} {mix(middleY + 4 * split, 137 + s.y * 0.34, lay)}) rotate({mix(
          2,
          s.a,
          lay,
        )}) scale({mix(1.05, 0.72, lay)})">{@render bean()}</g
      >
    {/if}
    <g
      transform="translate({sx} {sy}) rotate({mix(
        mix(s.a, 0, lift),
        s.a + 50,
        lay,
      )}) scale({mix(size, 0.52, lay)} {mix(
        size * (1 - 0.38 * split),
        0.36,
        lay,
      )})">{@render skin(split)}</g
    >
  {/each}
{/if}
