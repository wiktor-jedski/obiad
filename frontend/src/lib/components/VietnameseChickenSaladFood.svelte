<svelte:options namespace="svg" />

<script module lang="ts">
  import NoodleNest from "./NoodleNest.svelte";
  import { bowl } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { zest } from "./ChilliPrawnLinguineFood.svelte";
  import { chilli } from "./SesameCucumberSaladFood.svelte";
  import { mint } from "./PotatoSaladFood.svelte";
  import { halfMoon } from "./ThaiRiceNoodleSaladFood.svelte";
  import { radishSlice } from "./RadishAndCucumberSlices.svelte";
  import { shred } from "./ChickenSaladWithMushroomsAndBaconFood.svelte";
  export {
    dressing,
    aromatics,
    ribbon,
    kernel,
    ingredient,
    noodles,
    toppings,
    crumbs,
    grain,
    zestBits,
    chilliBits,
  };
  const zestBits = sites(18),
    chilliBits = sites(16);
  type Kind = "carrot" | "cucumber" | "radish" | "onion" | "chicken" | "mint";
  function pieces(kind: Kind, count: number, offset: number) {
    const c = Math.cos(offset),
      s = Math.sin(offset);
    return sites(count).map((b) => ({
      ...b,
      kind,
      key: kind + b.i,
      x: b.x * c - b.y * s,
      y: b.x * s + b.y * c,
    }));
  }
  const toppings = [
    ...pieces("cucumber", 7, 1.3),
    ...pieces("carrot", 8, 3.8),
    ...pieces("onion", 11, 0.6),
    ...pieces("chicken", 19, 2.4),
    ...pieces("radish", 11, 4.7),
    ...pieces("mint", 8, 1.9),
  ].sort((a, b) => a.y - b.y);
  export type Topping = (typeof toppings)[number];
  const crumbs = sites(33);
</script>

{#snippet noodles(coat = 0)}
  <g class="rice-noodles"
    ><NoodleNest />
    {#if coat > 0}<g opacity={coat * 0.45}><NoodleNest dressed /></g>{/if}
  </g>
{/snippet}

<!-- The same large bowl receives the zest, juice, seasonings and noodles. -->
{#snippet dressing(juice: number, dark: number, oil: number, whisk: number)}
  <g transform="translate(161 132) scale(1.43 1.03)"
    >{@render bowl()}
    {#if juice > 0}
      {@const extent = Math.sqrt(juice) * (0.55 + 0.16 * dark + 0.24 * oil)}
      <ellipse
        rx={63 * extent}
        ry={13.6 * extent}
        fill={`hsl(${65 - 34 * dark} ${48 + 10 * oil}% ${72 - 33 * dark}%)`}
        stroke="#ad935a"
        stroke-width=".8"
      />
      {#if oil > 0}<g
          opacity={oil * (1 - 0.83 * whisk)}
          fill="#d5ae4d"
          stroke="#e9c66c"
          stroke-width=".65"
          ><ellipse cx="27" cy="-2" rx="9" ry="2.5" /><ellipse
            cx="15"
            cy="1.7"
            rx="4.8"
            ry="1.45"
          /></g
        >{/if}
      <path
        d="M-23 -3q6 -2.4 14 -2.5m18 10q8 .3 15 -2"
        fill="none"
        stroke="#f1e2a2"
        stroke-width="1.35"
        opacity={juice * 0.7}
      />
    {/if}
  </g>
{/snippet}

{#snippet ribbon(green: boolean, length: number, height: number, i: number)}
  <g transform="scale({length / 82} {height / 8})" stroke-width="1">
    <path
      d="M0 1 Q10 -9 24 -4 Q37 2 50 -4 Q62 -10 73 -6 L82 -4 L79 1 Q66 -5 54 1 Q38 9 23 3 Q12 -2 1 7Z"
      fill={green
        ? i % 2
          ? "#c3d88c"
          : "#d5e5a5"
        : i % 2
          ? "#f8ae55"
          : "#f8bc6d"}
      stroke={green ? "#7b9d5a" : "#c37a3c"}
    />
    <path
      d="M2 5Q13 -3 24 1Q36 6 50 0T75 -3"
      fill="none"
      stroke={green ? "#83aa64" : "#e99543"}
      stroke-width="1.5"
    />
    <path
      d="M53 -3Q65 -10 74 -5L80 -3"
      fill="none"
      stroke={green ? "#edf0bf" : "#ffce87"}
      stroke-width="1.4"
    />
  </g>
{/snippet}

{#snippet kernel(toast: number)}
  <path
    d="M-10 -.8C-10 -5 -5 -7 -1.5 -4.8Q1 -3.4 3.4 -4.5C9.4 -6.5 13 -.2 8.3 4Q5.5 6.3 1.5 4.7Q-.8 4 -3.5 5.3C-7.5 7 -11 3.5 -10 -.8Z"
    fill={`hsl(${43 - 11 * toast} 70% ${82 - 22 * toast}%)`}
    stroke="#9f7047"
    stroke-width="1.3"
  />
  <path
    d="M-8 .5q2.5 -3 6 -1.2t7 .5l2 -1.3"
    fill="none"
    stroke={toast > 0.6 ? "#b97d40" : "#d7b989"}
    stroke-width="1.3"
  />
  <path
    d="M-7 -2.7l2.4 -1m7.8 7.3 2 -1.1"
    stroke="#8f5a37"
    stroke-width="1.5"
    opacity={0.75 * toast}
  />
{/snippet}

{#snippet grain(i: number)}
  <path
    d={i % 3 === 0
      ? "M-3.8 -1.6l3 -2 3.3 1.4L2.5 2l-4.8 .5Z"
      : i % 3 === 1
        ? "M-3 .5l1.5 -3.8 4.1 1L4 .7.5 3Z"
        : "M-3.7 -1l2.5 -1.7L3.2 -.8l.5 2.3 -5.4 1Z"}
    fill={i % 3 ? "#edc586" : "#dba765"}
    stroke="#9c7248"
    stroke-width=".85"
  />
  <path d="m-1.6 -1.2 2.4 -.45" stroke="#ffe2a9" stroke-width="1" />
{/snippet}

{#snippet ingredient(b: Topping, coat: number)}
  {#if b.kind === "carrot" || b.kind === "cucumber"}<g
      transform="translate(-21 0)"
      >{@render ribbon(b.kind === "cucumber", 42, 6, b.i)}</g
    >
  {:else if b.kind === "chicken"}<g transform="scale(.73)"
      >{@render shred(0.23 * coat)}</g
    >
  {:else if b.kind === "mint"}<g transform="scale(.63)">{@render mint()}</g>
  {:else if b.kind === "radish"}<g transform="scale(.71 .48)"
      >{@render radishSlice()}</g
    >
  {:else}<g transform="scale(.91 .78)">{@render halfMoon()}</g>{/if}
  {#if coat > 0 && b.i % 3 === 0}<path
      d="M-4 -1.4q2 -1.1 4.5 -1"
      fill="none"
      stroke="#fff0c1"
      stroke-width="1.35"
      opacity={0.85 * coat}
    />{/if}
{/snippet}

{#snippet aromatics(scatter: number, whisk: number)}
  {#each zestBits as b (b.i)}<g
      transform="translate({161 + b.x * (17 + 47 * scatter)} {132 +
        b.y * (4 + 6 * scatter)}) rotate({b.angle + 50 * whisk}) scale(.83)"
      >{@render zest(b.i)}</g
    >{/each}
  {#if whisk > 0}{#each chilliBits as b (b.i)}<g
        transform="translate({161 + b.y * 65} {132 -
          b.x * 9}) rotate({b.angle})">{@render chilli(b.i)}</g
      >{/each}{/if}
{/snippet}

<style>
  .rice-noodles :global(path:nth-child(odd)) {
    stroke-width: 3.5;
  }
  .rice-noodles :global(path:nth-child(even)) {
    stroke-width: 2.2;
  }
  .rice-noodles > :global(g:first-child path:nth-child(odd)) {
    stroke: #b7ad92;
  }
  .rice-noodles > :global(g:first-child path:nth-child(even)) {
    stroke: #fff6db;
  }
</style>
