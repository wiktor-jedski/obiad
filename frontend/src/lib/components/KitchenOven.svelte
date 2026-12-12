<svelte:options namespace="svg" />

<script lang="ts">
  import type { Snippet } from "svelte";

  let {
    heat,
    door = 0,
    setting,
    fanSetting,
    timing,
    children,
  }: {
    heat: number;
    door?: number;
    setting: string;
    fanSetting?: string;
    timing?: string;
    children?: Snippet;
  } = $props();

  // The top of the door passes the hinge height as it opens towards the cook.
  const height = $derived(-76 + 119 * door);
  const spread = $derived(8 * door);
  const combined = $derived(Boolean(timing && fanSetting));
</script>

{#snippet hingedDoor()}
  <g transform="translate(160 142)">
    <path
      d="M-104 0 L{-104 - spread} {height} H{104 +
        spread} L104 0Z M-92 {height * 0.14} L{-92 - spread * 0.7} {height *
        0.73} H{92 + spread * 0.7} L92 {height * 0.14}Z"
      fill="#829297"
      fill-rule="evenodd"
    />
    <path
      d="M-92 {height * 0.14} L{-92 - spread * 0.7} {height * 0.73} H{92 +
        spread * 0.7} L92 {height * 0.14}Z"
      fill={door > 0.64 ? "#596a70" : "#53656a"}
      fill-opacity={door > 0.64 ? 1 : 0.44}
    />
    <path
      d="M-76 {height * 0.27} l18 {height * 0.31} m-6 {height *
        -0.1} l16 {height * 0.25}"
      fill="none"
      stroke="#c4d4d1"
      stroke-width="2.1"
      opacity=".62"
    />
    <path d="M-79 {height * 0.9} H79" stroke="#425055" stroke-width="7" />
    <path d="M-77 {height * 0.9 - 1} H77" stroke="#bdc9c5" stroke-width="2" />
  </g>
{/snippet}

<rect x="47" y="30" width="226" height="120" rx="8" fill="#829397" />
<rect x="52" y="34" width="216" height="28" rx="4" fill="#bfc8c3" />
<rect
  data-geometry="oven-opening"
  x="60"
  y="67"
  width="200"
  height="73"
  rx="4"
  fill="#4c4540"
/>
<path
  d="M62 69 H258 V136 H62Z"
  fill="#ae7851"
  opacity={heat * 0.65}
  stroke="none"
/>
<g fill="none" stroke-width="2.1">
  <path
    d="M65 125 l16 -9 H239 l16 9 M68 125 H252 M87 116 l-9 9 m35 -9 -5 9 m34 -9 -2 9 m35 -9 2 9 m24 -9 5 9 m24 -9 7 9"
    stroke="#a3a8a0"
  />
  <path
    d="M83 77 q8 -7 16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0"
    stroke="#f2ab6d"
    opacity={heat}
  />
</g>
<rect
  x={combined ? 60 : 67}
  y="38"
  width={combined ? 169 : 154}
  height="20"
  rx="3"
  fill="#353e3d"
/>
<g
  fill="#f3d89a"
  stroke="none"
  font-family="system-ui, sans-serif"
  font-size="12"
  font-weight="700"
>
  {#if timing}
    <text x={combined ? 66 : 74} y="52">{setting}</text>
  {:else}
    <rect
      x="74"
      y="42"
      width="13"
      height="12"
      rx="1.5"
      fill="none"
      stroke="#cbd1bc"
      stroke-width="1.1"
    />
    <path d="M77 45 h7 m-7 6 h7" stroke="#cbd1bc" stroke-width="1.15" />
    <text x="92" y="52">{heat > 0.12 ? setting : "–––"}</text>
  {/if}
  {#if fanSetting}
    <g transform="translate({combined ? 117 : 149} 48)" fill="#cbd1bc">
      {#each [0, 120, 240] as angle (angle)}<path
          transform="rotate({angle})"
          d="M0 0 C-6 0 -7 -4 -4 -6 Q1 -6 0 0Z"
        />{/each}
    </g>
    <text x={combined ? 128 : 161} y="52"
      >{combined || heat > 0.12 ? fanSetting : "–––"}</text
    >
  {/if}
  {#if timing}
    <text
      x={combined ? 223 : 136}
      y="52"
      text-anchor={combined ? "end" : "start"}>{timing}</text
    >
  {/if}
</g>
<circle cx="246" cy="48" r="9.3" fill="#5b6666" />
<path
  transform="rotate({-97 + 139 * heat} 246 48)"
  d="M246 42 v4"
  stroke="#f0d8a4"
  stroke-width="2.4"
/>
{#if door >= 0.99}{@render hingedDoor()}{/if}
{#if children}{@render children()}{/if}
{#if door < 0.99}{@render hingedDoor()}{/if}
