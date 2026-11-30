<svelte:options namespace="svg" />

<script lang="ts">
  let { metalHandle = false }: { metalHandle?: boolean } = $props();
</script>

<g
  stroke="#37372d"
  stroke-width="2"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  <path
    d="M228 111 L283 81 Q291 76 299 83 Q305 90 295 95 L237 127Z"
    fill={metalHandle ? "#899a9c" : "#ad7f54"}
  />
  <path
    d="M254 105 l33 -17"
    fill="none"
    stroke={metalHandle ? "#c8d4cd" : "#dfb784"}
    stroke-width="2.5"
  />
  <ellipse cx="293" cy="86" rx="3.6" ry="2" fill="#494638" />
  <path
    d="M43 120 Q48 148 72 157 Q147 182 215 154 Q240 143 249 120Z"
    fill="#667579"
  />
  <path
    d="M55 136 Q81 162 137 161"
    fill="none"
    stroke="#a6b7b3"
    stroke-width="2.8"
  />
  <ellipse cx="146" cy="120" rx="103" ry="38" fill="#b6c1b9" />
  <ellipse
    cx="146"
    cy="120"
    rx="97"
    ry="32.5"
    fill="#4d5b5c"
    stroke-width="1.6"
  />
</g>
