<svelte:options namespace="svg" />

<script module lang="ts">
  import { burner } from "./CarbonaraFood.svelte";
  import { pot } from "./OssobucoFood.svelte";
  import { cube, coin } from "./BeefStewFood.svelte";
  import { potatoCube } from "./PaprikaCreamPorkStewFood.svelte";
  import { thyme } from "./DuckBreastWithCherrySauceFood.svelte";
  import { onionDie } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { steam } from "./PierogiFood.svelte";

  export {
    vessel,
    beef,
    crust,
    allium,
    surface,
    herbs,
    vegetable,
    sprig,
    bubbling,
    vapour,
    braised,
    soup,
  };
  // Everything in the pot uses its centre as origin, including the ladle and fork pickups.
  export const meats = [
    [-58, -6],
    [-29, -9],
    [2, -10],
    [34, -8],
    [61, -2],
    [-61, 5],
    [-31, 7],
    [0, 9],
    [30, 7],
    [55, 6],
  ];
  export const roots = [
    [-44, -5],
    [18, -9],
    [-14, 5],
    [45, 3],
    [-37, 9],
    [71, 2],
    [-13, -11],
    [13, 4],
    [-72, -2],
    [42, -9],
    [14, 12],
    [-49, 1],
  ];
  export const sprigs = [
    [-36, -5, -11],
    [28, -5, 9],
    [-13, 6, 6],
    [41, 7, -14],
  ];
  export const onions = sites(34);
  export const crusts = sites(13);
  const boils = sites(17);
  export const finishedColor = "#a55a32";
</script>

{#snippet vessel(heat: number)}
  {@render burner(0, 86, heat)}<g transform="translate(-160 -93)"
    >{@render pot("#886d51")}</g
  >
{/snippet}

{#snippet beef(browned: number, flour = 0, depth = 0)}
  {@render cube(browned, depth)}
  {#if flour > 0}<g opacity={flour} stroke="none">
      <path
        d="M-14 -4 l11 -7 5 .3 12 3.8 1 3 -12 7 -5 -.2 -11 -3Z"
        fill="#efe4c9"
        fill-opacity=".87"
      />
      <path
        d="M-13 0 l12 4 4 .3 10 -6 v9 l-10 7 -15 -3Z"
        fill="#e2d3b2"
        fill-opacity=".83"
      />
      <path
        d="M-11 -4 l3 -2 1.5 1 -3 2Z M1 -7 l3 -1.5 3 1 -3 1.5Z M5 5 l2 -2 3 -.5 -2 2.5Z M-8 5 l4 1 -1 1 -3 -.5Z"
        fill="#fff8e4"
      />
    </g>{/if}
{/snippet}

{#snippet crust(i: number, loose: number)}
  <path
    d="M-4 -.6 l2.5 -1.9 2.8 .8 2.9 -.4 1.6 2 -3.4 1.6 -4.8 .1Z"
    fill="#613824"
    stroke="none"
    opacity={1 - 0.58 * loose}
    transform="rotate({i * 33}) scale({1 - 0.52 * loose})"
  />
{/snippet}

{#snippet allium(i: number, soft: number)}
  {#if i % 5}
    <g transform="scale({0.82 - 0.14 * soft} {0.8 - 0.24 * soft})"
      >{@render onionDie()}<path
        d="M-3 -2 l3 -1 3 2 -1 2 -3 1 -2 -1Z"
        fill="#c39c5d"
        opacity={soft * 0.77}
        stroke="none"
      /></g
    >
  {:else}
    <path
      d="M-4 1 q-.9 -2.7 1.4 -3 q1 -2 3 -.8 q3 -1.3 4 1 q2 2 -1 3.5 q-5 1 -7.4 -.7Z"
      fill={soft > 0.5 ? "#d8b27b" : "#f0dfab"}
      stroke="#b59b6d"
      stroke-width=".8"
    /><path d="m-1 -.8 1.7 -.6" stroke="#fae9ba" stroke-width="1" />
  {/if}
{/snippet}

{#snippet surface(
  stock: number,
  pumpkin: number,
  stirred: number,
  rich: number,
)}
  {#if stock > 0}
    <g transform="scale({Math.sqrt(stock)})">
      <ellipse
        rx={90 + 3 * pumpkin - 2 * rich}
        ry={20 + 2 * pumpkin - 1.6 * rich}
        fill="#9c6846"
        stroke="#ad7951"
        stroke-width="1.3"
      />
      <ellipse
        rx="91"
        ry="21.4"
        fill={finishedColor}
        opacity={Math.min(1, pumpkin * (0.45 + 0.55 * stirred))}
        stroke="none"
      />
      {#if pumpkin > 0}
        <g
          transform="translate({31 * (1 - pumpkin)} 0) scale({Math.sqrt(
            pumpkin,
          )})"
          opacity={1 - 0.87 * stirred}
        >
          <path
            d="M-75 0 Q-74 -9 -52 -11 Q-32 -19 -11 -13 Q13 -20 36 -14 Q56 -15 72 -8 Q89 -1 67 5 Q64 12 38 12 Q12 19 -9 14 Q-34 18 -53 10 Q-75 9 -75 0Z"
            fill="#df8338"
            stroke="#be702f"
            stroke-width="1.2"
          />
          <path
            d="M-59 0 Q-48 -8 -29 -5 T10 -6 Q36 -12 55 -4 M-37 6 Q-25 8 -9 4 T20 5 M32 7 q13 1 22 -3"
            fill="none"
            stroke="#f3ad60"
            stroke-width="2"
          />
        </g>
      {/if}
      <path
        d="M-82 2 q7 5 15 3 m14 -16 q9 -2 19 -1 m78 17 q13 0 18 -4 m-83 11 11 .2"
        fill="none"
        stroke="#d99862"
        stroke-width="1.8"
      />
      <ellipse
        rx="89"
        ry="20"
        fill="#804122"
        opacity={rich * 0.23}
        stroke="none"
      />
    </g>
  {/if}
{/snippet}

{#snippet vegetable(i: number, cooked: number)}
  <g transform="rotate({((i % 3) - 1) * 15}) scale(.69 .6)">
    {#if i < 6}{@render potatoCube(cooked)}{:else}{@render coin()}{/if}
  </g>
{/snippet}

{#snippet sprig(wilt: number)}
  <g transform="scale(1 {1 - 0.23 * wilt})" stroke-linecap="round">
    <path
      d="M-19 1 Q-8 2 3 -1 L18 -3"
      stroke={wilt > 0.5 ? "#746145" : "#657945"}
      stroke-width="1.6"
      fill="none"
    />
    {#each [-10, -3, 4, 11] as x, i (x)}
      <g
        transform="translate({x} {-i * 0.75}) rotate({i % 2
          ? 10
          : -17}) scale(.72)">{@render thyme()}</g
      >
      <g transform="translate({x + 1} {1.5 - i * 0.75}) rotate(55) scale(.53)"
        >{@render thyme()}</g
      >
    {/each}
  </g>
{/snippet}
{#snippet herbs(wilt: number)}
  {#each sprigs as s (s)}<g transform="translate({s[0]} {s[1]}) rotate({s[2]})"
      >{@render sprig(wilt)}</g
    >{/each}
{/snippet}

{#snippet bubbling(t: number, heat: number)}
  {#each boils as b (b.i)}
    {@const f = (t * 4 + b.i * 0.31) % 1}
    {@const strength = Math.max(0, Math.min(1, heat * 2 - (b.i % 4) * 0.26))}
    {#if strength > 0}
      <g
        transform="translate({b.x * 85} {b.y * 17})"
        opacity={strength * Math.sin(Math.PI * f)}
      >
        <ellipse
          rx={(1 + f * (2 + 3.1 * heat)) * strength}
          ry={(1 + f * (0.6 + 1.6 * heat)) * strength}
          fill={f < 0.53 ? "#c98651" : "none"}
          stroke="#f0be84"
          stroke-width={0.9 + heat * 0.7}
        />
      </g>
    {/if}
  {/each}
{/snippet}
{#snippet vapour(t: number, strength: number)}
  <g transform="translate(0 -14) scale(.95)">{@render steam(t, strength)}</g>
{/snippet}

{#snippet braised(i: number, depth: number, drift = 0)}
  <g
    transform="translate({meats[i][0] + 2 * drift * Math.cos(i)} {meats[i][1] +
      drift * Math.sin(i)}) rotate({((i % 3) - 1) * 11}) scale(.79 .64)"
  >
    <svg x="-16" y="-13" width="32" height={32 - 18 * depth} overflow="hidden"
      ><g transform="translate(16 13)">{@render beef(1, 0, depth * 0.7)}</g
      ></svg
    >
    {#if depth > 0.6}<path
        d="M-12 {19 - 18 * depth} q6 2 13 .4 t10 -.7"
        fill="none"
        stroke="#dc985f"
        stroke-width="1.7"
        opacity={depth}
      />{/if}
  </g>
{/snippet}

{#snippet soup(
  heat: number,
  stirred: number,
  rich: number,
  drift = 0,
  served = 0,
)}
  {@render vessel(heat)}
  {@render surface(1, 1, stirred, rich)}
  {#each onions as s (s.i)}
    <g
      transform="translate({78 * s.x} {16 *
        s.y}) rotate({s.angle}) scale(.65 .5)"
      opacity=".68">{@render allium(s.i, 1)}</g
    >
    {#if stirred > 0 && s.i % 2}<ellipse
        cx={-81 * s.x}
        cy={s.y * 15}
        rx="1.35"
        ry=".82"
        fill="#53402c"
        stroke="none"
        opacity={stirred}
      />{/if}
  {/each}
  {#each meats as m, i (m)}
    {#if !(served >= 1 && i === 6) && !(served >= 2 && i === 3)}{@render braised(
        i,
        0.94 - 0.15 * rich,
        drift,
      )}{/if}
  {/each}
{/snippet}
