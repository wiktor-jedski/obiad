<svelte:options namespace="svg" />

<script module lang="ts">
  /** Open refrigerator with an empty middle shelf at (218, 139). */
  export { fridge };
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
