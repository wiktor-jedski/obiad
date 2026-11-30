<svelte:options namespace="svg" />

<script lang="ts">
  import RatatouilleCuts from "./RatatouilleCuts.svelte";
  import {
    board,
    part,
    mix,
    ease,
    bowl,
    sieve,
  } from "./ZucchiniKitchen.svelte";
  import {
    chunk,
    whole,
    towel,
    shower,
    salt,
    tomato,
    pepperInterior,
  } from "./RatatouilleFood.svelte";
  import OnionPrep from "./OnionPrep.svelte";
  import ChefKnife from "./ChefKnife.svelte";
  import { steam } from "./ChickenCouscousTools.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const pile = Array.from({ length: 16 }, (_, i) => ({
    x: 155 + ((i % 5) - 2) * 18 + Math.sin(i) * 4,
    y: 113 + Math.floor(i / 5) * 11,
    a: Math.sin(i * 2) * 22,
  }));
</script>

{#if step === 1}
  {@const wet = ease(p, 0.08, 0.28) - ease(p, 0.58, 0.85)}
  <path
    d="M52 80 Q54 74 64 74 H249 Q260 74 263 86 L281 154 Q284 167 270 171 H48 Q34 167 40 152Z"
    fill="#96afb1"
  />
  <path d="M57 83 H246 L262 153 H49Z" fill="#c9dcda" stroke="#839c9f" />
  {#each [0, 1, 2, 3, 4, 5] as i (i)}
    {@const x = 92 + (i % 3) * 66}
    {@const y = 103 + Math.floor(i / 3) * 36}
    <g transform="translate({x} {y}) scale(.7)">
      {@render whole(i === 0 ? "eggplant" : i < 3 ? "zucchini" : "pepper", i)}
      <path
        d="M-7 -7 q-5 7 -1 8 q6 1 1 -8Z M11 3 q-3 5 -1 6 q5 1 1 -6Z"
        fill="#9ad7de"
        stroke="#6698a2"
        stroke-width="1"
        opacity={wet}
      />
    </g>
  {/each}
  {#if p < 0.55}{@render shower(
      113 + 75 * Math.sin(part(p, 0.04, 0.5) * Math.PI),
      31,
      71,
      ease(p, 0.02, 0.1) - ease(p, 0.44, 0.53),
    )}{/if}
  {#if p > 0.48}
    {@const wipe = part(p, 0.5, 0.89)}
    <g
      transform="translate({mix(54, 235, wipe)} {88 +
        38 * Math.sin(wipe * Math.PI) -
        48 * ease(p, 0.85, 1)}) scale(.87)"
      opacity={ease(p, 0.48, 0.56) - ease(p, 0.88, 1)}>{@render towel(wipe)}</g
    >
  {/if}
{:else if step === 3 || step === 14}
  {@render board()}
  {#each pile as s, i (s)}
    <g transform="translate({s.x} {s.y}) rotate({s.a}) scale(1.05)">
      {@render chunk("eggplant")}
      {#if step === 14 || p > (i + 0.5) / 22}
        <circle
          cx="-2"
          cy="-4"
          r="1.1"
          fill="#fff9e0"
          stroke="none"
          opacity={step === 14 ? 1 - ease(p, 0.35, 0.72) : 1}
        />
      {/if}
      {#if step === 14}<ellipse
          cx="3"
          cy="-3"
          rx="2.4"
          ry="1.2"
          fill="#d3d9bd"
          stroke="none"
          opacity={1 - ease(p, 0.34, 0.65)}
        />{/if}
    </g>
  {/each}
  {#if step === 3}
    {@render salt(126 + 62 * p, 62, p)}
    {#each pile as s, i (s)}
      {@const fall = part(p, i / 22, i / 22 + 0.15)}
      {#if fall > 0 && fall < 1}<circle
          cx={mix(133 + 47 * p, s.x, fall)}
          cy={mix(65, s.y - 4, fall * fall)}
          r="1.5"
          fill="#fff8df"
          stroke="#a59a80"
          stroke-width=".6"
        />{/if}
    {/each}
  {:else}
    {@const press = ease(p, 0.04, 0.34) - ease(p, 0.66, 0.97)}
    <g
      transform="translate({151 + 76 * (1 - press)} {50 +
        75 * press}) rotate({-12 * (1 - press)})"
      opacity={1 - ease(p, 0.85, 1)}>{@render towel(ease(p, 0.35, 0.63))}</g
    >
  {/if}
{:else if step === 5}
  {@render board()}
  {#each [0, 1, 2] as i (i)}
    {@const t = part(p, i / 3, (i + 1) / 3)}
    {@const x = 85 + i * 75}
    {@const dy = ease(t, 0.33, 0.62)}
    {#if t < 0.33}
      <g transform="translate({x} 122) scale(.73)"
        >{@render whole("pepper", i)}</g
      >
    {:else}
      {#each [0, 1] as h (h)}
        <g transform="translate({x} {122 + (h - 0.5) * 39 * dy}) scale(.63)"
          >{@render pepperInterior(id, i, ease(t, 0.61, 0.94))}</g
        >
      {/each}
    {/if}
    {#if p >= i / 3 && p < (i + 1) / 3 && t < 0.52}
      <ChefKnife
        transform="translate({x - 9 + 17 * ease(t, 0.1, 0.33)} {94 +
          28 * (ease(t, 0.04, 0.33) - ease(t, 0.35, 0.52))}) scale(.69)"
      />
    {/if}
  {/each}
{:else if step === 7}
  <OnionPrep
    action={p < 0.42 ? "peel" : "dice"}
    progress={p < 0.42 ? part(p, 0, 0.42) : part(p, 0.42, 1)}
  />
{:else if step === 9}
  {@const drain = ease(p, 0.32, 0.49)}
  {@const peel = ease(p, 0.66, 0.94)}
  <g transform="translate(100 128) scale(.7)"
    >{@render bowl()}<ellipse
      rx="63"
      ry="12"
      fill="#b5cfd0"
      stroke="#a2b9b4"
    /></g
  >
  <g transform="translate(218 130) scale(.76)">{@render sieve()}</g>
  {#each [-1, 0, 1] as place, i (i)}
    {@const load = ease(p, 0.035 + i * 0.04, 0.17 + i * 0.035)}
    <g
      transform="translate({mix(
        100 + place * 19,
        218 + place * 18,
        drain,
      )} {mix(76, 124, load) -
        28 * Math.sin(drain * Math.PI) +
        (i === 1 ? -5 : 1)}) scale(.58)"
    >
      {@render tomato(peel > 0.44 ? 1 : 0)}
      <path
        d="M-25 -9 Q-18 -26 -4 -21 Q-15 -15 -16 -2 Q-13 12 0 20 Q-20 21 -25 6Z"
        fill="#c85742"
        stroke="#a24838"
        transform="translate({(6 + i * 7) * peel} {-34 *
          Math.sin(Math.PI * peel) +
          54 * peel}) rotate({48 * peel})"
      />
    </g>
  {/each}
  {#if p < 0.45}<g opacity={ease(p, 0, 0.12) - ease(p, 0.29, 0.45)}
      >{@render steam(98, 97, p)}</g
    >{/if}
  {#if p > 0.32 && p < 0.73}{@render shower(
      215,
      39,
      65,
      ease(p, 0.4, 0.49) - ease(p, 0.64, 0.73),
    )}{/if}
{:else}
  <RatatouilleCuts {step} progress={p} />
{/if}
