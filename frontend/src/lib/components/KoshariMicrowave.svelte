<svelte:options namespace="svg" />

<script module lang="ts">
  import { mix } from "./ZucchiniKitchen.svelte";
  // Shared cabinet and left-hinged glass from the bread omelette reheating scene.
  export { microwave, door };
</script>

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
