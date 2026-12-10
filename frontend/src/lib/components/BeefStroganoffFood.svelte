<svelte:options namespace="svg" />

<script module lang="ts">
  import { bowl, ease, mix } from "./ZucchiniKitchen.svelte";
  import { shaker } from "./TongsAndShaker.svelte";
  import { onion } from "./ChickenCouscousFood.svelte";
  import { mushroomSection } from "./ButtonMushroomSlices.svelte";
  function stirAmount(angle: number) {
    return Math.min(1, angle);
  }
  export { strip, stick, butter, fond, vegetables, sauce, beefBowl, seasoning };
  export const batch = [
    [-37, -5, -16],
    [-6, -11, 6],
    [28, -7, 18],
    [-28, 8, 7],
    [4, 6, -13],
    [37, 8, -8],
  ];
  export const panBeef = [
    [-52, -9, -18],
    [-12, -17, 9],
    [28, -13, 22],
    [55, -4, -12],
    [-34, 10, 12],
    [5, 11, -9],
    [43, 11, 8],
    [-4, -2, 23],
  ];
  export const onionSites = Array.from({ length: 21 }, (_, i) => {
    const r = Math.sqrt((i + 0.5) / 21),
      a = i * 2.4;
    return [74 * Math.cos(a) * r, 22 * Math.sin(a) * r, ((i * 37) % 86) - 43];
  });
  export const mushroomSites = [
    [-49, -6, -34],
    [-20, -12, 16],
    [13, -13, -22],
    [46, -6, 25],
    [-61, 7, 31],
    [-30, 8, -16],
    [2, 4, 24],
    [38, 10, -32],
    [66, 4, 19],
    [4, 17, -50],
  ];
  export const pickleSites = [
    [-42, 3, -12],
    [-9, -9, 21],
    [29, 3, -18],
    [9, 17, 5],
    [-53, -7, 14],
    [56, -5, -22],
  ];
</script>

{#snippet strip(brown: number)}
  <path
    d="M-15 -1 Q-15 -4 -10 -4 Q-4 -5 1 -3 L11 -4 Q16 -5 16 -1 L13 3 Q7 5 1 4 L-7 5 Q-16 5 -15 -1Z"
    fill={`rgb(${mix(181, 157, brown)} ${mix(77, 102, brown)} ${mix(67, 66, brown)})`}
    stroke={brown > 0.55 ? "#704832" : "#813f38"}
    stroke-width="1.3"
  />
  <path
    d="M-12 1 q5 1 11 -1 m4 0 8 -1"
    fill="none"
    stroke={`rgb(${mix(231, 204, brown)} ${mix(143, 146, brown)} ${mix(129, 99, brown)})`}
    stroke-width="1.4"
  />
  <path
    d="M-8 -3 l3 .3 m6 5 4 -.4 m7 -4 1 -1"
    fill="none"
    stroke="#74452e"
    opacity={brown}
    stroke-width="1.6"
  />
{/snippet}
{#snippet stick()}
  <path
    d="M-14 -1.6 Q-9 -3 -3 -1.8 L12 -2 Q15 -1 13 1 L0 2 Q-9 3 -14 1Z"
    fill="#b2bd72"
    stroke="#6a7c43"
    stroke-width="1"
  />
  <path
    d="M-11 .2 Q-3 1 8 -.4"
    fill="none"
    stroke="#d5d699"
    stroke-width=".7"
  />
{/snippet}
{#snippet butter()}
  <path
    d="M-13 2 l2 -7 12 -5 13 4 -1 10 -14 3Z"
    fill="#f4c252"
    stroke="#ab843a"
    stroke-width="1.4"
  />
  <path d="M-11 -5 l12 4 13 -5 -13 -3Z" fill="#ffe194" stroke="none" /><path
    d="M1 -1 v6"
    stroke="#d49d36"
    stroke-width="1.3"
  />
{/snippet}
{#snippet fond()}
  {#each onionSites as s, i (s)}
    <path
      d="M{s[0] + 145} {s[1] + 120} q2 -2 6 -.5 l-2 2Z"
      fill={i % 3 ? "#8a603e" : "#ac8253"}
      stroke="none"
    />
  {/each}
{/snippet}
{#snippet sauce(amount: number, cream: number, reduced = 0)}
  {#if amount > 0}
    <ellipse
      cx="146"
      cy="120"
      rx={93 * Math.sqrt(amount)}
      ry={(29.5 - 2 * reduced) * Math.sqrt(amount)}
      fill={`rgb(${mix(156 - reduced * 10, 207, cream)} ${mix(83 - reduced * 6, 151, cream)} ${mix(49, 105, cream)})`}
      stroke="#a47749"
      stroke-width="1.2"
    />
    <path
      d="M70 121 q7 -9 24 -13 m76 32 q24 -2 37 -9"
      fill="none"
      stroke={cream > 0.3 ? "#e4bc90" : "#c9986b"}
      stroke-width="1.8"
      opacity={ease(amount, 0.72, 1)}
    />
  {/if}
{/snippet}
<!-- All layers use the same positions throughout the vegetable and finishing scenes. -->
{#snippet vegetables(
  added: number,
  softened: number,
  fungi: number,
  browned: number,
  red: number,
  stir = 0,
)}
  {#each onionSites as s, i (s)}
    {@const f = ease(added, i * 0.013, 0.72 + i * 0.013)}
    {#if f > 0}
      <g
        transform="translate({mix(218, 146 + s[0], f) +
          Math.sin(stir + i) * stirAmount(stir) * 3} {mix(
          62,
          120 + s[1],
          f,
        )}) rotate({s[2] +
          stirAmount(stir) * Math.sin(i + stir) * 12}) scale(1.02 {0.96 -
          0.24 * softened})"
        opacity={1 - softened * 0.16}
      >
        {@render onion(softened, 0.13 * softened, red)}
      </g>
    {/if}
  {/each}
  {#each mushroomSites as s, i (s)}
    {@const f = ease(fungi, i * 0.027, 0.72 + i * 0.027)}
    {#if f > 0}
      <g
        transform="translate({mix(217, 146 + s[0], f) +
          Math.sin(stir + i) * stirAmount(stir) * 3} {mix(
          62,
          124 + s[1],
          f,
        )}) rotate({s[2] +
          stirAmount(stir) * Math.sin(i + stir) * 10}) scale({0.48 -
          0.085 * browned} {0.38 - 0.08 * browned})"
      >
        {@render mushroomSection()}
        <path
          d="M-21 -23 Q-15 -39 1 -40 Q18 -39 23 -21 Q17 -17 8 -18 L10 -5 Q6 -1 -7 -3 L-6 -19 Q-16 -17 -21 -23Z"
          fill={red > 0.5 ? "#b16e43" : "#ad774f"}
          opacity={0.5 * browned + 0.2 * red}
          stroke="none"
        />
      </g>
    {/if}
  {/each}
{/snippet}
{#snippet beefBowl(juice: number, spice = 0)}
  {@render bowl()}
  {#if juice > 0}<ellipse
      rx={57 * juice}
      ry={10 * juice}
      cy="-1"
      fill="#875234"
      stroke="none"
    />{/if}
  {#each [0, 1, 2] as b (b)}{#each batch as site, i (site)}
      <g
        transform="translate({site[0] + (b - 1) * 3} {site[1] *
          (0.71 - b * 0.08) -
          4 -
          b * 4}) rotate({site[2] + b * 13}) scale(.79)">{@render strip(1)}</g
      >
      {#if spice > 0}<circle
          cx={site[0] + b * 2}
          cy={site[1] * 0.6 - 6 - b * 4}
          r="1"
          fill={i % 2 ? "#f2e7ca" : "#463629"}
          stroke="none"
          opacity={spice}
        />{/if}
    {/each}{/each}
{/snippet}
{#snippet seasoning(t: number, left: number, right: number, y: number)}
  {#if t < 1}
    <g opacity={1 - ease(t, 0.83, 1)}>
      {@render shaker(left, false, t)}{@render shaker(right, true, t)}
      {#each [left, right] as sx, j (sx)}{#each batch as a, i (a)}
          {@const drop = (t * 3 + i * 0.169) % 1}
          {#if t > 0.025 && t < 0.84}<circle
              cx={sx +
                a[0] * 0.36 * drop +
                4 * Math.sin((t - drop * 0.12) * 7 * Math.PI)}
              cy={mix(65, y + a[1] * 0.42, drop)}
              r="1.5"
              fill={j ? "#44392e" : "#fff3d4"}
              stroke={j ? "none" : "#bcad90"}
              stroke-width=".45"
            />{/if}
        {/each}{/each}
    </g>
  {/if}
{/snippet}
