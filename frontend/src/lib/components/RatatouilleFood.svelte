<svelte:options namespace="svg" />

<script module lang="ts">
  import { pistoBite } from "./PistoPan.svelte";
  import { onionDie, zucchini } from "./ZucchiniKitchen.svelte";
  import { core, pepperHalf } from "./StuffedPepperFood.svelte";
  /** Vegetables shown whole, cut or in successive batches in the cooking pot. */
  export type Vegetable =
    "eggplant" | "zucchini" | "pepper" | "onion" | "garlic" | "tomato";
  const pepperColors = ["#659351", "#cf5543", "#e6bd4b"];
  const pepperLights = ["#9ec571", "#f28b65", "#f5d875"];
  /** Ingredient and preparation drawings; their motion belongs to the calling step. */
  export { whole, chunk, pepperInterior, towel, shower, tomato, salt };
</script>

{#snippet whole(kind: Vegetable, index = 0)}
  {#if kind === "eggplant"}
    <path
      d="M-48 -7 Q-36 -14 -21 -13 C0 -13 14 -23 34 -20 C61 -16 60 15 37 19 C10 25 -15 5 -34 4 Q-46 5 -48 -7Z"
      fill="#79516e"
    />
    <path
      d="M-22 -8 Q-9 -7 10 -14 Q25 -19 36 -15"
      fill="none"
      stroke="#b58ba5"
      stroke-width="3"
    />
    <path
      d="M-53 -14 l7 1 4 5 10 -1 -4 5 8 4 -11 -1 4 5 -11 -5 -5 -4Z"
      fill="#73935b"
    />
  {:else if kind === "zucchini"}
    <g transform="translate(-45 0)">{@render zucchini()}</g>
  {:else if kind === "pepper"}
    <path
      d="M-30 -17 Q-23 -29 -9 -24 Q-1 -23 4 -26 Q19 -33 29 -24 Q43 -27 47 -14 Q54 0 42 17 Q34 29 24 24 Q13 31 2 23 Q-8 29 -21 19 Q-36 8 -30 -17Z"
      fill={pepperColors[index % 3]}
    />
    <path
      d="M-13 -16 Q-23 -2 -12 12 M8 -19 Q1 -6 4 8 M31 -21 Q39 -17 38 -9"
      fill="none"
      stroke={pepperLights[index % 3]}
      stroke-width="3.4"
    />
    <path
      d="M-23 -10 Q-34 -11 -41 -23 L-45 -19 Q-40 -7 -28 -4 L-19 1 -21 -6 -13 -10Z"
      fill="#648854"
    />
  {:else if kind === "garlic"}
    <path
      d="M-21 7 Q-24 -9 -11 -16 Q-3 -21 -5 -29 Q12 -23 17 -13 Q26 0 17 10 Q5 19 -13 15Z"
      fill="#fcf0cf"
    />
    <path
      d="M-16 7 Q-16 -6 -6 -13 M-5 12 Q6 7 11 -7"
      fill="none"
      stroke="#d7be92"
    />
  {:else if kind === "tomato"}
    {@render tomato(0)}
  {/if}
{/snippet}

{#snippet pepperInterior(id: string, index: number, lift: number)}
  <g
    style:filter={index % 3 === 1
      ? "hue-rotate(-79deg) saturate(1.7)"
      : index % 3 === 2
        ? "hue-rotate(-38deg) saturate(1.6)"
        : undefined}
  >
    {@render pepperHalf(id)}
  </g>
  {#if lift < 1}
    <g
      transform="translate({-22 * lift} {-53 * lift}) rotate({-27 * lift})"
      opacity={1 - lift}>{@render core()}</g
    >
  {/if}
{/snippet}

{#snippet tomato(peeled: number)}
  <path
    d="M-26 -8 C-24 -22 -12 -24 -2 -20 Q6 -24 17 -20 C36 -14 33 8 22 17 Q12 25 0 20 Q-12 25 -24 11 Q-31 2 -26 -8Z"
    fill={peeled ? "#efa385" : "#cb513e"}
  />
  <path
    d="M-20 -7 Q-16 -17 -7 -16 M15 -14 Q24 -12 24 -4"
    stroke={peeled ? "#fac6a1" : "#ed8e66"}
    fill="none"
    stroke-width="2.5"
  />
  <path d="M-5 -16 q6 -5 12 -1" stroke="#a54639" fill="none" />
{/snippet}

{#snippet chunk(kind: Vegetable, index = 0, soft = 0)}
  {#if kind === "eggplant"}
    {@render pistoBite("aubergine")}
  {:else if kind === "zucchini" || kind === "pepper"}
    {@const pepper = kind === "pepper"}
    <path
      d="M-9 -4 L-3 -8 L8 -5 L8 3 L2 7 L-9 4Z"
      fill={pepper ? pepperColors[index % 3] : "#51815a"}
      stroke-width="1.3"
    />
    <path
      d="M-9 -4 L-3 -8 L8 -5 L2 0Z"
      fill={pepper ? pepperLights[index % 3] : "#d8e6ab"}
      stroke-width="1.1"
    />
    <path
      d="M2 0v5"
      fill="none"
      stroke={pepper ? pepperLights[index % 3] : "#a9c588"}
      stroke-width="1.4"
    />
  {:else if kind === "onion"}
    <g opacity={1 - 0.24 * soft}>{@render onionDie()}</g>
  {:else}
    {@render pistoBite(kind)}
  {/if}
{/snippet}

{#snippet towel(wet: number)}
  <path
    d="M-56 -17 l13 -4 87 5 14 30 -10 3 -91 -4Z"
    fill="#f2ead5"
    stroke="#bab49c"
  />
  <path
    d="M-50 -13 l8 23 m-1 -24 7 24 M43 -11 l8 20"
    fill="none"
    stroke="#c6a593"
    stroke-width="2.4"
  />
  <path
    d="M-23 -8 q8 -3 13 3 q5 -2 9 2 q-3 5 -10 3 q-10 5 -16 -2Z M11 3 q7 -5 14 -2 q3 4 -1 6 q-10 3 -13 -4Z"
    fill="#c7c4a6"
    stroke="none"
    opacity={wet}
  />
{/snippet}

{#snippet shower(x: number, y: number, length: number, water: number)}
  <g transform="translate({x} {y})" stroke-width="2">
    <path
      d="M-39 -11 h29 q12 0 12 12 v8 h-10 v-9 q0 -2 -4 -2 h-27Z"
      fill="#a8b9b8"
    />
    <path d="M-34 -8 h20" fill="none" stroke="#e1e9de" />
    <g fill="none" stroke="#88c1cd" opacity={water} stroke-width="2.8">
      <path
        d="M-7 12 q-1 {length * 0.4} -7 {length} M-3 12 v{length +
          3} M1 12 q1 {length * 0.4} 7 {length}"
      />
    </g>
  </g>
{/snippet}

{#snippet salt(x: number, y: number, t: number, pepper = false)}
  <g
    transform="translate({x} {y}) rotate({94 + 8 * Math.sin(t * 20)})"
    opacity={Math.min(1, t * 12, (1 - t) * 12)}
  >
    <rect
      x="-9"
      y="-29"
      width="18"
      height="27"
      rx="4"
      fill={pepper ? "#ad9678" : "#ebe8d5"}
    />
    <rect x="-10" y="-6" width="20" height="7" rx="2" fill="#93a3a2" />
  </g>
{/snippet}
