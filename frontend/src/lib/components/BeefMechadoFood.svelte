<svelte:options namespace="svg" />

<script module lang="ts">
  import { pot, bay, bubbles } from "./OssobucoFood.svelte";
  import { cube } from "./BeefStewFood.svelte";
  import { round } from "./ChickenGratinFood.svelte";
  import { crescent } from "./BakedWhiteSausageWithOnionAndApplesFood.svelte";
  import { garlicMash } from "./PaprikaCreamPorkStewFood.svelte";
  import { steam } from "./PierogiFood.svelte";
  import { transfer } from "./PotatoSaladFood.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";

  export {
    base,
    aromatics,
    braise,
    seasonings,
    potatoes,
    potatoRound,
    rind,
    vapour,
    ripple,
  };
  // In back-to-front order. The largest cube, at the front, takes the probe.
  export const beef = [
    [119, 82],
    [153, 80],
    [189, 82],
    [211, 89],
    [133, 93],
    [169, 92],
    [99, 96],
    [200, 100],
    [146, 103],
    [174, 105],
  ];
  export const roots = [
    [139, 82],
    [174, 82],
    [101, 90],
    [200, 90],
    [151, 95],
    [115, 101],
    [185, 103],
  ];
  export const leaves = [
    [124, 90, -18],
    [189, 96, 23],
  ];
  export const sizeOf = (i: number) =>
    i === 9 ? 0.92 : 0.66 + (i % 3) * 0.035;
  export const surfaceY = (level: number) => 101 - 8 * level;
  export const beefY = (i: number, level: number) =>
    beef[i][1] + 3 * (1 - level);
  export const sauceColor = (deep: number, soy: number) =>
    `hsl(${10 + deep * 4} ${65 - deep * 10 - soy * 6}% ${45 - 9 * deep - 6 * soy}%)`;
  const onion = [
    [110, 83],
    [146, 84],
    [170, 78],
    [198, 84],
    [214, 92],
    [134, 92],
    [166, 89],
    [191, 96],
    [100, 95],
    [120, 101],
    [147, 105],
    [178, 102],
    [207, 101],
  ];
  const cloves = [
    [124, 86],
    [179, 97],
    [156, 90],
  ];
  const specks = Array.from({ length: 22 }, (_, i) => [
    160 + 69 * Math.sqrt((i + 0.5) / 22) * Math.cos(i * 2.4),
    93 + 14 * Math.sqrt((i + 0.5) / 22) * Math.sin(i * 2.4),
  ]);
</script>

{#snippet base(oil: number, tomato = 0, level = 0, deep = 0, soy = 0)}
  {@const y = surfaceY(level)}
  {@render pot("#866e53")}
  {#if oil > 0}
    <g
      transform="translate(157 94) scale({Math.sqrt(oil)} {Math.sqrt(oil)})"
      opacity={1 - tomato}
    >
      <path
        d="M-78 0Q-71 -12 -40 -13Q-18 -14 -3 -12Q27 -19 53 -12Q79 -10 83 -1Q85 8 55 11Q28 11 8 15Q-11 17 -38 12Q-77 12 -78 0Z"
        fill="#d5ae49"
        stroke="#ad883b"
        stroke-width="1.3"
      />
      <path
        d="M-58 -5q13 -6 33 -5m42 19q21 0 34 -4"
        stroke="#ffe49a"
        fill="none"
        stroke-width="2"
      />
    </g>
  {/if}
  {#if tomato > 0}
    <g
      transform="translate({mix(130, 160, tomato)} {y}) scale({Math.sqrt(
        tomato,
      )})"
    >
      <ellipse
        rx={76 + 18 * level}
        ry={13.5 + 9.5 * level}
        fill={sauceColor(deep, soy)}
        stroke="#794633"
        stroke-width="1.25"
      />
      <path
        d="M-59 2q6 -3 13 -2m61 -8q9 1 17 -1m-28 18q10 2 17 0"
        fill="none"
        stroke="#e98d55"
        opacity=".85"
        stroke-width="1.8"
      />
    </g>
  {/if}
{/snippet}

{#snippet aromatics(t: number, soft: number, swirl = 0, submerged = 0)}
  <g opacity={1 - 0.75 * submerged}>
    {#each onion as xy, i (xy)}
      <g
        transform={transfer(
          t,
          i,
          onion.length,
          xy[0] + 6 * Math.sin(swirl) * Math.cos(i),
          xy[1] + 3 * Math.sin(swirl) * Math.sin(i),
          ((i * 37) % 94) - 47,
          0.77,
        )}><g transform="scale(1 .72)">{@render crescent(soft)}</g></g
      >
    {/each}
    {#each cloves as xy, i (xy)}
      <g
        transform={transfer(
          t,
          i * 4 + 1,
          onion.length,
          xy[0] - 4 * Math.sin(swirl),
          xy[1] + 2 * Math.sin(swirl),
          i * 34,
          0.53,
        )}>{@render garlicMash()}</g
      >
    {/each}
  </g>
{/snippet}

{#snippet braise(
  tomato: number,
  level: number,
  deep: number,
  soy = 0,
  swirl = 0,
  omitA = -1,
  omitB = -1,
)}
  {@render base(1, tomato, level, deep, soy)}
  {@render aromatics(1, 1, swirl, tomato)}
  {#each beef as xy, i (xy)}
    {#if i !== omitA && i !== omitB}
      <g
        transform="translate({xy[0] + 3 * Math.sin(swirl) * Math.cos(i)} {beefY(
          i,
          level,
        ) +
          1.5 * Math.sin(swirl) * Math.sin(i)}) rotate({((i % 3) - 1) *
          8}) scale({sizeOf(i)})"
      >
        {@render cube(0.8 + 0.2 * deep, level * tomato * 0.8)}
        {#if tomato > 0}<path
            d="M-14 -1Q-9 2 -2 3L4 3L15 -4L14 {10 - 6 * level}L3 {15 -
              6 * level}L-13 {11 - 6 * level}Z"
            stroke="none"
            fill={sauceColor(deep, soy)}
            opacity={tomato * (0.24 + 0.4 * level)}
          />{/if}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet rind()}
  <ellipse rx="34" ry="34" fill="none" stroke="#a98130" stroke-width="8" />
  <ellipse rx="34" ry="34" fill="none" stroke="#f3c53f" stroke-width="5.6" />
  <ellipse rx="31.5" ry="31.5" fill="none" stroke="#fff0ad" stroke-width="2" />
{/snippet}

{#snippet seasonings(t: number, swirl = 0, pepper = 1, showLeaves = true)}
  <g
    transform={transfer(
      t,
      0,
      3,
      155 - 6 * Math.sin(swirl),
      96 + 2 * Math.sin(swirl),
      -11,
      0.33,
    )}><g transform="scale(1 .53)">{@render rind()}</g></g
  >
  {#if showLeaves}
    {#each leaves as xy, i (xy)}<g
        transform={transfer(
          t,
          i + 1,
          3,
          xy[0] + 5 * Math.sin(swirl),
          xy[1] - 2 * Math.sin(swirl),
          xy[2] + 7 * Math.sin(swirl),
          0.86,
        )}>{@render bay()}</g
      >{/each}
  {/if}
  {#each specks as xy, i (xy)}
    {#if pepper > (i + 0.1) / specks.length}<ellipse
        cx={xy[0]}
        cy={xy[1]}
        rx="1.15"
        ry=".82"
        fill="#45362d"
        stroke="none"
      />{/if}
  {/each}
{/snippet}

{#snippet potatoRound(cook: number)}
  {@render round()}
  <ellipse
    cy="-2"
    rx="17"
    ry="7.6"
    fill="#c5833d"
    stroke="none"
    opacity={0.54 * cook}
  />
  {#if cook > 0}<path
      d="M-14 3Q-6 7 3 6Q12 6 16 2"
      stroke="#a65931"
      stroke-width="2"
      fill="none"
      opacity={cook}
    />{/if}
{/snippet}

{#snippet potatoes(t: number, cook: number, omitA = -1, omitB = -1)}
  {#each roots as xy, i (xy)}
    {#if i !== omitA && i !== omitB}
      <g
        transform={transfer(
          t,
          i,
          roots.length,
          xy[0],
          xy[1] + 3 * cook,
          ((i * 19) % 66) - 33,
          0.63 + (i % 3) * 0.045,
        )}>{@render potatoRound(cook)}</g
      >
    {/if}
  {/each}
{/snippet}

{#snippet vapour(p: number, strength = 1)}<g
    transform="translate(157 73) scale(1.35 .94)"
    >{@render steam(p, strength)}</g
  >{/snippet}
{#snippet ripple(p: number, level: number, intensity: number)}{@render bubbles(
    p,
    160,
    surfaceY(level),
    78,
    16,
    intensity,
  )}{/snippet}
