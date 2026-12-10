<svelte:options namespace="svg" />

<script module lang="ts">
  type Bite =
    | "onion"
    | "garlic"
    | "pepper"
    | "bay"
    | "thyme"
    | "oregano"
    | "blackPepper"
    | "courgette"
    | "aubergine"
    | "tomato"
    | "salt";
  type Piece = [x: number, y: number, angle: number, kind: Bite];

  /** Ingredient positions shared by the transfer and pan scenes. */
  export const pistoLayers = {
    2: [
      [102, 110, -16, "onion"],
      [125, 103, 16, "onion"],
      [151, 111, -8, "onion"],
      [181, 102, 25, "onion"],
      [201, 116, -24, "onion"],
      [160, 127, 8, "onion"],
      [128, 122, -14, "onion"],
    ],
    4: [
      [119, 113, 22, "garlic"],
      [161, 101, -9, "garlic"],
      [181, 122, -18, "garlic"],
      [142, 120, 14, "garlic"],
    ],
    5: [
      [99, 116, 10, "pepper"],
      [133, 107, -24, "pepper"],
      [169, 109, 19, "pepper"],
      [206, 109, -5, "pepper"],
      [185, 124, -14, "pepper"],
      [137, 126, 17, "pepper"],
    ],
    6: [
      [113, 104, -18, "oregano"],
      [147, 104, 7, "thyme"],
      [185, 114, -24, "bay"],
      [155, 122, 26, "oregano"],
      [128, 117, -18, "blackPepper"],
      [206, 120, 12, "thyme"],
      [117, 124, -8, "blackPepper"],
      [168, 128, -8, "blackPepper"],
    ],
    7: [
      [110, 117, 12, "courgette"],
      [126, 101, -6, "aubergine"],
      [153, 113, -25, "courgette"],
      [169, 101, 16, "aubergine"],
      [197, 116, 18, "courgette"],
      [162, 125, -8, "aubergine"],
      [131, 123, 11, "aubergine"],
    ],
    8: [
      [100, 111, -18, "tomato"],
      [143, 104, 15, "tomato"],
      [175, 117, -10, "tomato"],
      [209, 113, 16, "tomato"],
      [146, 126, 4, "tomato"],
    ],
  } satisfies Record<number, Piece[]>;
  const layerOrder = [2, 4, 5, 6, 7, 8] as const;
  /** Landing positions for the pinch of salt. */
  export const pistoSaltSites = [
    [132, 108],
    [150, 118],
    [168, 112],
    [177, 119],
    [159, 104],
  ];

  /** Moves a piece along the spoon's path across the pan. */
  export function pistoDrift(x: number, y: number, turn: number) {
    return `translate(${(115 - y) * 1.7 * turn} ${(x - 153) * 0.13 * turn})`;
  }
  export { pistoBite, pistoOil };
</script>

<script lang="ts">
  import type { Snippet } from "svelte";

  let {
    stage,
    heat = "low",
    lid = 0,
    children,
    turn = 0,
    tomatoJuice,
  }: {
    stage: number;
    heat?: "off" | "low" | "medium";
    lid?: number;
    children?: Snippet;
    turn?: number;
    tomatoJuice?: number;
  } = $props();
  const soft = $derived(Math.max(0, Math.min(1, stage - 2)));
  const sauce = $derived(tomatoJuice ?? (stage >= 8 ? 1 : 0));
</script>

{#snippet pistoBite(kind: Bite, soft = 0)}
  <g
    stroke="#463329"
    stroke-width="1.4"
    stroke-linejoin="round"
    stroke-linecap="round"
  >
    {#if kind === "onion"}
      <g transform="scale(1 {1 - 0.28 * soft})">
        <path d="M-10 -4 Q-1 1 9 -5 Q7 5 0 7 Q-6 7 -10 -4Z" fill="#fff3d8" />
        <path
          d="M-10 -4 Q-1 1 9 -5 Q7 5 0 7 Q-6 7 -10 -4Z"
          fill="#dbad64"
          opacity={soft}
        />
        <path d="M-6 -1 Q0 6 6 -1" fill="none" stroke="#b89363" />
      </g>
    {:else if kind === "garlic"}
      <path d="M-6 1 Q-5 -5 1 -4 L6 -2 Q5 3 -1 4Z" fill="#fff1bc" />
      <path d="M-2 1 L2 -2" stroke="#cda46b" />
    {:else if kind === "pepper"}
      <path
        d="M-12 0 Q-10 -6 -5 -4 Q0 1 4 -1 L10 -4 L12 0 Q3 7 -3 4 Q-8 0 -9 4Z"
        fill="#d34e36"
      />
      <path d="M-8 -2 Q-5 -3 -1 1 Q4 3 8 -1" stroke="#ff9960" fill="none" />
    {:else if kind === "courgette"}
      <path d="M-10 -3 L10 -3 Q9 6 1 7 Q-6 8 -10 -3Z" fill="#50845b" />
      <path
        d="M-9 -4 Q0 -6 9 -4 Q7 3 0 4 Q-6 3 -9 -4Z"
        fill="#e0e4a1"
        stroke="#587349"
      />
      <path d="M-4 -2 l2 2 M2 -2 l-1 2" fill="none" stroke="#a0a669" />
    {:else if kind === "aubergine"}
      <path d="M-8 -3 L-2 -7 L8 -4 L7 4 L1 7 L-7 3Z" fill="#755166" />
      <path d="M-8 -3 L-2 -7 L8 -4 L1 0Z" fill="#eee0b9" />
      <path d="M1 1 v4" fill="none" stroke="#b38a9b" />
    {:else if kind === "tomato"}
      <path
        d="M-10 3 Q-10 -7 -2 -7 Q5 -7 10 -2 L7 4 Q0 8 -10 3Z"
        fill="#df5944"
      />
      <path
        d="M-7 1 Q-5 -4 -2 -4 L0 2Z M1 -4 L6 -2 L3 1Z"
        fill="#f4a15c"
        stroke="#bb5036"
        stroke-width="0.9"
      />
    {:else if kind === "bay"}
      <path d="M-12 3 Q-9 -7 12 -4 Q7 6 -6 6Z" fill="#8e9e5d" />
      <path
        d="M-14 6 L8 -3 M-4 2 l1 -4 M1 0 l4 2"
        stroke="#516039"
        fill="none"
      />
    {:else if kind === "thyme"}
      <path d="M-7 3 L7 -3" stroke="#758250" fill="none" />
      <path
        d="M-5 2 q-4 -7 1 -5 l2 4 q1 -5 4 -5 l-1 4 q5 -4 6 -2 q0 3 -6 3 q-3 4 -6 1Z"
        stroke="#4d6141"
        fill="#a6af79"
        stroke-width="1"
      />
    {:else if kind === "oregano"}
      <path
        d="M-5 3 Q-8 -5 -1 -3 L1 0 Q2 -6 7 -5 Q8 1 3 2Z"
        fill="#6f975e"
        stroke="#41513a"
        stroke-width="1.1"
      />
    {:else if kind === "blackPepper"}
      <path
        d="M-4 0 l2 -2 2 1 -1 3Z M2 -1 l2 -2 1 2 -2 1Z M2 3 l1 -1 2 1 -1 1Z"
        fill="#392e29"
        stroke="none"
      />
    {:else}
      <path
        d="M-2 0 L0 -2.3 L2.1 0 L0 2Z"
        fill="#fff9e6"
        stroke="#a3977f"
        stroke-width="0.7"
      />
    {/if}
  </g>
{/snippet}

{#snippet pistoOil(amount: number)}
  {#if amount > 0}
    <g transform="translate({140 + 13 * amount} 115) scale({amount})">
      <path
        d="M-63 1 C-65 -6 -40 -11 -16 -10 C6 -9 15 -14 33 -10 C55 -10 69 -4 63 2 Q59 8 36 8 Q17 13 -3 11 Q-14 8 -32 9 Q-57 10 -63 1Z"
        fill="#d5aa42"
        stroke="#806839"
        stroke-width="1.5"
      />
      <path
        d="M-51 -1 Q-40 -6 -25 -6 M26 -7 Q40 -8 49 -4 M10 7 l10 -1"
        stroke="#fff0a5"
        stroke-width="2"
        fill="none"
      />
    </g>
  {/if}
{/snippet}

<g
  stroke="#342d27"
  stroke-width="2.5"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  <!-- Burner and flame sit behind the shallow, flared wall. -->
  <path d="M86 171 H217 L224 177 V181 H81 V177Z" fill="#665d55" />
  <path d="M90 175 H213" fill="none" stroke="#ad9a88" stroke-width="1.6" />
  {#if heat !== "off"}
    {#each [100, 117, 134, 151, 168, 185, 202] as x (x)}
      <g
        transform="translate({x} 172) scale(1 {heat === 'medium'
          ? 1.12
          : 0.57})"
      >
        <path
          d="M-6 0 Q-8 -4 -3 -10 Q0 -13 0 -18 Q6 -13 7 -5 Q7 -1 4 0Z"
          fill="#eb9850"
          stroke-width="1.4"
        />
        <path
          d="M-2 -1 Q-3 -4 2 -10 Q5 -4 3 -1Z"
          fill="#ffe586"
          stroke="none"
        />
      </g>
    {/each}
  {/if}
  <path d="M94 157 h13 v5 H94z M199 157 h13 v5 h-13z" fill="#5c534b" />
  <path
    d="M76 115 Q56 104 46 111 Q40 120 69 125"
    stroke-width="8"
    fill="none"
  />
  <path
    d="M76 115 Q56 104 46 111 Q40 120 69 125"
    stroke="#cd8c63"
    stroke-width="3.4"
    fill="none"
  />
  <path
    d="M227 112 L288 86 Q296 83 299 90 Q301 96 293 99 L233 124Z"
    fill="#b87550"
  />
  <path d="M248 108 l39 -16" stroke="#e6ae77" fill="none" />
  <ellipse
    cx="292"
    cy="92.6"
    rx="3.4"
    ry="2.3"
    fill="#51433a"
    stroke-width="1.3"
  />
  <path
    d="M65 115 Q69 134 84 144 C103 161 190 165 218 145 Q234 136 241 115Z"
    fill="#bc664c"
  />
  <path
    d="M79 131 Q85 144 107 148 M115 150 l8 1"
    fill="none"
    stroke="#edac7e"
    stroke-width="3"
  />
  <path
    d="M172 155 Q203 153 218 142"
    fill="none"
    stroke="#97503e"
    stroke-width="2"
  />
  <ellipse cx="153" cy="115" rx="88" ry="25" fill="#e9b489" />
  <ellipse
    cx="153"
    cy="115"
    rx="83.5"
    ry="20.7"
    fill="#746459"
    stroke-width="1.5"
  />

  {#if stage >= 1}{@render pistoOil(1)}{/if}
  {#if sauce > 0}
    <g transform="translate(153 115) scale({sauce})">
      <path
        d="M-77 -2 C-73 -12 -42 -17 -10 -16 C10 -20 46 -16 60 -10 Q83 -6 77 3 C69 14 34 16 9 17 Q-27 21 -55 12 Q-76 9 -77 -2Z"
        fill="#aa4836"
        stroke="#803d2e"
        stroke-width="1.5"
      />
      <path
        d="M-67 1 l6 2 M-40 -10 q7 -3 12 -2 M24 12 l7 -1 M48 -8 l8 2"
        stroke="#ed9255"
        fill="none"
        stroke-width="2"
      />
    </g>
  {/if}
  {#each layerOrder as layer (layer)}
    {#if stage >= layer}
      {#each pistoLayers[layer] as [x, y, angle, kind] (x)}
        <g
          transform="{pistoDrift(
            x,
            y,
            turn,
          )} translate({x} {y}) rotate({angle})"
        >
          {@render pistoBite(kind, soft)}
        </g>
      {/each}
    {/if}
  {/each}
  {#if stage >= 2 && stage < 3}
    <g opacity={1 - soft}>
      {#each pistoSaltSites as [x, y] (x)}<g transform="translate({x} {y})"
          >{@render pistoBite("salt")}</g
        >{/each}
    </g>
  {/if}
  {@render children?.()}

  {#if lid > 0}
    <g
      transform="translate({72 * (1 - lid)} {-158 * (1 - lid)}) rotate({7 *
        (1 - lid)} 153 115)"
    >
      <path
        d="M65 114 Q80 90 122 83 Q153 77 184 83 Q225 90 241 114 C239 128 198 139 153 139 S68 128 65 114Z"
        fill="#c3d7cc"
        fill-opacity="0.21"
      />
      <path
        d="M70 112 C91 89 210 89 236 112"
        fill="none"
        stroke="#c3c8b9"
        stroke-opacity="0.65"
        stroke-width="1.6"
      />
      <path
        d="M65 113 C72 140 227 146 241 113 L240 119 C224 146 80 144 66 119Z"
        fill="#b7b7a6"
        stroke-width="1.8"
      />
      <path
        d="M85 108 Q97 96 119 91 M126 89 l8 -1"
        fill="none"
        stroke="#e6ebd7"
        stroke-opacity="0.9"
        stroke-width="3"
      />
      <ellipse
        cx="153"
        cy="83"
        rx="12"
        ry="3.2"
        fill="#a99882"
        stroke-width="1.5"
      />
      <path d="M148 82 l-1 -7 h12 l-1 7 Q153 85 148 82Z" fill="#65554a" />
      <path
        d="M141 73 Q141 68 153 68 Q166 68 166 73 Q165 78 153 78 Q143 78 141 73Z"
        fill="#a97550"
      />
      <path
        d="M146 72 q5 -2 10 -1"
        stroke="#deb188"
        stroke-width="1.6"
        fill="none"
      />
    </g>
  {/if}
</g>
