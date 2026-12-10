<svelte:options namespace="svg" />

<script module lang="ts">
  import { bowl } from "./ZucchiniKitchen.svelte";
  import { metalTray } from "./WarmRoastAsparagusSaladFood.svelte";
  import { towelSheet } from "./ChickenKaraageFood.svelte";
  import { ring } from "./PotatoSaladFood.svelte";
  import { onionBit } from "./RadishPieFood.svelte";
  import { chilli } from "./SesameCucumberSaladFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  export {
    strip,
    cucumberDie,
    dipBit,
    dip,
    garnish,
    pepperBits,
    flour,
    salt,
    tray,
    saltDish,
  };
  export const pieces = [0, 1, 2, 3, 4, 5];
  export const flecks = sites(35);
  export const vegetables = sites(38);
  const crumbs = [
    [-18, -1],
    [-13, -2],
    [-8, -2],
    [-4, 1],
    [1, 1],
    [6, 2],
    [13, 1],
    [18, -2],
  ];
</script>

<!-- The flat strip bends back on itself as it fries; the crust follows its two edges. -->
{#snippet strip(i: number, coat = 0, gold = 0)}
  {@const curl = gold * (i % 2 ? 7 : 10)}
  {@const shape = `M-25 ${-2 - curl} Q-25 ${-6 - curl} -21 ${-7 - curl} Q-16 ${-3 - curl * 0.42} -10 -3 Q-5 -4 0 -2 Q8 2 15 -2 Q20 -4 22 ${-8 - curl * 0.55} Q26 ${-9 - curl * 0.5} 26 ${-5 - curl * 0.52} Q24 3 18 5 Q9 10 0 7 Q-5 5 -11 5 Q-19 6 -25 ${-2 - curl}Z`}
  <path d={shape} fill="#eee3e1" stroke="#9b8289" stroke-width="1.65" />
  <path
    d="M-20 -3q8 6 15 3m7 4q10 3 16 -2"
    fill="none"
    stroke="#fff6f1"
    stroke-width="1.65"
  />
  {#if coat > 0}<g opacity={coat}>
      <path
        d={shape}
        fill={"hsl(" +
          (43 - 12 * gold) +
          " " +
          (32 + 45 * gold) +
          "% " +
          (92 - 36 * gold) +
          "%)"}
        stroke={"hsl(" + (38 - 10 * gold) + " 37% " + (69 - 33 * gold) + "%)"}
        stroke-width="1.9"
      />
      {#each crumbs as spot, k (spot)}
        {@const y =
          spot[1] +
          (k < 2 ? -curl * (2 - k) * 0.2 : k === 7 ? -curl * 0.14 : 0)}
        <path
          d="m-1.6 .8 1.4 -1.6 2 .55"
          transform="translate({spot[0]} {y}) rotate({((i + k) % 3) * 21 - 20})"
          fill="none"
          stroke={k % 3 === 0
            ? k % 2
              ? "#504638"
              : "#9a5839"
            : k % 3 === 1
              ? "#fff1c8"
              : "#d7b87e"}
          stroke-width={k % 3 === 0 ? 1.5 : 1.9}
        />
      {/each}
      {#if gold > 0}<path
          opacity={gold}
          d="M-16 1l2.2 1.8 2.6 -.8m7 2.2 2.3 -.5 3.2 1.7m9.2 -.3 2 -1.2m6.8 -4 2 -2"
          stroke="#aa652e"
          stroke-width="1.3"
          fill="none"
        />{/if}
    </g>{/if}
{/snippet}
{#snippet cucumberDie(i: number)}
  <path
    d="M-4.1 -1.8 -.8 -4.1 3.8 -2.9 4.1 1.7 .9 4.1 -3.8 2.6Z"
    fill="#d3e6ab"
    stroke="#7c9a63"
    stroke-width=".8"
  />
  <path
    d="M-4.1 -1.8 .5 -.6 3.8 -2.9 .9 0 .9 4.1 -3.8 2.6Z"
    fill={i % 3 ? "#a6cb83" : "#648e57"}
    stroke="none"
  />
{/snippet}
{#snippet dipBit(i: number)}
  {#if i % 5 < 2}{@render cucumberDie(i)}{:else if i % 5 < 4}<g
      transform="scale(.72)">{@render onionBit()}</g
    >{:else}<g transform="scale(1.19)">{@render chilli(i)}</g>{/if}
{/snippet}
{#snippet dip()}
  {@render bowl()}<ellipse
    rx="63"
    ry="13.4"
    fill="#d7b67c"
    stroke="#b59b6d"
    stroke-width="1.1"
  />
  {#each vegetables as s (s.i)}<g
      transform="translate({57 * s.x} {10 * s.y}) rotate({s.angle}) scale(.79)"
      >{@render dipBit(s.i)}</g
    >{/each}
  <path
    d="M-46 -5q4 -2 9 -2m47 17q8 .3 14 -1.4"
    fill="none"
    stroke="#ffebbe"
    stroke-width="1.4"
  />
{/snippet}
{#snippet garnish(i: number, scallion: boolean)}
  {#if scallion}{@render ring(i)}{:else}
    <path
      d="M-7 1 Q-7 -4 -1 -4.3 Q5 -5 7 -1.7 Q8 2.6 2 4.3 Q-5 6 -7 1Z M-3.6 .5 Q-3.5 2.5 1.6 1.8 Q5 .9 4 -.6 Q3 -2.7 -.2 -1.9 Q-2.6 -2.1 -3.6 .5Z"
      fill-rule="evenodd"
      fill="#78a34e"
      stroke="#446e3e"
      stroke-width=".95"
    />
    <path
      d="m-.6 -2 1.8 1.8 2.6 .2"
      stroke="#dedba6"
      stroke-width="1.2"
      fill="none"
    />
  {/if}
{/snippet}
{#snippet pepperBits(i: number)}
  <path
    d="m-2.6 .2 1.1 -2.3 2.6 .55 -.3 1.8 -1.9 .8Z m4 -1 .8 -.9 1.3 .8 -.9 1Z"
    fill={i % 2 ? "#97523d" : "#4a403a"}
    stroke={i % 2 ? "#81442f" : "#392f29"}
    stroke-width=".45"
  />
{/snippet}
{#snippet flour(seasoned = 1)}
  <path
    d="M-63 2 Q-62 -5 -50 -7 Q-39 -15 -25 -13 Q-12 -21 0 -17 Q13 -20 27 -12 Q44 -14 50 -6 Q64 -4 63 2 Q58 11 34 11 Q6 16 -22 12 Q-56 12 -63 2Z"
    fill="#f1e8cf"
    stroke="#cabb9d"
    stroke-width="1.3"
  />
  <path
    d="M-49 -4q9 -5 16 -4m19 -5q8 -3 13 -2 M14 5q13 .2 20 -3"
    fill="none"
    stroke="#fffae7"
    stroke-width="2.5"
  />
  {#if seasoned > 0}<g opacity={seasoned}
      >{#each flecks as f (f.i)}<g
          transform="translate({57 * f.x} {-1 +
            11 * f.y -
            4 * (1 - f.x * f.x - f.y * f.y)}) rotate({f.angle}) scale(.54)"
          >{@render pepperBits(f.i)}</g
        >{/each}</g
    >{/if}
{/snippet}
{#snippet salt(i: number)}<path
    transform="rotate({i * 31})"
    d="m-2.2 -.2 1.3 -2 2.8 .6 .1 1.9 -2.6 1.3Z"
    fill="#fff9e6"
    stroke="#afa68c"
    stroke-width=".55"
  />{/snippet}
{#snippet saltDish()}
  <g transform="scale(.38 .43)"
    >{@render bowl()}<ellipse rx="59" ry="13" fill="#f7edce" stroke="#c9bea0" />
    {#each flecks as f (f.i)}<g
        transform="translate({50 * f.x} {9 * f.y}) scale(1.65)"
        >{@render salt(f.i)}</g
      >{/each}
  </g>
{/snippet}
{#snippet tray(sheet1: number, sheet2: number, wet = 0)}
  <g transform="translate(-160 -115)">{@render metalTray()}</g>
  {#if sheet1 >= 0}<g transform="scale(1.09 1.26)"
      >{@render towelSheet(0, sheet1, wet)}</g
    >{/if}
  {#if sheet2 >= 0}<g transform="scale(1.09 1.26)"
      >{@render towelSheet(1, sheet2, wet)}</g
    >{/if}
{/snippet}
