<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import { board, bowl, part, ease, mix } from "./ZucchiniKitchen.svelte";
  import { feeder, transfer, ring } from "./PotatoSaladFood.svelte";
  import { eggs, greens, crumb } from "./FavaFood.svelte";
  import { eggContents, shells } from "./CrackedEgg.svelte";
  import { salt } from "./RatatouilleFood.svelte";
  import { fork } from "./CarbonaraFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const sites = [
    [-35, -2],
    [-12, -7],
    [12, -1],
    [34, 1],
  ];
  const cutSites = [92, 102, 114, 128, 143, 158, 174, 191, 207, 219];
  const fetaEdges = [121, 135, 150, 165, 180, 193];
  const cuts = $derived(
    part(p, 0.035, 0.965) *
      (step === 4 ? cutSites.length : fetaEdges.length - 1),
  );
  const n = $derived(
    Math.min(
      (step === 4 ? cutSites.length : fetaEdges.length - 1) - 1,
      Math.floor(cuts),
    ),
  );
  const phase = $derived(cuts - n);
  const done = $derived(n + Number(phase >= 0.5));
  const down = $derived(ease(phase, 0.04, 0.5) - ease(phase, 0.55, 0.87));
  const advance = $derived(ease(phase, 0.86, 1));
</script>

{#if step === 4}
  {@render board()}
  {#if done < cutSites.length}
    {@const left = done === 0 ? 68 : cutSites[done - 1]}
    <clipPath id="{id}-greens"
      ><rect x={left} y="90" width={229 - left} height="65" /></clipPath
    >
    <g clip-path="url(#{id}-greens)">
      {#each [0, 1, 2] as i (i)}
        <g transform="translate(0 {i * 9}) rotate({(i - 1) * 3} 156 123)">
          <path
            d="M77 113 q-3 -7 6 -9 q11 0 16 3 l32 2 38 -3 50 -11 -4 5 -46 15 -38 2 -30 -1 q-20 6 -24 -3Z"
            fill="#8eb568"
            stroke="#587647"
            stroke-width="1.5"
          />
          <path
            d="M77 113 q-3 -7 6 -9 q10 0 16 3 l28 2 -1 7 -25 0 q-20 6 -24 -3Z"
            fill="#e2e4bb"
            stroke="#a4b58a"
            stroke-width="1.2"
          />
          <path
            d="M147 111 q33 -2 79 -16 q-8 9 -34 17 l-35 6Z"
            fill="#548e52"
            stroke="#527946"
            stroke-width="1.4"
          />
        </g>
      {/each}
    </g>
  {/if}
  {#each cutSites as x, i (x)}
    {#if done > i}
      {@const split = ease(cuts - i, 0.5, 0.92)}
      {#each [0, 1, 2] as j (j)}
        <g
          transform="translate({x - 6 - (3 + j) * split} {112 +
            j * 10 +
            (j - 1) * 3 * split +
            Math.sin(i) * 4}) rotate({i * 21 + j * 19}) scale({i < 3
            ? 1.1
            : 0.88})">{@render ring(i < 3 ? 0 : 1 + (j % 2))}</g
        >
      {/each}
    {/if}
  {/each}
  {#if p < 0.986}<ChefKnife
      transform="translate({mix(
        cutSites[n],
        cutSites[Math.min(cutSites.length - 1, n + 1)],
        advance,
      )} {91 + 31 * down}) rotate(-76) scale(.93) translate(-7 0)"
    />{/if}
{:else if step === 5 || step === 6}
  <g transform="translate(158 129) scale(1.05 .52)">{@render bowl()}</g>
  {#if step === 5}
    {@const whisk = ease(p, 0.58, 0.68) - ease(p, 0.91, 0.995)}
    {@const turn = part(p, 0.64, 0.93) * Math.PI * 5}
    {@const blended = ease(p, 0.65, 0.92)}
    <g transform="translate(158 127) scale(.73 .46)"
      >{@render eggs(blended, 0, 0)}</g
    >
    {#each sites as point, i (point)}
      {@const at = 0.004 + i * 0.103}
      {@const t = part(p, at, at + 0.18)}
      {@const drop = ease(t, 0.32, 0.78)}
      {#if (t > 0 && t < 1) || (i === 0 && p === 0)}
        <g
          transform="translate({158 +
            point[0]} 64) scale(.62) translate(-179 -58)">{@render shells(t)}</g
        >
      {/if}
      {#if drop > 0 && blended < 1}
        <g
          transform="translate({158 +
            point[0] +
            8 * Math.sin(turn) * whisk} {mix(
            64,
            126 + point[1],
            drop * drop,
          )}) scale({(0.56 + 0.1 * drop) * (1 - blended)} {(0.84 -
            0.22 * drop) *
            (1 - blended)})">{@render eggContents()}</g
        >
      {/if}
    {/each}
    {#each [false, true] as dark, i (dark)}
      {@const t = part(p, 0.43 + i * 0.08, 0.55 + i * 0.08)}
      {#if t > 0 && t < 1}
        {@render salt(115 + i * 83, 66, t, dark)}
        {#each [0, 1, 2, 3] as j (j)}
          {@const fall = part(t, j * 0.11, 0.57 + j * 0.11)}
          {#if fall > 0 && fall < 1}<circle
              cx={mix(115 + i * 83, 143 + i * 20 + j * 3, fall)}
              cy={66 + 59 * fall * fall}
              r="1.4"
              fill={dark ? "#554438" : "#f9f4d7"}
              stroke="none"
            />{/if}
        {/each}
      {/if}
    {/each}
    {#if whisk > 0}<g
        transform="translate({159 + 28 * Math.sin(turn)} {126 +
          5 * Math.cos(turn) -
          63 * (1 - whisk)}) rotate({23 + 11 * Math.sin(turn)})"
        ><BalloonWhisk /></g
      >{/if}
  {:else}
    {@const load = part(p, 0, 0.49)}
    {@const stir = part(p, 0.46, 0.94)}
    {@const turn = stir * Math.PI * 4}
    <g transform="translate(158 127) scale(.73 .46)">{@render eggs(1, 0, 0)}</g>
    {#if load < 1}<g transform="translate(-5 0)">{@render feeder(load)}</g>{/if}
    {#each greens as s (s)}
      {@const x = 158 + s.x * 0.7 + s.y * 0.27 * Math.sin(turn)}
      {@const y = 126 + s.y * 0.43 - s.x * 0.08 * Math.sin(turn)}
      <g transform="translate(-5 0)"
        ><g transform={transfer(load, s.i, greens.length, x + 5, y, s.a, 0.64)}
          >{@render ring(s.i)}</g
        ></g
      >
    {/each}
    {#if stir > 0 && stir < 1}
      {@const dip = ease(stir, 0, 0.16) - ease(stir, 0.85, 1)}
      <WoodenSpoon
        x={158 + 28 * Math.sin(turn)}
        y={126 + 5 * Math.cos(turn) - 65 * (1 - dip)}
        angle={27}
      />
    {/if}
  {/if}
{:else}
  {@render board()}
  {#if done < fetaEdges.length - 1}
    <clipPath id="{id}-cheese"
      ><rect
        x={done === 0 ? 104 : fetaEdges[done]}
        y="88"
        width="110"
        height="58"
      /></clipPath
    >
    <g clip-path="url(#{id}-cheese)">
      <path d="M111 111 L138 97 L201 103 L190 136 L119 140Z" fill="#ded9bf" />
      <path d="M111 111 L139 98 L201 103 L178 120Z" fill="#fbf5df" />
      <path d="M178 120 L190 136 L119 140 L111 111Z" fill="#ede8d3" />
      <g fill="#d5c9ad" stroke="none"
        ><ellipse cx="127" cy="122" rx="2.5" ry="1.6" /><ellipse
          cx="162"
          cy="130"
          rx="2.8"
          ry="2"
        /><ellipse cx="181" cy="109" rx="2" ry="1.2" /></g
      >
    </g>
  {/if}
  {#each fetaEdges.slice(1) as x, i (x)}
    {#if done > i}
      {@const push = ease(cuts - i, 0.5, 0.93)}
      {#each [0, 1, 2, 3, 4] as j (j)}
        <g
          transform="translate({x -
            5 -
            (8 + (j % 3) * 5) * push +
            Math.sin(i + j) * 4} {114 + 2 * j + j * 5 * push}) rotate({j * 23 +
            push * 20}) scale({1 + Math.sin(i + j) * 0.25})"
          >{@render crumb(i + j)}</g
        >
      {/each}
    {/if}
  {/each}
  {#if p < 0.98}<g
      transform="translate({mix(
        fetaEdges[n + 1] - 5,
        fetaEdges[Math.min(fetaEdges.length - 1, n + 2)] - 5,
        advance,
      )} {78 + 39 * down}) scale(1.03)">{@render fork()}</g
    >{/if}
{/if}
