<svelte:options namespace="svg" />

<script module lang="ts">
  import PadThaiBite from "./PadThaiBite.svelte";
  /** Distinct prepared ingredients, sharing their outlines between the board and wok. */
  export { floret, pakChoi, pakQuarter, chilli, bite };
</script>

{#snippet floret()}
  <path
    d="M-4 14 Q-3 6 -8 2 L-10 -5 L-5 -7 L-2 -2 L-2 -9 H3 L3 -3 Q7 -3 9 -9 L13 -5 Q6 3 3 7 L3 14Z"
    fill="#a7c777"
    stroke="#62844d"
    stroke-width="1.4"
  />
  <path
    d="M-15 -4 Q-20 -7 -16 -12 Q-17 -17 -11 -17 Q-9 -22 -3 -20 Q2 -25 6 -19 Q13 -21 14 -16 Q20 -15 17 -9 Q18 -4 12 -5 Q9 -1 4 -4 Q0 0 -4 -4 Q-9 -1 -11 -4Z"
    fill="#5b924e"
    stroke="#41683d"
    stroke-width="1.6"
  />
  <path
    d="M-13 -13 q2 -4 5 -2 M-7 -16 q2 -3 5 -1 M1 -17 q3 -3 5 0 M7 -12 q2 -4 5 -2 M-5 -8 q2 -3 5 -1"
    fill="none"
    stroke="#8ab666"
    stroke-width="2.3"
  />
  <path d="M-1 12 l.4 -6" stroke="#d0dc9e" stroke-width="1.3" />
{/snippet}

{#snippet pakChoi()}
  <!-- All the leaf ribs join the same root; the lengthwise cuts pass through this point. -->
  <path
    d="M-3 15 Q-10 2 -24 -15 Q-38 -22 -34 -35 Q-35 -43 -28 -44 Q-25 -49 -19 -42 Q-18 -48 -12 -44 Q-7 -55 -2 -54 Q5 -59 9 -49 Q19 -54 22 -42 Q33 -47 33 -36 Q40 -32 34 -24 Q24 -12 12 0 L4 16Z"
    fill="#557f49"
    stroke="#3f653e"
    stroke-width="1.8"
  />
  <path
    d="M0 10 Q-22 -13 -25 -30 Q-26 -34 -23 -37 Q-16 -23 -10 -23 Q-5 -22 -9 -39 Q-9 -48 -5 -49 Q3 -42 1 -24 Q9 -31 14 -41 Q19 -35 14 -22 Q24 -28 29 -33 Q27 -19 13 -9 L4 14Z"
    fill="#77a65d"
    stroke="none"
  />
  <path
    d="M-3 17 Q-8 15 -10 8 Q-12 -6 -27 -30 Q-17 -20 -10 -17 Q-3 -8 -8 -35 Q-4 -28 0 -15 Q5 -19 8 -40 Q10 -27 8 -20 Q18 -25 27 -34 Q20 -23 14 -15 Q8 -6 8 6 Q7 16 3 17Z"
    fill="#d5e0b0"
    stroke="#91ae7e"
    stroke-width="1.3"
  />
  <path
    d="M0 12 Q-6 -4 -14 -16 M3 11 Q4 -3 14 -16 M1 5 L-1 -12"
    fill="none"
    stroke="#a8c18c"
    stroke-width="1.1"
  />
  <path
    d="M-4 15 Q0 12 5 15 L4 18 Q0 21 -3 17Z"
    fill="#ebdfbd"
    stroke="#b9aa83"
    stroke-width="1"
  />
{/snippet}

{#snippet pakQuarter()}
  <path
    d="M-12 9 Q-5 4 -4 -4 Q-5 -11 0 -15 Q4 -22 8 -17 Q14 -18 13 -11 Q20 -8 14 -2 Q7 3 0 2 L-8 13Z"
    fill="#629354"
    stroke="#416a40"
    stroke-width="1.5"
  />
  <path
    d="M-13 9 Q-6 7 -4 -1 L-1 -7 Q-2 -1 1 -2 L10 -10 Q6 -2 0 2 L-6 12 Q-10 15 -13 9Z"
    fill="#d7dfb3"
    stroke="#a4bc8b"
    stroke-width="1.1"
  />
{/snippet}

{#snippet chilli(open: boolean)}
  <path
    d="M-48 1 Q-54 -6 -47 -10 Q-40 -13 -24 -8 Q-8 -3 6 -1 Q27 3 46 -5 Q39 4 25 7 Q2 13 -19 8 Q-37 3 -48 1Z"
    fill={open ? "#e98a5e" : "#c94d3b"}
    stroke="#943e31"
    stroke-width="1.8"
  />
  <path
    d="M-48 -10 Q-53 -13 -59 -13 L-61 -17 Q-52 -18 -46 -13 L-42 -12 L-42 -8Z"
    fill="#6b8c4c"
    stroke="#546b3f"
    stroke-width="1.3"
  />
  <path
    d={open ? "M-42 -7 Q-27 3 -9 3 T30 2" : "M-40 -7 Q-29 -6 -16 -2 T12 3"}
    fill="none"
    stroke={open ? "#f0bc86" : "#ec8260"}
    stroke-width="2.1"
  />
{/snippet}

{#snippet bite(kind: string, glaze = 0)}
  {#if kind === "broccoli"}{@render floret()}
  {:else if kind === "pak"}{@render pakQuarter()}
  {:else if kind === "onion"}<PadThaiBite kind="onion" />
  {:else if kind === "garlic"}
    <path
      d="M-7 2 Q-9 -2 -3 -5 Q1 -6 7 -5 Q8 -1 4 2 Q-2 6 -7 2Z"
      fill="#f2dfa9"
      stroke="#b89459"
      stroke-width="1.3"
    /><path d="M-4 1 q3 1 7 -3" fill="none" stroke="#d2b77f" stroke-width="1" />
  {:else if kind === "chilli"}
    <path
      d="M-7 0 Q0 -7 7 -2 L6 1 Q0 -2 -5 3Z"
      fill="#e06945"
      stroke="#a24334"
      stroke-width="1.2"
    />
  {:else if kind === "bean"}
    <path
      d="M-6 2 Q-8 -2 -4 -6 Q1 -9 5 -5 Q8 -1 5 2 Q1 5 -2 4Z"
      fill="#a8c866"
      stroke="#748f4e"
      stroke-width="1.2"
    /><path
      d="M-3 0 q0 -3 3 -3"
      fill="none"
      stroke="#dae99b"
      stroke-width="1.4"
    />
  {:else if kind === "tofu"}
    <path
      d="M-12 -5 L1 -11 L13 -6 L12 6 L-1 11 L-12 5Z"
      fill="#c79158"
      stroke="#896642"
      stroke-width="1.6"
    /><path
      d="M-12 -5 L1 -11 L13 -6 L0 0Z"
      fill="#eacd94"
      stroke="#aa865b"
      stroke-width="1.2"
    /><path
      d="M0 0 L13 -6 L12 6 L-1 11Z"
      fill="#d9ad73"
      stroke="#a37a50"
      stroke-width="1.1"
    /><path
      d="M-8 -1 l1 1 m3 3 l1 -1 m6 1 l2 -2 M0 -5 l3 -1"
      stroke="#a48358"
      stroke-width="1.4"
    />
    <path
      d="M-11 -4 L1 -10 L12 -6 L12 5 L-1 10 L-11 5Z"
      fill="#9a542d"
      opacity={glaze * 0.38}
      stroke="none"
    />
  {:else}
    <path
      d="M-9 -4 Q-9 -10 -3 -10 Q-1 -10 1 -7 Q3 -5 0 -3 Q-3 -3 -2 0 Q1 6 6 2 Q9 0 10 3 Q12 7 6 10 Q-1 13 -6 7 Q-11 3 -9 -4Z"
      fill="#dbaa69"
      stroke="#977044"
      stroke-width="1.5"
    /><path
      d="M-6 -5 q-2 8 4 11"
      fill="none"
      stroke="#f2cf95"
      stroke-width="1.7"
    />
  {/if}
{/snippet}
