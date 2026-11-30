<svelte:options namespace="svg" />

<script lang="ts">
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import { bowl, ease, mix, part, spoon } from "./ZucchiniKitchen.svelte";
  import {
    dishTilt,
    feeder,
    garnish,
    garnishSites,
    half,
    halves,
    leaves,
    retreat,
    ring,
    rings,
    rocket,
    steam,
    transfer,
  } from "./PotatoSaladFood.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
  const t = $derived(progress);
  const coating = $derived(step === 7);
  const adding = $derived(step === 9);
  const fold = $derived(
    coating ? part(t, 0.49, 0.95) : adding ? part(t, 0.6, 0.97) : 1,
  );
  const pour = $derived(part(t, 0, 0.6));
  const sauce = $derived(part(t, 0, 0.44));
  const onion = $derived(part(t, 0.17, 0.49));
  const spoonX = $derived(224 - 130 * fold);
  const spoonY = $derived(125 - 12 * Math.sin(Math.PI * fold));
  const sample = $derived(ease(t, 0.22, 0.59));
  const sampleIn = $derived(ease(t, 0, 0.22));
  const biteX = $derived(170 - 35 * sample);
  const biteY = $derived(131 - 175 * sample);
  const sprinkle = $derived(ease(t, 0.6, 0.7) - ease(t, 0.86, 0.97));

  // Each half and leaf turns only when the serving spoon reaches its side of the bowl.
  function turn(x: number) {
    const start = Math.min(0.8, Math.max(0, (45 - x) / 132));
    return ease(fold, start, start + 0.19);
  }
</script>

{#snippet dressing()}
  {@const stir = part(t, 0.14, 0.87)}
  {@const phase = stir * Math.PI * 7}
  {@const blended = ease(stir, 0.05, 0.97)}
  {@const headX = 157 + 33 * Math.sin(phase)}
  {@const headY =
    122 -
    3 * Math.cos(phase) -
    41 * (1 - ease(t, 0, 0.17)) -
    20 * ease(t, 0.87, 1)}
  <g transform="translate(158 125) scale(1.05)">{@render bowl()}</g>
  <!-- Pooled oil and lemon juice, with a dollop of red harissa and the seasoning. -->
  <ellipse
    cx="158"
    cy="125"
    rx="65"
    ry="13.6"
    fill="#d9bd60"
    stroke="#af934e"
    stroke-width="1.1"
  />
  <path
    d="M104 126 q18 -10 39 -5 t33 0 q-11 12 -46 11 q-21 -1 -26 -6Z"
    fill="#f0d98a"
    stroke="none"
    opacity={1 - blended}
  />
  <g
    transform="translate({155 + Math.sin(phase) * 5} 120) scale({1 - blended})"
  >
    <path
      d="M-15 4 q-4 -5 3 -8 q0 -6 8 -4 q6 -5 10 1 q9 0 10 5 q4 7 -5 9 q-17 5 -26 -3Z"
      fill="#b84b2f"
      stroke="#91432c"
      stroke-width="1.5"
    />
  </g>
  <ellipse
    cx="158"
    cy="125"
    rx="65"
    ry="13.6"
    fill="#cf7437"
    opacity={blended}
    stroke="none"
  />
  {#each [121, 136, 149, 162, 183, 195] as x, i (x)}
    <circle
      cx={x + Math.sin(phase + i) * 5 * stir}
      cy={123 + (i % 3) * 3}
      r="1.15"
      fill={i % 2 ? "#694b36" : "#f6edd0"}
      stroke="none"
    />
  {/each}
  <g opacity={Math.sin(Math.PI * stir)} fill="none" stroke-width="2.5">
    <path d="M107 127 q14 5 35 0 t37 -1 q13 0 23 -4" stroke="#dfa048" />
    <path d="M114 121 q14 -5 40 -1 t32 0" stroke="#ba542c" />
  </g>
  <g transform="translate({headX} {headY}) rotate({20 + 13 * Math.sin(phase)})"
    ><BalloonWhisk /></g
  >
  {#if t > 0.89 && t < 0.99}<ellipse
      cx={headX}
      cy={headY + part(t, 0.89, 0.99) * 20}
      rx="2"
      ry="3"
      fill="#cb7135"
      stroke="none"
    />{/if}
{/snippet}

{#snippet plateLeaf(i: number)}
  {@const p = leaves[i]}
  {@const s = step === 8 ? 0 : turn(p[0])}
  {@const arc = Math.sin(s * Math.PI)}
  <g
    transform={step === 8
      ? transfer(t, i, leaves.length, 160 + p[0], 125 + p[1], p[2], 0.93)
      : `translate(${160 + p[0] + s * (i % 2 ? 7 : -6)} ${125 + p[1] - arc * 15 - s * (i % 2 ? 1 : 4)}) rotate(${p[2] + s * (i % 2 ? -21 : 24)}) scale(.93)`}
  >
    {@render rocket()}
  </g>
{/snippet}

{#snippet potato(i: number)}
  {@const p = halves[i]}
  {@const s = turn(p[0])}
  {@const arc = Math.sin(Math.PI * s)}
  {@const coat = coating
    ? Math.max(s, i === 1 || i === 4 ? 0.8 * ease(sauce, 0.22, 0.55) : 0)
    : 1}
  {@const pose =
    adding && t < 0.6
      ? transfer(
          pour,
          i,
          halves.length,
          166 + p[0],
          122 + p[1],
          p[2] - 22,
          0.99,
        )
      : `translate(${160 + p[0] + 6 * (1 - s)} ${122 + p[1] - 15 * arc}) rotate(${p[2] - 22 * (1 - s) + 16 * arc})`}
  <g transform={pose}
    ><g transform="translate(6 0)">{@render half(1, coat)}</g></g
  >
{/snippet}

{#snippet scallionRing(i: number)}
  {@const p = rings[i]}
  {@const s = turn(p[0])}
  {@const arc = Math.sin(s * Math.PI)}
  {#if coating}
    {@const drop = part(onion, 0.2 + 0.042 * i, 0.52 + 0.042 * i)}
    {@const prep = ease(onion, 0, 0.22)}
    {@const fromX = 240 - 23 * prep + ((i % 3) - 1) * 4 * (1 - drop)}
    {@const fromY = 61 + 9 * prep + ((i % 3) - 1) * 2}
    <g
      transform="translate({mix(
        fromX,
        mix(205 + p[0] * 0.15, 160 + p[0], s),
        drop,
      )} {mix(fromY, 119 + p[1] - arc * 14, drop * drop)}) rotate({p[2] +
        36 * arc})">{@render ring(i)}</g
    >
  {:else}
    <g
      transform={adding && t < 0.6
        ? transfer(pour, i, rings.length, 160 + p[0], 119 + p[1], p[2], 1)
        : `translate(${160 + p[0] - arc * 9} ${119 + p[1] - arc * 15}) rotate(${p[2] + 21 * arc})`}
      >{@render ring(i)}</g
    >
  {/if}
{/snippet}

{#snippet shaker(pepper: boolean)}
  <rect
    x="-8"
    y="-30"
    width="16"
    height="25"
    rx="4"
    fill={pepper ? "#755740" : "#eee7cb"}
    stroke="#5d574d"
    stroke-width="1.6"
  />
  <path
    d="M-8 -8 Q0 -11 8 -8 L8 -2 Q0 3 -8 -2Z"
    fill="#b7c8c6"
    stroke="#626c69"
    stroke-width="1.4"
  />
  <path d="M-4 -3 h1 m3 -1 h1 m3 -1 h1" stroke="#59625d" stroke-width="1.5" />
{/snippet}

{#if step === 3}
  {@render dressing()}
{:else}
  <g transform="translate(160 126) scale(1.34 1.18)">{@render bowl()}</g>
  {#if step === 8}{@render feeder(t)}{/if}
  {#if !coating}
    {#each leaves as leaf, i (leaf)}
      {#if step === 8 || i % 3 !== 1 || turn(leaf[0]) < 0.47}{@render plateLeaf(
          i,
        )}{/if}
    {/each}
  {/if}
  {#if adding}{@render feeder(pour)}{/if}
  {#if coating}
    {@const flow = ease(sauce, 0.18, 0.33) - ease(sauce, 0.64, 0.78)}
    {#if flow > 0}<path
        d="M125 66 q10 7 15 43"
        fill="none"
        stroke="#b8582c"
        stroke-width={6 * flow}
      />{/if}
    {@render feeder(sauce)}
    <g
      transform="translate({125 - 174 * retreat(sauce)} {67 -
        20 * retreat(sauce)}) rotate({dishTilt(
        sauce,
      )}) scale(.54) translate(-71 0)"
    >
      <ellipse
        cx={63 * ease(sauce, 0.18, 0.72)}
        rx={63 * (1 - ease(sauce, 0.18, 0.72))}
        ry={12 * (1 - ease(sauce, 0.18, 0.72))}
        fill="#c97135"
        stroke="none"
      />
    </g>
  {/if}
  {#if step !== 8}
    {#each halves as p, i (p)}
      {#if i < 4}{@render potato(i)}{/if}
    {/each}
    <!-- Scoop underneath, then bring the pieces up without crushing them. -->
    {#if coating || adding}
      {#if coating && t < 0.49}
        {@const prep = ease(onion, 0, 0.22)}
        {@const into = ease(onion, 0.8, 1)}
        <g
          transform="translate({mix(240 - 23 * prep, 224, into)} {mix(
            62 + 9 * prep,
            125,
            into,
          )}) rotate({-24 * prep * (1 - into)}) scale(.92)">{@render spoon()}</g
        >
      {:else}
        {@const into = adding ? ease(t, 0.47, 0.59) : 1}
        {@const out = ease(fold, 0.87, 1)}
        <g
          transform="translate({spoonX + 45 * (1 - into) - 21 * out} {spoonY -
            49 * (1 - into) -
            36 * out}) rotate({-11 + 16 * Math.sin(fold * Math.PI)}) scale(.98)"
          opacity={into * (1 - out)}>{@render spoon()}</g
        >
      {/if}
    {/if}
    {#each halves as p, i (p)}
      {#if i >= 4 && !(step === 12 && i === 6 && t >= 0.22)}{@render potato(
          i,
        )}{/if}
    {/each}
    {#each rings as p, i (p)}{@render scallionRing(i)}{/each}
    {#if !coating}
      {#each leaves as leaf, i (leaf)}
        {#if i % 3 === 1 && turn(leaf[0]) >= 0.47}{@render plateLeaf(i)}{/if}
      {/each}
    {/if}
  {/if}
  {#if coating}<g opacity=".8">{@render steam(t, 158, 92)}</g>{/if}
  {#if step === 11 || step === 12}
    {#if step === 11}{@render feeder(t)}{/if}
    {#each garnishSites as g (g.i)}
      <g
        transform={step === 11
          ? transfer(
              t,
              g.i,
              garnishSites.length,
              160 + g.x,
              118 + g.y,
              g.a,
              0.85,
            )
          : `translate(${160 + g.x} ${118 + g.y}) rotate(${g.a}) scale(.85)`}
        >{@render garnish(g.i)}</g
      >
    {/each}
  {/if}
  {#if step === 12}
    <g
      transform="translate({biteX + 53 * (1 - sampleIn)} {biteY -
        45 * (1 - sampleIn)}) rotate(-8)">{@render spoon()}</g
    >
    {#if t >= 0.22}
      <g transform="translate({biteX} {biteY - 5}) rotate(-72) translate(6 0)"
        >{@render half(1, 1)}</g
      >
    {/if}
    {#each [false, true] as pepper (pepper)}
      {@const x = pepper ? 221 : 200}
      {@const enter = ease(t, 0.56, 0.67) - ease(t, 0.89, 1)}
      <g
        transform="translate({x + 100 * (1 - enter)} {56 +
          3 * Math.sin(t * 90) * sprinkle -
          23 * (1 - enter)}) rotate({pepper ? 16 : -19})"
        >{@render shaker(pepper)}</g
      >
      {#each [0, 1, 2, 3, 4, 5] as i (i)}
        {@const begin = 0.66 + 0.032 * i + (pepper ? 0.009 : 0)}
        {@const fall = part(t, begin, begin + 0.16)}
        {#if fall > 0}<circle
            cx={mix(x, x - 38 + i * 5, fall)}
            cy={mix(56, 112 + (i % 3) * 4, fall * fall)}
            r="1.2"
            fill={pepper ? "#624935" : "#fff5d5"}
            stroke="none"
          />{/if}
      {/each}
    {/each}
  {/if}
{/if}
