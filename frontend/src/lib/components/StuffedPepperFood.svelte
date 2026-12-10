<svelte:options namespace="svg" />

<script module lang="ts">
  export { pepperDefs, pepperHalf, core, bite, spoon, leaf };
  export type Bite =
    "quinoa" | "bean" | "corn" | "tomato" | "onion" | "garlic" | "cheese";

  export function ease(t: number, start = 0, end = 1) {
    const n = Math.max(0, Math.min(1, (t - start) / (end - start)));
    return n * n * (3 - 2 * n);
  }

  const cavity =
    "M-38 -1 C-41 -16 -32 -22 -23 -18 Q-14 -12 -5 -16 C9 -20 21 -14 32 -13 Q48 -10 43 -1 Q40 5 43 9 Q43 17 28 15 Q16 13 6 17 Q-6 21 -17 15 Q-36 23 -40 11 Q-42 5 -38 -1Z";
</script>

{#snippet bite(kind: Bite)}
  <g stroke-width="1.2" stroke-linejoin="round">
    {#if kind === "bean"}
      <path
        d="M-6 -1 C-6 -7 3 -7 6 -3 C9 1 4 6 0 5 Q-2 5 -2 3 Q-1 1 -4 2 Q-6 3 -6 -1Z"
        fill="#382e40"
        stroke="#201e29"
      />
      <path d="M-3 -2 Q-1 -5 2 -4" fill="none" stroke="#958298" />
    {:else if kind === "quinoa"}
      <g fill="#f4d89b" stroke="#9a6535" stroke-width="0.9">
        <ellipse cx="-3" cy="0" rx="3.1" ry="2.5" />
        <ellipse cx="2" cy="-2" rx="3" ry="2.4" />
        <ellipse cx="2" cy="2.6" rx="2.8" ry="2.3" />
      </g>
      <path d="M-5 0 q0 2 3 1 M1 -3 q-1 2 2 2" stroke="#ffedbc" fill="none" />
    {:else if kind === "corn"}
      <path
        d="M-4 -3 Q-2 -6 3 -4 Q6 -3 5 0 L3 4 Q1 6 -2 3 L-4 0Z"
        fill="#ffd661"
        stroke="#956727"
      />
      <path d="M-2 -3 l4 0" stroke="#fff1aa" />
    {:else if kind === "tomato"}
      <path
        d="M-6 -3 L1 -6 L6 -2 L4 4 L-2 5 L-6 2Z"
        fill="#e56c50"
        stroke="#8e3b2e"
      />
      <path d="M-5 -2 L1 -3 L5 -2 M0 -1 L-1 3" stroke="#f89b71" fill="none" />
    {:else if kind === "onion"}
      <path d="M-4 -4 L3 -3 L5 1 L2 4 L-5 2Z" fill="#ede4b4" stroke="#a18e63" />
      <path d="M-2 -2 l4 1" stroke="#fff3c9" />
    {:else if kind === "garlic"}
      <path
        d="M-3 -1 L1 -3 L3 -1 L2 2 L-2 2Z"
        fill="#fff2cb"
        stroke="#aa916b"
      />
    {:else}
      <path
        d="M-6 2 L0 -2 L6 -3"
        fill="none"
        stroke="#f9d275"
        stroke-width="2.8"
        stroke-linecap="round"
      />
    {/if}
  </g>
{/snippet}

{#snippet leaf()}
  <path
    d="M-6 4 L-1 0 Q-8 0 -8 -4 Q-5 -6 -2 -4 Q-4 -9 0 -9 Q4 -9 3 -5 Q7 -9 9 -5 Q11 -1 5 1 Q8 4 4 6 Q0 7 -1 2Z"
    fill="#78b368"
    stroke="#385b3d"
    stroke-width="1.5"
  />
{/snippet}

{#snippet pepperDefs(id: string)}
  <defs>
    <clipPath id="{id}-cavity"><path d={cavity} /></clipPath>
    <pattern
      id="{id}-filling"
      width="30"
      height="22"
      patternUnits="userSpaceOnUse"
    >
      <rect width="30" height="22" fill="#be8d57" stroke="none" />
      <g transform="translate(6 7) rotate(-20) scale(.84)"
        >{@render bite("bean")}</g
      >
      <g transform="translate(21 5) scale(.8)">{@render bite("tomato")}</g>
      <g transform="translate(12 16) scale(.8)">{@render bite("corn")}</g>
      <g transform="translate(25 16) scale(.76)">{@render bite("quinoa")}</g>
      <g transform="translate(2 18) scale(.52)">{@render bite("quinoa")}</g>
    </pattern>
  </defs>
{/snippet}

{#snippet core()}
  <!-- Stem, placenta and attached seeds lift out together. -->
  <path
    d="M-33 -5 Q-44 -4 -55 -13 L-59 -9 Q-51 1 -33 4Z"
    fill="#698347"
    stroke="#394c32"
  />
  <path
    d="M-35 -7 Q-26 -16 -16 -9 L-9 -4 L4 -9 L2 -4 L-9 1 L8 7 L4 11 L-14 6 Q-27 16 -35 8Z"
    fill="#dad48f"
    stroke="#9b9a62"
    stroke-width="1.4"
  />
  <g fill="#fff0ad" stroke="#947a50" stroke-width="1">
    {#each [[-26, -7], [-31, 1], [-21, -2], [-17, 4], [-23, 8], [-12, -5], [-8, 3]] as [x, y] (x)}
      <ellipse
        cx={x}
        cy={y}
        rx="3.2"
        ry="2.2"
        transform="rotate(-24 {x} {y})"
      />
    {/each}
  </g>
{/snippet}

{#snippet pepperHalf(
  id: string,
  roast = 0,
  filling = 0,
  cheese = 0,
  melt = 0,
  herb = 0,
)}
  <g stroke="#344c32" stroke-width="2.2" stroke-linejoin="round">
    <path
      d="M-48 -7 C-51 -25 -39 -34 -25 -27 Q-16 -21 -5 -25 C11 -29 23 -21 37 -21 Q55 -20 54 -5 Q52 1 54 7 C59 24 43 31 28 27 Q15 25 4 30 Q-7 34 -19 26 Q-44 35 -49 17 Q-53 7 -48 -7Z"
      fill="#568347"
    />
    <path
      d="M-48 -7 C-50 -22 -40 -32 -26 -25 Q-15 -19 -5 -23 C11 -27 23 -19 38 -19 Q55 -17 52 -5 Q48 2 51 7 Q54 23 32 21 Q16 19 4 24 Q-8 29 -19 21 Q-40 30 -46 17 Q-51 9 -48 -7Z"
      fill="#b7d47e"
      stroke="#6c9b5c"
      stroke-width="1.4"
    />
    <path d={cavity} fill="#437044" stroke="#638c51" />
    <path
      d="M-32 8 Q-24 1 -14 4 M-5 11 Q3 8 9 9 M13 -7 Q27 -10 36 -6"
      fill="none"
      stroke="#7da15d"
      stroke-width="2.3"
    />
    <g opacity={roast} fill="none" stroke="#7b713d" stroke-width="2.6">
      <path d="M-45 -12 q-1 -10 8 -12 M3 25 l9 -3 M34 -17 l7 1" />
    </g>
    {#if filling > 0}
      <g clip-path="url(#{id}-cavity)">
        <rect
          x="-45"
          y={21 - 44 * filling}
          width="94"
          height={44 * filling}
          fill="url(#{id}-filling)"
          stroke="none"
        />
        <g opacity={cheese} fill="none" stroke-linecap="round">
          {#each [[-26, -6, 12], [-13, 4, -22], [4, -6, 20], [20, 3, -12], [27, -4, -28], [-25, 9, -12], [4, 10, -8]] as [x, y, a] (x + ":" + y)}
            <path
              transform="translate({x} {y}) rotate({a})"
              d="M-10 2 q7 -4 18 -5"
              stroke="#eebf63"
              stroke-width={3 + 5 * melt}
            />
            <path
              transform="translate({x} {y}) rotate({a})"
              d="M-10 1 q7 -4 18 -5"
              stroke="#ffe29b"
              stroke-width={2 + 3.4 * melt}
            />
          {/each}
        </g>
        <g opacity={herb}>
          <g transform="translate(-12 -3) scale(.76)">{@render leaf()}</g>
          <g transform="translate(18 7) rotate(40) scale(.58)"
            >{@render leaf()}</g
          >
        </g>
      </g>
    {/if}
  </g>
{/snippet}

{#snippet spoon()}
  <!-- Bowl centre is the transfer point; the handle trails up and right. -->
  <path
    d="M6 -4 L49 -54 Q54 -59 58 -55 Q62 -51 57 -46 L14 0Z"
    fill="#aabdc0"
    stroke="#495d63"
    stroke-width="2"
  />
  <ellipse
    rx="16"
    ry="9"
    transform="rotate(-18)"
    fill="#bdd0ce"
    stroke="#4b6063"
    stroke-width="2"
  />
  <path d="M-11 2 Q-8 -6 3 -6" fill="none" stroke="#e5f1ed" stroke-width="2" />
{/snippet}
