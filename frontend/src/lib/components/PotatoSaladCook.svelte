<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  import { burner } from "./RisottoPot.svelte";
  import { ease, mix, part, sieve, spoon } from "./ZucchiniKitchen.svelte";
  import {
    dishTilt,
    feeder,
    potatoes,
    retreat,
    steam,
    transfer,
    whole,
  } from "./PotatoSaladFood.svelte";
  let { step, progress }: { step: number; progress: number } = $props();
  const heat = $derived(ease(progress, 0.05, 0.52));
  const lift = $derived(ease(progress, 0.54, 0.73));
  const test = $derived(ease(progress, 0.75, 0.93));
  const sampleX = $derived(195 + 9 * lift);
  const sampleY = $derived(115 - 44 * lift);
</script>

{#if step === 1 || step === 2}
  <g transform="translate(160 171)"
    >{@render burner(step === 2 && progress > 0.06)}</g
  >
  <SoupVessel fill="#99c3ca" />
  {#if step === 1}{@render feeder(progress)}{/if}
  {#each potatoes as p, i (p)}
    {#if step === 1 || i < 3}
      <g
        transform={step === 1
          ? transfer(progress, i, 4, 160 + p[0], 112 + p[1], p[2], 0.7)
          : `translate(${160 + p[0]} ${112 + p[1]}) rotate(${p[2]}) scale(.70)`}
        >{@render whole()}</g
      >
    {/if}
  {/each}
  {#if step === 2}
    {@const enter = ease(progress, 0.43, 0.57)}
    <g
      transform="translate({sampleX + 41 * (1 - enter)} {sampleY +
        7 -
        48 * (1 - enter)}) scale(.78)"
      opacity={enter}>{@render spoon()}</g
    >
    <g opacity={ease(progress, 0.61, 0.73)}>
      <ChefKnife
        transform="translate({sampleX + 40 - 52 * test} {sampleY -
          32 +
          44 * test}) rotate(-54) scale(.62) translate(48 22)"
      />
    </g>
    <g transform="translate({sampleX} {sampleY}) rotate(-17) scale(.7)"
      >{@render whole()}</g
    >
  {/if}
  <!-- Looking through the surface: the potatoes that stay in the water remain visible. -->
  <ellipse
    cx="160"
    cy="112"
    rx="60"
    ry="15"
    fill="#b5dee0"
    opacity=".26"
    stroke="none"
  />
  <path
    d="M106 113 q6 5 15 4 M170 124 q11 0 18 -2"
    fill="none"
    stroke="#d9ece4"
    stroke-width="2"
  />
  {#if step === 2}
    <g transform="translate(61 54)" opacity={heat}>
      <circle r="17" fill="#435255" stroke="#e1cf9f" />
      <path
        d="M0 -12 V0 l8 3"
        fill="none"
        stroke="#f6dec0"
        transform="rotate({240 * ease(progress, 0.23, 0.69)})"
      />
      <text
        y="36"
        text-anchor="middle"
        fill="#f3e5c4"
        stroke="none"
        font-family="system-ui,sans-serif"
        font-size="13">~20 min</text
      >
    </g>
    <g opacity={heat} stroke="#f0f3db" stroke-width="1.7" fill="none">
      {#each [114, 133, 150, 170, 186, 202] as x, i (x)}
        {@const b = (progress * 4 + i * 0.41) % 1}
        <ellipse
          cx={x}
          cy={111 + (i % 3) * 3 - b * 6}
          rx={2 + b * 3}
          ry={1 + b * 1.6}
          opacity={Math.sin(Math.PI * b)}
        />
      {/each}
    </g>
    <g opacity={heat}>{@render steam(progress, 155, 91)}</g>
  {/if}
{:else}
  {@const t = progress}
  {@const tilt = dishTilt(t)}
  {@const flow = ease(t, 0.17, 0.29) - ease(t, 0.66, 0.82)}
  <path
    d="M71 169 h38 q6 15 21 15 h92 q13 0 23 -15 h24"
    fill="none"
    stroke="#819ca1"
    stroke-width="3"
  />
  <g transform="translate(180 121) scale(1.05)">{@render sieve()}</g>
  {#if flow > 0}
    <path
      d="M125 67 Q148 76 157 119"
      stroke="#80b9c9"
      stroke-width={9 * flow}
      fill="none"
    />
    <path
      d="M125 67 Q148 79 156 117"
      stroke="#d1e8e4"
      stroke-width={3 * flow}
      fill="none"
    />
  {/if}
  <g
    transform="translate({125 - 174 * retreat(t)} {67 -
      20 * retreat(t)}) rotate({tilt}) scale(.70) translate(-223 -112)"
  >
    <SoupVessel fill={t < 0.75 ? "#94bdc8" : "#927966"} />
  </g>
  {#each potatoes as p, i (p)}
    <g transform={transfer(t, i, 4, 180 + p[0], 118 + p[1], p[2], 0.74)}
      >{@render whole()}</g
    >
  {/each}
  <g
    opacity={ease(t, 0.24, 0.31) - ease(t, 0.78, 0.97)}
    fill="#a4cdd4"
    stroke="none"
  >
    {#each [-27, -15, -2, 14, 25] as x, i (x)}
      {@const fall = (t * 4 + 0.3 * i) % 1}
      <ellipse
        cx={180 + x}
        cy={mix(155, 180, fall)}
        rx="1.7"
        ry="3.4"
        opacity={Math.sin(Math.PI * fall)}
      />
    {/each}
  </g>
  <g opacity={part(t, 0.4, 0.9)}>{@render steam(t, 178, 101)}</g>
{/if}
