<svelte:options namespace="svg" />

<script lang="ts">
  let { transform }: { transform?: string } = $props();
</script>

<g
  data-geometry="knife"
  {transform}
  stroke="#342d27"
  stroke-width="2.5"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  <path
    d="M-48 -22 Q-13 -27 24 -26 L29 -21 L28 -1 Q-19 3 -48 -22Z"
    fill="#b6c6ca"
  />
  <path
    d="M-39 -20 Q-15 -23 17 -22"
    fill="none"
    stroke="#eef6ef"
    stroke-width="2.8"
  />
  <path
    d="M-30 -13 Q-7 -1 23 -4"
    fill="none"
    stroke="#758d92"
    stroke-width="1.4"
  />
  <path d="M23 -26 L31 -26 L34 -17 L28 -13 L24 -14Z" fill="#e4e7d9" />
  <path
    d="M30 -27 Q49 -24 74 -31 Q81 -33 83 -28 L85 -22 Q86 -17 80 -16 Q53 -15 36 -13 L32 -15Z"
    fill="#87513a"
  />
  <g fill="#eac99d" stroke-width="1.1">
    <circle cx="43" cy="-20" r="2.2" />
    <circle cx="72" cy="-23" r="2.2" />
  </g>
</g>
