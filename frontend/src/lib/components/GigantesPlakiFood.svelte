<svelte:options namespace="svg" />

<script module lang="ts">
  import { bean, beans } from "./EasyWhiteBeanSoupFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { herbs } from "./BlackBeanMeatStewFeijoadaFood.svelte";
  import { dish } from "./PorkChopsInMustardCreamSauceFood.svelte";
  import { onionDie } from "./ZucchiniKitchen.svelte";
  import { bite } from "./StuffedPepperFood.svelte";
  export {
    beans,
    gigante,
    tomatoChunk,
    sauce,
    tomatoJuice,
    sauceFlecks,
    casserole,
    beanLayer,
    flecks,
    alliums,
    seasoningBit,
  };
  export const tomatoes = sites(16);
  export const garnish = sites(23);
  const dice = sites(44);
  const bits = sites(39);
  export const red = "#bc5036";
</script>

{#snippet gigante(i: number, plump = 1, coated = 0, baked = 0)}
  <g transform="scale(1.13 .90)">
    {@render bean(i, plump)}
    {#if coated > 0}
      <g opacity={coated}>
        <path
          d="M-7 1C-9 -2 -6 -6 -2 -6Q3 -7 7 -3Q9 0 6 3Q4 6 1 4Q-1 1 -3 3Q-6 5 -7 1Z"
          fill={`hsl(${34 - 6 * baked} 75% ${77 - 10 * baked - (i % 4)}%)`}
          stroke="#ab6742"
          stroke-width="1.05"
        />
        <path
          d="M-6 1q2 1 3-.8q1.8-2 4-.8"
          stroke="#b17750"
          fill="none"
          stroke-width="1.05"
        /><path
          d="M.4 -4q3-.5 4.7 1"
          stroke="#f9dbaf"
          fill="none"
          stroke-width="1.25"
        />
      </g>
    {/if}
  </g>
{/snippet}

{#snippet tomatoChunk(i: number, soft: number)}
  <g
    transform="rotate({(i * 43) % 360}) scale({1 - 0.13 * soft} {1 -
      0.38 * soft})"
  >
    <path
      d={i % 2
        ? "M-8 -3Q-6 -9 -1 -8L9 -2Q10 1 6 7L-5 5Z"
        : "M-9 -1L-4 -8Q3 -6 9 -3L7 5L-1 8Q-7 6 -9 -1Z"}
      fill={`hsl(${14 - 5 * soft} 69% ${61 - 8 * soft}%)`}
      stroke="#a84e37"
      stroke-width="1.1"
    />
    <path d="M-5 -3Q-2 -5 1 -3T6 -1Q3 3 -2 2Z" fill="#db6343" stroke="none" />
    <path
      d="m-2 -2 1.5 .4m3 1 1.3 .4"
      stroke="#ffd398"
      fill="none"
      stroke-width="1.25"
    />
  </g>
{/snippet}

{#snippet alliums(angle = 0, tinted = 0)}
  {#each dice as d (d.i)}
    <g
      transform="translate({78 *
        (d.x * Math.cos(angle) - d.y * Math.sin(angle))} {23 *
        (d.y * Math.cos(angle) + d.x * Math.sin(angle))}) rotate({d.angle +
        angle * 38}) scale(.78)"
      opacity={0.85 - 0.4 * tinted}
    >
      {#if d.i % 3 === 0}{@render bite(
          "garlic",
        )}{:else}{@render onionDie()}{/if}
    </g>
  {/each}
{/snippet}

{#snippet seasoningBit(kind: number, i: number)}
  {#if kind === 3}<g transform="scale(.86)">{@render herbs(i)}</g>
  {:else if kind === 1}<path
      d="M-2 .4q-.7 -2.6 1.8 -3L2 -.8Q1 1.3 -.5 1.4Z"
      fill={i % 2 ? "#787b49" : "#86905b"}
      stroke="#646a43"
      stroke-width=".5"
    />
  {:else if kind === 2}<path
      d="m-1.6 -.7 2.4 -.8 .8 1.9 -2 .9Z"
      fill="#975737"
      stroke="none"
    />
  {:else}<path
      d="m-1.7 .3 1.5 -1.9 1.7 1 -.4 1.7 -2 .2Z"
      fill="#fff6d8"
      stroke="#c6a988"
      stroke-width=".5"
    />{/if}
{/snippet}

<!-- All of the cooking surfaces use the skillet's 92 x 28 liquid ellipse as their local unit. -->
{#snippet tomatoJuice(baked = 0)}
  <ellipse rx="91" ry="28" fill={baked ? "#9b442f" : red} stroke="none" />
  <ellipse
    cy={1.7 * baked}
    rx={91 - 4 * baked}
    ry={28 - 3 * baked}
    fill={`hsl(${14 - 4 * baked} 59% ${50 - 9 * baked}%)`}
    stroke="none"
  />
{/snippet}
{#snippet sauce(baked = 0, angle = 0)}
  {@render tomatoJuice(baked)}
  {#each tomatoes as d (d.i)}
    <g
      transform="translate({77 *
        (d.x * Math.cos(angle) - d.y * Math.sin(angle))} {21 *
        (d.y * Math.cos(angle) +
          d.x * Math.sin(angle))}) rotate({d.angle}) scale(.85)"
      >{@render tomatoChunk(d.i, 1)}</g
    >
  {/each}
  {@render sauceFlecks(baked)}
{/snippet}
{#snippet sauceFlecks(baked = 0)}
  {#each bits as d (d.i)}
    <g
      transform="translate({85 * d.x} {23 * d.y}) rotate({d.angle}) scale(.68)"
    >
      {#if d.i % 4 === 0}{@render onionDie()}{:else}{@render seasoningBit(
          d.i % 3 === 0 ? 1 : 3,
          d.i,
        )}{/if}
    </g>
  {/each}
  <path
    d="M-79 -5q8 -5 17 -6m9 29q9 3 19 3m51 -40q12 .5 20 4m15 26q6 -1 11 -4"
    fill="none"
    stroke={baked ? "#d67c52" : "#f18e62"}
    stroke-width={1.8 - 0.5 * baked}
  />
{/snippet}

{#snippet beanLayer(baked: number)}
  {#each beans as b (b.i)}<g
      transform="translate({81 * b.x} {21 * b.y}) rotate({b.angle})"
      >{@render gigante(b.i, 1, 1, baked)}</g
    >{/each}
{/snippet}
{#snippet flecks()}
  {#each garnish as d (d.i)}<g
      transform="translate({80 * d.x} {22 * d.y}) rotate({d.angle})"
      >{@render herbs(d.i)}</g
    >{/each}
{/snippet}
{#snippet casserole(baked: number, garnished = false)}
  <g transform="translate(-160 -123)">{@render dish()}</g>
  <g transform="scale(1.25 1.04)"
    >{@render sauce(baked)}{@render beanLayer(
      baked,
    )}{#if garnished}{@render flecks()}{/if}</g
  >
{/snippet}
