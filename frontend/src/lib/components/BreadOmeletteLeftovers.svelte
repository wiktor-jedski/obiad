<svelte:options namespace="svg" />

<script module lang="ts">
  /** Open refrigerator with an empty middle shelf at (218, 139). */
  export { fridge };
</script>

<script lang="ts">
  import type { Snippet } from "svelte";
  import Food, { plate, probe, steam } from "./BreadOmeletteFood.svelte";
  import { ease, mix } from "./ZucchiniKitchen.svelte";

  let {
    step,
    progress: t,
    leftovers,
  }: { step: number; progress: number; leftovers?: Snippet } = $props();
  const ticks = Array.from({ length: 12 }, (_, i) => i * 30);
</script>

{#snippet fridge()}
  <rect x="156" y="13" width="124" height="170" rx="8" fill="#8ea9a6" />
  <rect x="159" y="16" width="118" height="42" rx="6" fill="#d5ded2" />
  <rect
    x="236"
    y="46"
    width="29"
    height="4"
    rx="2"
    fill="#778d8d"
    stroke-width="1"
  />
  <rect x="161" y="61" width="111" height="112" rx="4" fill="#e9f1e4" />
  <path
    d="M163 62 l10 8 v91 l-10 10Z M173 161 h91 l7 10 H163Z"
    fill="#b6d2cc"
    stroke="#9dbbb6"
    stroke-width="1.2"
  />
  <rect
    x="173"
    y="69"
    width="91"
    height="92"
    rx="2"
    fill="#cdddd9"
    stroke="#b6c8c0"
    stroke-width="1"
  />
  <!-- Milk on the upper shelf and a closed crisper distinguish the fridge from a cupboard. -->
  <path d="M182 90 V75 l4 -5 h9 l4 5 v15Z" fill="#f2f1e3" stroke-width="1.25" />
  <path
    d="M182 78 h17 v6 h-17 M186 70 v-4 h9 v4Z"
    fill="#78a6af"
    stroke="none"
  />
  <rect
    x="209"
    y="77"
    width="13"
    height="13"
    rx="3"
    fill="#c5a15e"
    stroke-width="1.2"
  />
  <rect
    x="208"
    y="74"
    width="15"
    height="4"
    rx="1"
    fill="#8c795c"
    stroke-width="1"
  />
  {#each [93, 139] as y (y)}
    <path
      d="M171 {y - 4} H264 L270 {y} H163Z"
      fill="#dfebe0"
      stroke="#759a99"
      stroke-width="1.2"
    />
    <path
      d="M164 {y + 1} H270"
      fill="none"
      stroke="#7fa5a4"
      stroke-width="2.5"
    />
  {/each}
  <path
    d="M168 146 H265 L263 166 H170Z"
    fill="#b0c9bc"
    stroke="#83a399"
    stroke-width="1.4"
  />
  <path d="M207 149 h18" fill="none" stroke="#77968c" />
  <path d="M276 60 L310 72 V184 L276 172Z" fill="#dbe6db" />
  <path
    d="M280 66 L305 75 V175 L280 168Z"
    fill="#b8cec1"
    stroke="#9db1a7"
    stroke-width="1.5"
  />
  {#each [103, 139] as y (y)}<path
      d="M281 {y} l23 7 v9 l-23 -7Z"
      fill="#e5eee0"
      stroke="#96afa3"
      stroke-width="1.4"
    />{/each}
  <path d="M162 184 h11 M261 184 h11" stroke="#6e7c7c" stroke-width="4" />
{/snippet}

{#snippet storageLimit()}
  <g transform="translate(34 56)">
    <circle r="23" fill="#e9dfc2" stroke="#967952" stroke-width="2.5" />
    <path d="M0 0 V-19 A19 19 0 0 1 16.5 -9.5Z" fill="#e4a95c" stroke="none" />
    {#each ticks as angle (angle)}<path
        transform="rotate({angle})"
        d="M0 -19 v2.4"
        stroke="#816e54"
        stroke-width="1.3"
      />{/each}
    <path
      d="M0 -14 V0 l11 -6"
      stroke="#4e554f"
      fill="none"
      stroke-width="2.7"
    />
    <circle r="1.8" fill="#4e554f" stroke="none" />
  </g>
  <g
    font-family="system-ui,sans-serif"
    font-weight="650"
    fill="#eee9d9"
    stroke="none"
  >
    <text x="64" y="60" font-size="18">≤ 2 h</text>
    <text x="13" y="94" font-size="13">&gt; 32°C: ≤ 1 h</text>
  </g>
{/snippet}

{#snippet tub(lid: number)}
  <path
    d="M-48 -2 Q0 -16 48 -2 L43 16 Q0 30 -43 16Z"
    fill="#bed2c8"
    stroke="#708f8e"
    stroke-width="1.7"
  />
  <g transform="translate(0 1) scale(.93 .72)"
    >{#if leftovers}{@render leftovers()}{:else}<Food portion />{/if}</g
  >
  <path
    d="M-48 -2 Q0 14 48 -2 L43 16 Q0 30 -43 16Z"
    fill="#b8d9d4"
    fill-opacity=".55"
    stroke="#719594"
    stroke-width="1.6"
  />
  <g transform="translate(0 {-25 * (1 - lid)})">
    <ellipse
      cy="-4"
      rx="50"
      ry="13.5"
      fill="#99c3bb"
      fill-opacity=".23"
      stroke="#749792"
      stroke-width="2.1"
    />
    <path
      d="M-49 -4 Q-34 7 0 8.5 Q33 8 49 -4 v4 Q33 12 0 12 Q-35 12 -49 0Z"
      fill="#629b95"
      stroke="#557f7c"
      stroke-width="1.4"
    />
    <path
      d="M-38 -8 Q-22 -15 -3 -14"
      fill="none"
      stroke="#e9efdf"
      stroke-width="2"
    />
  </g>
{/snippet}

{#snippet chill()}
  {@const slide = ease(t, 0.26, 0.86)}
  {@render storageLimit()}{@render fridge()}
  <g
    transform="translate({mix(75, 215, slide)} {mix(157, 125, slide) -
      13 * Math.sin(slide * Math.PI)}) scale({mix(1.09, 0.64, slide)})"
  >
    {@render tub(ease(t, 0.03, 0.24))}
  </g>
{/snippet}

{#snippet microwave(on: number)}
  <rect x="131" y="51" width="176" height="97" rx="8" fill="#c0ccc6" />
  <rect x="137" y="59" width="118" height="81" rx="4" fill="#49595c" />
  <path d="M143 65 H249 V134 H143Z" fill="#879594" />
  <path
    d="M143 65 l9 8 h88 l9 -8 M152 73 v53 l-9 8 m9 -8 h88 l9 8 m-9 -8 V73"
    fill="none"
    stroke="#647777"
    stroke-width="1.3"
  />
  <rect
    x="144"
    y="66"
    width="104"
    height="67"
    fill="#ffcd70"
    opacity={0.46 * on}
    stroke="none"
  />
  <ellipse
    cx="198"
    cy="125"
    rx="48"
    ry="8"
    fill="#c3d3cc"
    stroke="#78918f"
    stroke-width="1.3"
  />
  <rect x="264" y="63" width="32" height="15" rx="2" fill="#425b57" />
  <g
    transform="translate(280 71)"
    fill="none"
    stroke="#bee6ae"
    stroke-width="1.4"
    opacity={0.28 + 0.72 * on}
  >
    <path
      d="M-8 3 q-2 -2 0 -4 t0 -4 m7 8 q-2 -2 0 -4 t0 -4 m7 8 q-2 -2 0 -4 t0 -4"
    />
  </g>
  <circle cx="280" cy="99" r="9" fill="#8b9b97" /><path
    d="M280 98 l4 -4"
    stroke="#e0e5da"
  />
  <rect
    x="271"
    y="118"
    width="18"
    height="7"
    rx="3"
    fill="#7c9990"
    stroke-width="1.2"
  />
  <path d="M139 150 h13 M286 150 h13" stroke="#71807e" stroke-width="4" />
{/snippet}

{#snippet door(closed: number)}
  <!-- Left hinge stays fixed as the glass door opens towards the cook. -->
  <g
    transform="matrix({mix(-0.23, 1, closed)} {0.14 * (1 - closed)} 0 1 137 59)"
  >
    <path
      d="M0 0 h119 v81 H0Z M9 9 v60 h97 V9Z"
      fill="#acbab5"
      fill-rule="evenodd"
    />
    <rect
      x="9"
      y="9"
      width="97"
      height="60"
      rx="3"
      fill="#45575b"
      fill-opacity=".40"
      stroke="#596e70"
      stroke-width="1.7"
    />
    <path
      d="M15 25 L30 13 M16 33 l24 -19"
      fill="none"
      stroke="#d7e0d6"
      stroke-width="2.2"
      opacity=".61"
    />
    <rect x="108" y="15" width="8" height="49" rx="3.5" fill="#dbe1da" />
  </g>
{/snippet}

{#snippet reheat()}
  {@const enter = ease(t, 0.02, 0.23) - ease(t, 0.71, 0.86)}
  {@const closed = ease(t, 0.23, 0.32) - ease(t, 0.62, 0.71)}
  {@const on = ease(t, 0.32, 0.36) - ease(t, 0.59, 0.62)}
  {@const insert = ease(t, 0.86, 0.95)}
  {@const x = mix(70, 196, enter)}
  {@const y = mix(154, 123, enter) - 9 * Math.sin(enter * Math.PI)}
  {@render microwave(on)}
  <g transform="translate({x} {y}) scale({mix(0.78, 0.56, enter)})">
    {@render plate()}
    <g transform="translate(0 -3)"><Food portion /></g>
    {#if t > 0.63}<g transform="translate(-7 -12)" opacity={ease(t, 0.63, 0.75)}
        >{@render steam(t)}</g
      >{/if}
  </g>
  {@render door(closed)}
  {#if t > 0.8}<g
      transform="translate({70 + 14 * (1 - insert)} {151 - 24 * (1 - insert)})"
      opacity={ease(t, 0.81, 0.89)}>{@render probe(74, t >= 0.97)}</g
    >{/if}
{/snippet}

{#if step === 6}{@render chill()}{:else}{@render reheat()}{/if}
