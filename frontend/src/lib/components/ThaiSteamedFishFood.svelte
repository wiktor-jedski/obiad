<svelte:options namespace="svg" />

<script module lang="ts">
  import { bite } from "./StuffedPepperFood.svelte";
  /** The same zest, lime and lengthwise-cut leaves travel from the board to the foil. */
  export { lime, limeHalf, pakDefs, pakQuarter, aromatic };
  const edges = [-27, -10, 0, 10, 27];
</script>

{#snippet lime(zested = 0)}
  <path
    d="M-23 4 Q-23 -11 -13 -18 Q-7 -26 -2 -22 Q17 -27 24 -9 Q31 7 15 18 Q2 26 -13 21 Q-24 18 -23 4Z"
    fill="#77a340"
    stroke="#466638"
  />
  <path
    d="M-16 -5 Q-16 -14 -6 -16 M-12 15 l4 2 M15 -6 l3 5 M15 8 l-2 2"
    fill="none"
    stroke="#bbd578"
    stroke-width="2.4"
  />
  <g opacity={zested} stroke="#eee3a0" fill="none" stroke-width="3"
    ><path
      d="M-13 3 q14 -8 19 -16 M-12 10 q16 -7 25 -21 M-4 14 q15 -9 19 -18"
    /></g
  >
{/snippet}

{#snippet limeHalf(zested = false)}
  <path
    d="M-20 1 Q-20 21 -3 23 Q13 26 20 6 L21 -1Z"
    fill={zested ? "#aab85e" : "#76a141"}
    stroke="#4b703c"
  />
  <ellipse rx="21" ry="13" fill="#e6e9a2" stroke="#729641" stroke-width="2.2" />
  <path
    d="M-16 -2 Q-15 -8 -9 -9 L-3 -1Z M-6 -10 Q-1 -12 7 -10 L1 -2Z M11 -8 Q16 -8 17 -2 L4 0Z M17 2 Q16 7 9 9 L4 2Z M6 10 Q0 12 -7 9 L0 3Z M-11 8 Q-17 6 -17 1 L-3 2Z"
    fill="#c6d878"
    stroke="none"
  />
{/snippet}

{#snippet pakDefs(id: string)}
  <defs>
    <g id="{id}-head">
      <path
        d="M-14 17 Q-13 7 -20 -6 C-34 -25 -20 -43 -8 -34 Q-4 -46 5 -40 Q13 -42 15 -31 C29 -38 30 -13 15 -1 Q12 6 14 17 Q2 25 -14 17Z"
        fill="#4e9154"
        stroke="#365d40"
      />
      <path
        d="M-13 15 Q-10 -2 -19 -20 M-5 17 Q2 -1 -5 -34 M6 19 Q7 1 17 -22"
        stroke="#a8c990"
        fill="none"
        stroke-width="2"
      />
      <path
        d="M-17 12 Q-14 3 -19 -10 Q-13 -6 -10 3 Q-7 -7 -9 -19 Q-3 -15 -3 -1 Q4 -9 5 -22 Q10 -16 7 -4 Q12 -10 18 -14 Q11 1 16 11 Q23 23 3 26 Q-17 27 -17 12Z"
        fill="#dfebbf"
        stroke="#93b087"
      />
      <path
        d="M-11 9 Q-8 17 -9 20 M-2 2 Q-4 12 -1 22 M9 4 Q5 14 7 21"
        stroke="#adc794"
        fill="none"
        stroke-width="1.3"
      />
    </g>
    {#each [0, 1, 2, 3] as n (n)}<clipPath id="{id}-quarter-{n}"
        ><rect
          x={edges[n]}
          y="-46"
          width={edges[n + 1] - edges[n]}
          height="76"
        /></clipPath
      >{/each}
  </defs>
{/snippet}

{#snippet pakQuarter(id: string, n: number)}
  <g clip-path="url(#{id}-quarter-{n})"><use href="#{id}-head" /></g>
{/snippet}

{#snippet aromatic(kind: number)}
  {#if kind === 0}<path
      d="M-3 -2 L1 -3 L4 1 L1 3 L-3 2Z"
      fill="#e8b969"
      stroke="#b58742"
      stroke-width=".8"
    />
  {:else if kind === 1}{@render bite("garlic")}
  {:else if kind === 2}<path
      d="M-3 -1 L1 -3 L3 0 L1 2 L-2 2Z"
      fill="#cf4936"
      stroke="#973a2b"
      stroke-width=".8"
    />
  {:else}<path
      d="M-4 0 q3 -4 5 -2 t4 0"
      fill="none"
      stroke="#79a646"
      stroke-width="1.9"
    />{/if}
{/snippet}
