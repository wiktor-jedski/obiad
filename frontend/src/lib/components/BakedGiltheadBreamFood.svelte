<svelte:options namespace="svg" />

<script module lang="ts">
  import type { Snippet } from "svelte";
  import { board } from "./ZucchiniKitchen.svelte";
  import { linedTray } from "./StuffedPeppersWithMincedMeatAndZucchiniFood.svelte";
  import { wetMark } from "./TarbesSaladFood.svelte";

  export { fishDefs, bream, rosemary, workBoard, paperTray };
  export const fishX = 155,
    fishScale = 0.74;
  export const rows = [94, 154];
  const body =
    "M-85 0 Q-81 -6 -76 -11 C-67 -15 -63 -24 -48 -25 C-16 -38 18 -25 44 -12 Q53 -7 63 -6 L65 5 Q52 6 42 13 Q13 32 -18 29 Q-50 30 -69 17 Q-80 13 -83 7 L-87 5Z";
  const scales = [
    [-30, -13],
    [-17, -16],
    [-4, -15],
    [9, -12],
    [21, -8],
    [-36, -5],
    [-22, -7],
    [-8, -7],
    [6, -4],
    [20, -1],
    [33, 0],
    [-15, 3],
    [0, 4],
    [12, 7],
    [26, 5],
  ];
  const salt = [
    [-59, -9],
    [-46, 9],
    [-30, -14],
    [-20, 1],
    [-13, -9],
    [-8, 8],
    [4, -15],
    [8, -4],
    [14, 6],
    [24, -6],
    [34, 2],
    [49, 0],
  ];
  const water = [
    [-47, 5],
    [-29, -12],
    [-4, -8],
    [13, 3],
    [40, -2],
  ];
  type State = {
    open?: number;
    wet?: number;
    dried?: number;
    wetInside?: number;
    oil?: number;
    oilInside?: number;
    inner?: boolean;
    outer?: boolean;
    juice?: number;
    roast?: number;
  };
</script>

{#snippet fishDefs(id: string)}
  <defs>
    <linearGradient
      id="{id}-silver"
      x2=".18"
      y2="1"
      gradientUnits="objectBoundingBox"
    >
      <stop stop-color="#596e7b" /><stop
        offset=".38"
        stop-color="#91a8ad"
      /><stop offset=".63" stop-color="#c4d2cc" /><stop
        offset="1"
        stop-color="#ebe8d6"
      />
    </linearGradient>
    <linearGradient
      id="{id}-gold"
      x2=".18"
      y2="1"
      gradientUnits="objectBoundingBox"
    >
      <stop stop-color="#796047" /><stop
        offset=".36"
        stop-color="#aa895c"
      /><stop offset=".7" stop-color="#d4b77a" /><stop
        offset="1"
        stop-color="#ecdbac"
      />
    </linearGradient>
  </defs>
{/snippet}

{#snippet workBoard()}
  <g transform="translate(0 -40) scale(1 1.3)">{@render board()}</g>
{/snippet}
{#snippet paperTray()}
  <g transform="translate(160 118) scale(1 1.28)">{@render linedTray()}</g>
{/snippet}

{#snippet rosemary(roast = 0)}
  <g stroke-linejoin="round" stroke-linecap="round">
    <path
      d="M-36 4 Q-4 .5 32 -3"
      stroke={roast > 0.55 ? "#8a734c" : "#71804a"}
      stroke-width="2.5"
      fill="none"
    />
    {#each [-27, -17, -7, 3, 13, 22] as x, i (x)}
      <g
        transform="translate({x} {1 - x * 0.1}) scale({1 - 0.05 * i})"
        stroke={roast > 0.55 ? "#536247" : "#45684f"}
        stroke-width=".9"
        fill={roast > 0.55 ? "#79845a" : "#729a74"}
      >
        <path d="M0 0 Q2 -6 12 -12 Q10 -4 0 0Z M2 0 Q8 2 15 7 Q7 7 2 0Z" /><path
          d="M1 -1 l8 -7"
          stroke="#b0ba97"
        />
      </g>
    {/each}
  </g>
{/snippet}

{#snippet bream(id: string, s: State = {}, insideAction?: Snippet)}
  {@const r = s.roast ?? 0}
  {@const open = s.open ?? 0}
  {@const skin = s.oil ?? 0}
  {@const belly = s.oilInside ?? 0}
  <g stroke="#485654" stroke-width="1.7" stroke-linejoin="round">
    <!-- Forked caudal fin, continuous spiny dorsal, and the gilt band above the eye. -->
    <g fill={r > 0.5 ? "#a58c64" : "#889c9e"}>
      <path d="M55 -4 Q72 -7 88 -21 Q87 -10 78 0 Q84 9 91 19 Q75 18 58 5Z" />
      <path
        d="M-49 -22 L-40 -35 l4 4 5 -9 3 6 6 -8 3 6 6 -6 3 5 7 -4 2 4 C10 -35 29 -21 44 -10Z"
      />
      <path d="M-21 25 l14 10 5 -9 M13 22 Q28 31 43 12Z" />
    </g>
    <path
      d="M61 -1 l20 -13 M62 1 l20 13 M-34 -25 l3 -7 m7 6 3 -8 m8 9 3 -7 M17 22 l12 -1"
      stroke="#647777"
      stroke-width="1.15"
      fill="none"
    />
    <path d={body} fill="url(#{id}-silver)" /><path
      d={body}
      fill="url(#{id}-gold)"
      opacity={r}
    />
    <path
      d="M-56 -19 Q-48 -15 -43 -3 Q-40 9 -49 18 M-86 5 q7 2 13 .7 M-43 4 C-18 -3 13 -5 54 1"
      fill="none"
      stroke={r > 0.5 ? "#977e5a" : "#869e9b"}
      stroke-width="1.35"
    />
    <path
      d="M-75 -10 Q-70 -16 -61 -20 L-59 -15 Q-66 -13 -71 -7Z"
      fill="#d5b258"
      stroke="none"
    />
    <path
      d="M-51 -19 q7 -5 12 0 q3 4 1 9 q-2 2 -5 -1Z"
      fill="#465153"
      stroke="none"
    />
    <circle
      cx="-68"
      cy="-4"
      r="5.6"
      fill={r > 0.5 ? "#e4d7b1" : "#e5e8cf"}
    /><circle
      cx="-69"
      cy="-4"
      r="3"
      fill={r > 0.5 ? "#a29a83" : "#34474b"}
      stroke="none"
    /><circle cx="-69.8" cy="-5.3" r="1" fill="#fcf7db" stroke="none" />
    <g fill="none" stroke={r > 0.5 ? "#a38656" : "#859c9e"} stroke-width="1.15">
      {#each scales as [x, y] (x)}<path d="M{x} {y} q4.5 .9 4.5 4" />{/each}
    </g>
    <path
      d="M-42 6 Q-25 1 -11 2 Q-25 14 -41 11Z"
      fill={r > 0.5 ? "#bbb085" : "#a6b8b2"}
      stroke-width="1.25"
    />
    <path d="M-38 8 l20 -5" stroke="#d7d9bd" stroke-width="1.1" />
    {#if skin > 0}
      <path
        d="M-56 4 Q-32 -4 -13 -12 Q14 -18 45 -4"
        pathLength="1"
        stroke-dasharray="{skin} 2"
        stroke="#f8e6ab"
        stroke-width="3.5"
        opacity=".8"
        fill="none"
      />
      {#each salt as [x, y], i (x)}{#if (x + 64) / 126 < skin}<path
            d="M{x} {y} l1.6 -.8"
            stroke={i % 2 ? "#574b3b" : "#f6edd4"}
            stroke-width="2.5"
          />{/if}{/each}
    {/if}
    {#each water as [x, y], i (x)}{#if (s.wet ?? 0) > i / 5 + 0.02 && (s.dried ?? 0) <= i / 5 + 0.02}{@render wetMark(
          x,
          y,
        )}{/if}{/each}
    <path
      d="M-46 17 Q-18 {24 - 15 * open} 25 15 Q-5 {31 + 3 * open} -32 23Z"
      fill={r > 0.5 ? "#caa580" : "#ce9b8e"}
      stroke={r > 0.5 ? "#9d8064" : "#ac8178"}
      stroke-width="1.3"
    />
    <path
      d="M-37 18 Q-16 {22 - 10 * open} 15 17"
      fill="none"
      stroke={r > 0.5 ? "#ddc1a1" : "#efd0bb"}
      stroke-width="1.8"
    />
    {#if belly > 0}<path
        d="M17 18 Q-8 22 -36 18"
        fill="none"
        pathLength="1"
        stroke-dasharray="{belly} 2"
        stroke="#f1d79d"
        stroke-width="2.2"
      />
      {#each [-26, -15, -2, 10] as x (x)}{#if (17 - x) / 53 < belly}<circle
            cx={x}
            cy={20 - Math.abs(x + 12) * 0.06}
            r=".95"
            fill="#635745"
            stroke="none"
          />{/if}{/each}
    {/if}
    {#if (s.wetInside ?? 0) > 0.04}<g
        opacity={s.wetInside}
        transform="translate(-13 19) scale(.66)"
        >{@render wetMark(-18, 1)}{@render wetMark(18, -1)}</g
      >{/if}
    {#if s.inner}<g transform="translate(-13 21) rotate(3) scale(.84 .4)"
        >{@render rosemary(r)}</g
      >{/if}
    {#if insideAction}{@render insideAction()}{/if}
    <!-- The near edge of the belly occludes the tucked needles (or folded towel). -->
    <path
      d="M-45 18 Q-16 {18 + 13 * open} 25 15 Q-12 40 -45 21Z"
      fill={r > 0.5 ? "#dcc79b" : "#d6ddd1"}
      stroke={r > 0.5 ? "#b39a73" : "#a1af9e"}
      stroke-width="1.15"
    />
    {#if (s.juice ?? 0) > 0}<path
        d="M-49 -11 Q-43 -17 -34 -17 T-19 -19 Q-11 -22 1 -18 T22 -14 Q34 -13 40 -6"
        fill="none"
        pathLength="1"
        stroke-dasharray="{s.juice} 2"
        stroke="#ffe58c"
        opacity={0.95 - 0.68 * r}
        stroke-width="4"
      />{/if}
    {#if r > 0}<path
        d="M-53 -13 q7 -4 12 -3 M-29 -19 q8 -3 11 -1 m8 2 5 1 m14 1 5 3 M24 -6 l4 1 M35 5 l5 -2 M-24 10 l3 1"
        fill="none"
        stroke="#986735"
        opacity={r}
        stroke-width="3"
      />{/if}
    {#if s.outer}<g transform="translate(-5 -3) rotate(-8) scale(.96)"
        >{@render rosemary(r)}</g
      >{/if}
  </g>
{/snippet}
