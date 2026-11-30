<svelte:options namespace="svg" />

<script lang="ts">
  import PadThaiBite from "./PadThaiBite.svelte";
  let {
    kind,
    open = 0,
    cooked = 0,
    cracked = false,
    beard = 0,
  }: {
    kind: "crab" | "head" | "mussel" | "lobster" | "squid" | "shrimp";
    open?: number;
    cooked?: number;
    cracked?: boolean;
    beard?: number;
  } = $props();
  const shell = $derived(
    `color-mix(in srgb, #cd9a86, #e47745 ${100 * cooked}%)`,
  );
</script>

{#snippet valve()}
  <path
    d="M-15 4 C-13 -2 -1 -12 8 -11 C19 -11 21 -3 16 3 C10 11 -3 12 -14 9 Q-17 8 -15 4Z"
    fill="#344858"
    stroke="#232d3b"
  />
  <path
    d="M-11 5 Q1 -6 11 -7 M-9 7 Q4 3 14 -3"
    fill="none"
    stroke="#788fa0"
    stroke-width="1.7"
  />
  <path d="M-7 9 Q4 10 13 5" fill="none" stroke="#938b74" stroke-width="1" />
{/snippet}

<g
  stroke="#574638"
  stroke-width="1.6"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  {#if kind === "mussel"}
    {#if beard > 0}<g opacity={beard} stroke="#76684b" fill="none"
        ><path
          d="M-12 8 q-9 6 -12 3 m11 -4 q-4 9 -10 11 m12 -10 q-3 6 -4 13"
        /></g
      >{/if}
    {@render valve()}
    {#if open > 0}
      <g opacity={open}
        ><path
          d="M-11 6 Q1 -6 12 -6 Q19 -6 14 1 Q6 8 -8 8Z"
          fill="#d5c7be"
        /><path
          d="M-8 5 Q-2 0 2 -1 Q9 -6 11 -3 Q14 1 8 4 Q3 7 -3 6Z"
          fill="#efa557"
          stroke="#aa6d43"
        /></g
      >
      <g transform="rotate({-42 * open} -14 5) scale(1 {1 - 0.23 * open})"
        >{@render valve()}</g
      >
    {/if}
    {#if cracked}<path
        d="M3 -9 l-3 6 6 1 -6 5 1 6"
        fill="none"
        stroke="#e1d6b8"
        stroke-width="2.1"
      />{/if}
  {:else if kind === "shrimp"}
    <g
      style:filter={"grayscale(" +
        (1 - cooked) * 0.88 +
        ") saturate(" +
        (0.75 + cooked * 0.25) +
        ")"}><PadThaiBite kind="prawn" /></g
    >
  {:else if kind === "squid"}
    <path
      d="M-7 -4 l6 -3 8 2 1 7 -5 4 -9 -2Z"
      fill="#efe4db"
      stroke="#ad9384"
    />
    <path
      d="M-7 -4 l8 2 6 -3 M1 -2 l1 8"
      fill="none"
      stroke="#d3b7ad"
      stroke-width="1.2"
    />
    <path d="M-6 2 l6 2" stroke="#b08b98" /><circle
      cx="5"
      cy="-1"
      r=".65"
      fill="#9b7382"
      stroke="none"
    />
  {:else if kind === "head"}
    <path
      d="M-9 2 l-14 -7 12 1 q3 -10 15 -7 l9 4 -3 13 q-12 3 -19 -4Z"
      fill="#c79a84"
    />
    <path
      d="M-8 1 q-23 -19 -31 -7 m28 8 q-26 -7 -28 0 M-4 5 l-7 9 m13 -8 -4 8 m9 -9 -1 8"
      fill="none"
      stroke="#ae785e"
      stroke-width="1.5"
    /><circle cx="-9" cy="-5" r="2.3" fill="#3e3737" />
  {:else if kind === "lobster"}
    <!-- Nephrops: narrow segmented tail, long spiny claws and long antennae. -->
    <g fill="none" stroke="#a6654f" stroke-width="1.5">
      <path
        d="M-7 1 Q-26 -13 -50 -9 M-8 2 Q-32 -2 -50 4 M-4 5 l-5 8 -8 3 M2 6 l-3 10 -7 4 M7 5 l1 9 -4 5 M-4 -5 l-6 -7 -8 -2 M2 -6 l-2 -8 -9 -2"
      />
    </g>
    <path d="M20 -2 l8 -5 8 2 -5 5 6 2 -2 5 -11 -1 -5 -5Z" fill="#d47c60" />
    <path d="M4 -7 Q14 -8 23 -4 L27 1 L22 6 Q10 8 3 5Z" fill={shell} />
    <path
      d="M10 -6 Q13 -1 10 5 m5 -11 q5 6 1 11 m4 -9 q4 4 2 9"
      fill="none"
      stroke="#a25a45"
      stroke-width="1.2"
    />
    <path d="M-18 -1 l9 -5 q8 -6 15 -2 l2 12 Q0 10 -7 5 l-3 -4Z" fill={shell} />
    <path d="M-5 -3 Q1 -7 5 -5" stroke="#f8d3ad" fill="none" />
    {#each [-1, 1] as side (side)}<g transform="scale(1 {side})"
        ><path
          d="M-2 4 l-9 6 -12 -1 -3 3 -9 -1 -6 -3 9 1 -2 -3 -7 -3 9 1 7 3 10 -1 8 -5Z"
          fill={shell}
        /></g
      >{/each}
    <circle cx="-9" cy="-3" r="2" fill="#302e30" />
  {:else}
    <g fill="none" stroke="#8d5f48" stroke-width="3.4">
      {#each [-1, 1] as side (side)}<g transform="scale({side} 1)"
          ><path
            d="M12 -2 l11 -6 8 6 m-17 5 13 1 6 6 m-20 -5 10 6 3 8 m-17 -12 5 9 -1 6"
          /></g
        >{/each}
    </g>
    {#each [-1, 1] as side (side)}<g transform="scale({side} 1)"
        ><path
          d="M11 -7 l7 -7 1 -4 q0 -6 6 -8 l-1 6 4 -2 3 -7 q4 9 -2 15 l-4 3 -9 10Z"
          fill="#bb7657"
        /></g
      >{/each}
    <path
      d="M-18 -5 l3 -4 -1 -3 6 1 4 -3 6 1 7 -1 4 3 6 -1 -1 4 4 4 Q16 10 1 11 Q-12 10 -18 -5Z"
      fill="#ae795d"
    />
    <path
      d="M-12 -4 Q-4 -9 3 -7 M-7 3 q5 4 12 1"
      stroke="#e4b38e"
      fill="none"
    />
    <circle cx="-8" cy="-12" r="2" fill="#333034" /><circle
      cx="8"
      cy="-12"
      r="2"
      fill="#333034"
    />
  {/if}
</g>
