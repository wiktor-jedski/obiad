<svelte:options namespace="svg" />

<script lang="ts">
  let {
    cooked = false,
    butter = false,
  }: { cooked?: boolean; butter?: boolean } = $props();
</script>

<!-- Broad shoulder on the left, tapering to the tail on the right. -->
<path
  d="M-35 -7 Q-32 -17 -21 -17 L-9 -17 Q4 -15 14 -10 L32 -4 Q37 -1 32 3 C19 9 -7 7 -26 3 Q-35 2 -35 -7Z"
  fill={cooked ? "#cf8460" : "#df755b"}
  stroke="#714d3e"
  stroke-width="1.7"
/>
<path
  d="M-35 -7 Q-33 -18 -20 -20 Q-5 -20 9 -14 L32 -6 Q36 -3 32 -1 C12 4 -8 1 -26 -2 Q-33 -3 -35 -7Z"
  fill={cooked ? "#efad88" : "#f59274"}
  stroke="#965f49"
  stroke-width="1.4"
/>
<path
  d="M-25 -17 Q-26 -11 -19 -5 M-14 -17 Q-17 -11 -9 -4 M-3 -15 Q-5 -8 3 -3 M8 -12 Q7 -6 15 -3 M19 -9 q-1 4 5 6"
  fill="none"
  stroke={cooked ? "#ffdbb1" : "#ffccad"}
  stroke-width="2.1"
/>
<path
  d="M-27 0 Q-14 4 2 4"
  fill="none"
  stroke={cooked ? "#aa6b50" : "#bf5e4b"}
  stroke-width="1.3"
/>
{#if butter}
  <g stroke="none">
    <path
      d="M-28 -12 q8 -5 18 -2 l-4 3 q-6 -1 -13 1Z M2 -8 q8 -2 15 2 l-3 1 q-7 -2 -13 0Z"
      fill="#edc46f"
    />
    <path d="M-21 -12 l2 -2 2 1 -2 2Z M8 -7 l2 -1 1 2 -2 1Z" fill="#bb4f37" />
    <path
      d="M-12 -13 q0 -3 4 -2 q-1 3 -4 2Z M2 -6 l2 -2 2 1 -3 2Z"
      fill="#517747"
    />
  </g>
{/if}
