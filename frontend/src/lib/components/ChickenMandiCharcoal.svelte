<svelte:options namespace="svg" />

<script module lang="ts">
  export { patio, foil, coal };
</script>

{#snippet patio()}
  <path d="M0 0 H320 V150 H0Z" fill="#c7dedb" stroke="none" />
  <circle cx="267" cy="30" r="14" fill="#f7dea0" stroke="none" />
  <path
    d="M0 78 Q36 45 67 67 Q107 86 154 62 Q206 36 246 68 Q284 87 320 60 V148 H0Z"
    fill="#a3b6a0"
    stroke="none"
  />
  <path
    d="M0 107 Q33 69 83 92 Q119 112 173 87 Q223 61 259 87 Q287 99 320 89 V150 H0Z"
    fill="#788f74"
    stroke="none"
  />
  <path d="M0 128 L320 120 V200 H0Z" fill="#b58e66" stroke="none" />
  <path
    d="M0 148 L320 141 M0 180 L320 174 M221 185 l39 -1 m-234 -29 34 -1"
    stroke="#9b7656"
    stroke-width="1.4"
    fill="none"
  />
  <path
    d="M0 30 Q18 28 37 10 M13 27 Q14 16 22 9 M28 18 l15 -2"
    fill="none"
    stroke="#7c8261"
    stroke-width="3"
  />
  {#each [[10, 27, -16], [18, 16, -32], [25, 21, 30], [37, 12, -26], [42, 16, 24]] as l (l)}<path
      d="M0 0 q0 -7 11 -9 q-.5 7 -11 9Z"
      transform="translate({l[0]} {l[1]}) rotate({l[2]})"
      fill="#7b986e"
      stroke="none"
    />{/each}
{/snippet}
{#snippet foil()}
  <path
    d="M-20 -1 L-14 11 L-5 14 L7 14 L16 10 L21 -2Z"
    fill="#a0aba9"
    stroke="#576565"
    stroke-width="1.4"
  />
  <path
    d="M-20 -1 L-15 -5 L-7 -4 L-3 -7 L5 -5 L9 -7 L15 -4 L20 -3 L21 0 L14 4 L1 5 L-9 4Z"
    fill="#e4e6d9"
    stroke="#707f80"
    stroke-width="1.2"
  />
  <path
    d="M-15 -1 q14 -6 31 0 q-13 7 -31 0Z"
    fill="#839291"
    stroke="#c6d4cd"
    stroke-width="1.1"
  />
  <path
    d="m-15 2 4 7 3 -6 3 10 m5 -8 3 7 3 -8 4 4 4 -7"
    fill="none"
    stroke="#e7e9dd"
    stroke-width="1.3"
  />
{/snippet}
{#snippet coal(hot: number)}
  <path
    d="M-10 -.8 L-7 -7 L-.7 -10 L6 -8 L10 -4 L10 1 L6 5 L-1 6 L-8 4Z"
    fill="#3b3e39"
    stroke="#39362f"
    stroke-width="1.2"
  />
  <path
    d="M-8 -2 l3 -4 5 -2 6 1 -3 3 -5 -1 -4 4Z"
    fill="#66675d"
    stroke="none"
  />
  <path
    d="m-6 2 2 -3 4 -.6 1 -3 m0 4 4 .5 3 -2 m-2 5 -4 1.5"
    stroke="#ef8d45"
    stroke-width="1.25"
    opacity={hot}
    fill="none"
  />
  <path
    d="m-6 -4 2 -1 m3 -2 2 -.5 m4 1 2 1"
    stroke="#c3bbab"
    stroke-width="1.2"
    fill="none"
  />
{/snippet}
