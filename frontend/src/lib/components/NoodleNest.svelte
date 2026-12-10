<svelte:options namespace="svg" />

<script lang="ts">
  let { dressed = false, bend = 1 }: { dressed?: boolean; bend?: number } =
    $props();

  function ribbon(i: number) {
    const y = -9 + i * 3;
    const x = -38 + (i % 3) * 3;
    const curl = (i % 2 ? 1 : -1) * bend;
    return `M${x} ${y} q${12 - 6 * bend} ${-1 + 11 * curl} 24 ${4 * curl} t21 ${-2 * curl} q${12 + 7 * bend} ${-8 * curl} ${26 - 5 * bend} ${2 * curl}`;
  }
</script>

<g fill="none" stroke-linecap="round" stroke-linejoin="round">
  {#each [0, 1, 2, 3, 4, 5, 6] as i (i)}
    {@const path = ribbon(i)}
    <path
      d={path}
      stroke={dressed ? "#92532e" : "#a58c66"}
      stroke-width="4.8"
    />
    <path
      d={path}
      stroke={dressed ? "#e6ab6e" : "#fff0cb"}
      stroke-width="2.8"
    />
  {/each}
</g>
