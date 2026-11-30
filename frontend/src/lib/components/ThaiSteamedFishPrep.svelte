<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import BoxGrater from "./BoxGrater.svelte";
  import { board, part, mix, ease } from "./ZucchiniKitchen.svelte";
  import { garlic } from "./FalafelPitaFood.svelte";
  import {
    lime,
    pakDefs,
    pakQuarter,
    aromatic,
  } from "./ThaiSteamedFishFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const foods = [
    { cx: 84, left: -24, right: 24 },
    { cx: 154, left: -16, right: 15 },
    { cx: 221, left: -28, right: 28 },
  ];
  const four = [0, 1, 2, 3];
  const heads = [79, 157, 235];
  const curls = Array.from({ length: 18 }, (_, i) => ({
    i,
    x: 134 + ((i * 17) % 43),
    y: 153 + ((i * 11) % 9),
  }));
</script>

{#snippet aromaticBody(k: number)}
  {#if k === 0}
    <path
      d="M-23 0 Q-25 -9 -16 -12 L-8 -10 L-9 -16 Q-9 -24 0 -21 Q7 -19 6 -10 L12 -8 Q20 -13 23 -4 Q27 5 17 9 L8 9 Q4 17 -4 13 L-9 9 Q-20 12 -23 0Z"
      fill="#ebc37e"
      stroke="#9b763e"
    />
    <path
      d="M-17 -4 l6 -2 M-4 -14 l1 5 M10 3 l7 -3"
      fill="none"
      stroke="#d5a25c"
    />
  {:else if k === 1}{@render garlic()}
  {:else}
    <path
      d="M-27 4 Q-14 -1 -9 -8 Q2 -19 20 -15 Q28 -12 26 -6 Q23 2 7 3 Q-8 12 -27 4Z"
      fill="#db5441"
      stroke="#963e36"
    />
    <path
      d="M-17 4 Q-2 0 4 -8 Q13 -14 22 -11"
      fill="none"
      stroke="#f3a476"
      stroke-width="3"
    />
  {/if}
{/snippet}

{@render board()}
{#if step === 1}
  {@const t = part(p, 0.02, 0.94) * 12}
  {@const k = Math.min(11, Math.floor(t))}
  {@const food = foods[Math.floor(k / 4)]}
  {@const beat = t - k}
  {@const down = ease(beat, 0.12, 0.48) - ease(beat, 0.56, 0.89)}
  {#each foods as f, i (f.cx)}
    {@const count = Math.min(4, Math.max(0, Math.floor(t - i * 4 + 0.51)))}
    <g transform="translate({f.cx} 126)">
      {#if count < 4}
        <clipPath id="{id}-remain-{i}"
          ><rect
            x={mix(f.left, f.right, count / 4)}
            y="-32"
            width="64"
            height="59"
          /></clipPath
        >
        <g clip-path="url(#{id}-remain-{i})">{@render aromaticBody(i)}</g>
      {/if}
      {#each four as n (n)}
        {#if n < count}
          {@const split = ease(t - i * 4 - n, 0.49, 0.82)}
          {#each [-1, 0, 1, 2] as j (j)}
            <g
              transform="translate({mix(f.left, f.right, (n + 0.5) / 4) +
                ((j % 2) - 1) * 3 * split} {-6 +
                (j * 4.4 + (n % 2) * 2) * split}) rotate({j * 35})"
              >{@render aromatic(i)}</g
            >
          {/each}
        {/if}
      {/each}
    </g>
  {/each}
  {#if p < 0.98}<ChefKnife
      transform={`translate(${food.cx + mix(food.left, food.right, Math.min(0.94, ((k % 4) + 1) / 4)) + 4} ${119 - 30 * (1 - down) - 55 * ease(p, 0.93, 0.98)}) rotate(-92) scale(.8)`}
    />{/if}
{:else if step === 2}
  {@render pakDefs(id)}
  {@const t = part(p, 0.02, 0.94) * 9}
  {@const k = Math.min(8, Math.floor(t))}
  {@const beat = t - k}
  {#each heads as x, i (x)}
    {@const local = t - i * 3}
    {@const middle = ease(local, 0.49, 0.88)}
    {@const left = ease(local, 1.49, 1.88)}
    {@const right = ease(local, 2.49, 2.88)}
    {#each four as n (n)}
      <g
        transform="translate({x +
          (n < 2 ? -4 : 4) * middle +
          [-5 * left, 2 * left, -2 * right, 5 * right][n]} 126)"
        >{@render pakQuarter(id, n)}</g
      >
    {/each}
  {/each}
  {#if p < 0.98}<ChefKnife
      transform={`translate(${heads[Math.floor(k / 3)] + [0, -14, 14][k % 3] + 5} ${109 - 31 * (1 - ease(beat, 0.08, 0.49) + ease(beat, 0.6, 0.92)) - 50 * ease(p, 0.93, 0.98)}) rotate(-90) scale(1.13)`}
    />{/if}
{:else}
  {@const rub = part(p, 0.13, 0.81) * 3}
  {@const down = (1 - Math.cos(2 * Math.PI * rub)) / 2}
  {@const out = ease(p, 0.82, 1)}
  <BoxGrater />
  {#each curls as curl (curl.i)}
    {@const release = 0.18 + 0.6 * (curl.i / 18)}
    {@const fall = part(p, release, release + 0.09)}
    {#if p > release}<g
        transform="translate({mix(158, curl.x, fall)} {mix(
          106 + (curl.i % 4) * 6,
          curl.y,
          fall,
        )}) rotate({curl.i * 31})">{@render aromatic(3)}</g
      >{/if}
  {/each}
  <g
    transform="translate({mix(
      113 + 51 * ease(p, 0, 0.13) - 12 * down,
      91,
      out,
    )} {mix(66 + 53 * down, 135, out)}) rotate({-36 + 12 * down}) scale(.83)"
    >{@render lime(ease(p, 0.17, 0.81))}</g
  >
{/if}
