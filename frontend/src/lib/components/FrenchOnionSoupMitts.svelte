<svelte:options namespace="svg" />

<script lang="ts">
  let { grip }: { grip: number } = $props();
</script>

{#if grip > 0}
  {#each [-1, 1] as side (side)}
    <g
      transform="translate({side * (94 + 8 * (1 - grip))} {4 -
        8 * (1 - grip)}) scale({side} 1) rotate(11)"
      opacity={grip}
    >
      <path
        d="M28 -9 L8 -16 Q-4 -21 -10 -16 Q-16 -9 -6 -5 L1 -2 L-5 -3 Q-12 -4 -12 1 Q-12 9 2 9 L27 10Z"
        fill="#b76552"
        stroke="#714238"
        stroke-width="1.7"
      />
      <path
        d="M2 -13 l15 18 m-4 -17 10 12 M-3 -8 l6 6 m4 8 12 -14 m-18 7 11 -12"
        fill="none"
        stroke="#e9b08b"
        stroke-width="1.4"
      />
      <path
        d="M23 -12 L32 -10 L30 13 L22 10Z"
        fill="#e6ba94"
        stroke="#805948"
        stroke-width="1.4"
      />
    </g>
  {/each}
{/if}
