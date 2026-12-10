<svelte:options namespace="svg" />

<script lang="ts">
  // Every slice occupies the same width, so its flecks stay put when cut apart.
  let { slices = 1, first = 0 }: { slices?: number; first?: number } = $props();
  const width = $derived(slices * 21);
</script>

<path d="M0 0 l14 -14 H{width + 14} l-14 14Z" fill="#ffea9e" />
<path d="M0 0 H{width} v23 H0Z" fill="#edc665" />
<path d="M{width} 0 l14 -14 v23 l-14 14Z" fill="#d8a74a" />
<path d="M3 3 H{width - 3}" stroke="#fff0aa" stroke-width="1.7" />
{#each Array(slices) as _, i (first + i)}
  {@const offset = (first + i) % 2 ? 3 : 0}
  <g transform="translate({i * 21 + offset} 0)" stroke="none">
    <path d="M9 -6 l4 -4 3 2 -4 4Z M14 12 l3 1 -1 4 -3 -1Z" fill="#bb4f37" />
    <path
      d="M18 -4 q0 -5 6 -5 q-1 5 -6 5Z M3 10 q0 -5 6 -4 q-1 4 -6 4Z"
      fill="#517747"
    />
  </g>
{/each}
