<svelte:options namespace="svg" />

<script lang="ts">
  let {
    kind,
    cooked = 1,
  }: {
    kind: "prawn" | "onion" | "sprout" | "peanut" | "coriander" | "lime";
    cooked?: number;
  } = $props();

  // The blue-grey, glassy flesh turns ivory; the bands turn coral.
  function channel(raw: number, opaque: number) {
    return Math.round(raw + (opaque - raw) * cooked);
  }
</script>

<g stroke-linecap="round" stroke-linejoin="round" stroke-width="1.6">
  {#if kind === "prawn"}
    <path
      d="M0 7 Q-5 7 -9 4 Q-10 8 -6 11 L-12 12 Q-8 17 -3 14 L2 11Z"
      fill={"rgb(" +
        channel(137, 231) +
        "," +
        channel(158, 124) +
        "," +
        channel(157, 87) +
        ")"}
      stroke="#705c50"
    />
    <path
      d="M-13 4 C-17 -4 -10 -13 -1 -14 C9 -16 17 -8 16 0 C16 8 8 14 0 11 L-1 7 C6 8 9 2 5 -2 C2 -5 -3 -4 -5 1 Q-9 7 -13 4Z"
      fill={"rgb(" +
        channel(162, 255) +
        "," +
        channel(189, 222) +
        "," +
        channel(187, 188) +
        ")"}
      fill-opacity={0.74 + 0.26 * cooked}
      stroke="#705c50"
    />
    <path
      d="M-9 -10 Q-4 -11 -2 -5 M-1 -13 Q4 -12 5 -5 M8 -11 Q11 -8 10 -3 M15 -3 Q14 1 11 2 M13 5 Q11 8 8 7 M6 10 l-2 -1"
      stroke={"rgb(" +
        channel(106, 223) +
        "," +
        channel(135, 139) +
        "," +
        channel(141, 105) +
        ")"}
      stroke-width="2.3"
      fill="none"
    />
    <path
      d="M-11 -4 Q-10 -9 -6 -10 M1 -11 l2 1"
      fill="none"
      stroke="#fff1d9"
      stroke-width="1.8"
    />
  {:else if kind === "onion"}
    <path
      d="M-5 -1 Q-5 -4 0 -4 Q5 -4 6 -1 L5 2 Q4 5 -2 4 Q-5 3 -5 -1Z"
      fill="#7eae66"
      stroke="#455a3b"
    />
    <ellipse
      cx="0.2"
      cy="-1"
      rx="4.9"
      ry="2.6"
      fill="#cce3a0"
      stroke="#557546"
      stroke-width="1.1"
    />
    <ellipse cx="0.2" cy="-1" rx="2" ry="1.1" fill="#698c53" stroke="none" />
  {:else if kind === "sprout"}
    <path
      d="M-15 6 C-8 7 -9 1 -1 1 S9 3 12 -6"
      fill="none"
      stroke="#968772"
      stroke-width="3.7"
    />
    <path
      d="M-15 6 C-8 7 -9 1 -1 1 S9 3 12 -6"
      fill="none"
      stroke="#f7edcc"
      stroke-width="2.4"
    />
    <ellipse
      cx="12"
      cy="-6"
      rx="3.6"
      ry="2.1"
      transform="rotate(-33 12 -6)"
      fill="#e6c967"
      stroke="#9a8547"
      stroke-width="1.1"
    />
  {:else if kind === "peanut"}
    <path
      d="M-4 0 Q-3 -4 1 -3 Q5 -2 4 1 Q3 4 -1 3 Q-5 3 -4 0Z"
      fill="#e5b577"
      stroke="#92613f"
      stroke-width="1.2"
    />
    <path
      d="M-2 1 Q0 -1 2 -1"
      fill="none"
      stroke="#fff0b5"
      stroke-width="1.2"
    />
  {:else if kind === "coriander"}
    <path d="M-5 5 L0 0" stroke="#657d45" />
    <path
      d="M-2 2 C-6 0 -7 -3 -5 -4 Q-4 -5 -1 -3 Q-4 -8 0 -8 Q3 -8 3 -4 Q7 -8 8 -5 Q9 -2 4 0 Q9 0 7 3 Q4 6 0 3Z"
      fill="#71a966"
      stroke="#395d3f"
      stroke-width="1.2"
    />
    <path d="M-1 2 L4 -3" stroke="#b0ce85" fill="none" stroke-width="1" />
  {:else}
    <path
      d="M-16 -3 L14 -9 Q18 2 6 9 Q-8 14 -16 -3Z"
      fill="#609b51"
      stroke="#375541"
    />
    <path
      d="M-15 -4 L14 -9 Q12 3 3 6 Q-6 8 -15 -4Z"
      fill="#dce992"
      stroke="#a3c875"
    />
    <path
      d="M1 -6 l-8 7 M1 -6 L0 4 M2 -6 l5 7 M3 -7 l8 2"
      stroke="#f7f5c2"
      fill="none"
    />
  {/if}
</g>
