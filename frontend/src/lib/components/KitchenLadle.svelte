<svelte:options namespace="svg" />

<script lang="ts">
  let { full, liquid = "#e2aa52" }: { full: number; liquid?: string } =
    $props();
</script>

<path
  d="M-20 -1 L-24 -9 L-40 -42 q-1 -3 2 -4 q3 -1 4 2 L-16 -9 l6 7Z"
  fill="#adbec1"
  stroke-width="1.6"
/>
<path
  d="M-41 -41 l-3 -6 q-1 -4 2 -6 q4 -2 6 3 l4 8Z"
  fill="#77533d"
  stroke-width="1.5"
/>
<path
  d="M-24 -1 Q-22 12 -12 13 Q-1 13 2 -1Z"
  fill="#9aaeb4"
  stroke-width="1.7"
/>
<ellipse cx="-11" cy="-1" rx="13" ry="4.3" fill="#596f78" stroke-width="1.3" />
{#if full > 0}<ellipse
    cx="-11"
    cy="-0.5"
    rx={11.2 * full}
    ry={2.8 * full}
    fill={liquid}
    stroke="none"
  />{/if}
<path d="M-20 4 q2 4 5 5" fill="none" stroke="#dce7e1" stroke-width="1.6" />
