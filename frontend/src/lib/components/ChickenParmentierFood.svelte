<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  import { chickenStrip, aromatic } from "./AjiFood.svelte";
  import { carrotDie } from "./PoultryHeartGoulashFood.svelte";
  import { garnish } from "./PotatoSaladFood.svelte";
  import { bite } from "./StuffedPepperFood.svelte";
  export { shallot, shallotFace, oliveFace, piece, ragout };
  export type Kind =
    | "shallot"
    | "carrot"
    | "celery"
    | "garlic"
    | "tomato"
    | "chicken"
    | "olive"
    | "parsley";
  const vegetables: Kind[] = [
    "shallot",
    "carrot",
    "celery",
    "carrot",
    "celery",
  ];
  const meat: Kind[] = [
    "chicken",
    "chicken",
    "olive",
    "chicken",
    "parsley",
    "parsley",
  ];
  export const veg = sites(35).map((s) => ({
    ...s,
    kind: vegetables[s.i % 5],
  }));
  export const garlic = sites(13);
  export const tomatoes = sites(18);
  export const additions = sites(48).map((s) => ({
    ...s,
    kind: meat[s.i % 6],
  }));
  export const stew = "#a94d31";
</script>

{#snippet shallot(skin = false)}
  <path
    d="M-24 0Q-16 -3 -12 -7Q-2 -15 12 -11Q21 -9 22 -2Q25 6 14 10Q-2 17 -16 6Q-18 3 -24 2Z"
    fill={skin ? "#ab6346" : "#edc9cd"}
    stroke={skin ? "#835538" : "#b4818b"}
    stroke-width="1.3"
  />
  <path
    d="M-17 0Q0 -11 16 -7 M-15 2Q3 -3 18 -1 M-14 3Q4 10 16 5"
    fill="none"
    stroke={skin ? "#dca473" : "#c998a2"}
    stroke-width="1.3"
  />
  {#if skin}<path
      d="M20 -3l5 -3m-4 5 5 -1m-4 4 4 2"
      stroke="#99724c"
      stroke-width="1.2"
    />{/if}
{/snippet}
{#snippet shallotFace(soft = 0)}
  <path
    d="M-23 0 Q-8 -7 4 -8 Q17 -9 22 -2 Q24 4 13 7 Q-4 12 -23 0Z"
    fill={`hsl(${mix(344, 43, soft)} 50% ${mix(90, 78, soft)}%)`}
    stroke={soft ? "#b49668" : "#b5838e"}
    stroke-width="1.2"
  />
  <path
    d="M-18 0Q4 -8 16 -3 M-15 1Q3 6 16 2 M-12 0Q3 -3 11 -1"
    fill="none"
    stroke={soft ? "#c5ad7f" : "#cd9ba7"}
    stroke-width="1.05"
  />
{/snippet}
{#snippet oliveFace()}
  <ellipse
    rx="7.8"
    ry="10"
    fill="#675260"
    stroke="#332a35"
    stroke-width="1.4"
  /><ellipse
    cy=".1"
    rx="3.5"
    ry="6"
    fill="#392e37"
    stroke="#89777e"
    stroke-width="1.05"
  /><path
    d="M-5 -3q.7 -3.1 3.3 -4.1"
    stroke="#a9989f"
    stroke-width="1"
    fill="none"
  />
{/snippet}
{#snippet piece(kind: Kind, soft = 1)}
  {#if kind === "shallot"}<g transform="scale(.60 .64)"
      >{@render shallotFace(soft)}</g
    >
  {:else if kind === "carrot"}<g transform="scale(.91 .77)"
      >{@render carrotDie()}</g
    >
  {:else if kind === "celery"}<path
      d="M-7 -2q3 2 6 0q4 -3 6 -2l1 5q-5 5 -12 3Z"
      fill={soft ? "#aab271" : "#c2d78e"}
      stroke="#81925b"
      stroke-width="1.1"
    /><path
      d="M-5 -.4q4 2 9 -1"
      fill="none"
      stroke="#e1e6af"
      stroke-width="1.15"
    />
  {:else if kind === "garlic"}{@render aromatic(2)}
  {:else if kind === "tomato"}<g transform="scale(.69 .61)"
      >{@render bite("tomato")}</g
    >
  {:else if kind === "chicken"}<g transform="scale(.77 .71)"
      >{@render chickenStrip()}</g
    >
  {:else if kind === "olive"}<g transform="rotate(50) scale(.73 .72)"
      >{@render oliveFace()}</g
    >
  {:else}<g transform="scale(.78)">{@render garnish(1)}</g>{/if}
{/snippet}

<!-- Origin is the centre of the large pan; the same shapes are spooned into the baker. -->
{#snippet ragout(level: number, reduced: number)}
  {#if level > 0}
    <g
      transform="translate({-21 * (1 - level)} {2 * reduced}) scale({Math.sqrt(
        level,
      )})"
    >
      <ellipse
        rx={91 - 4 * reduced}
        ry={23 - 3 * reduced}
        fill={`hsl(${11 + 3 * reduced} ${60 - 5 * reduced}% ${52 - 9 * reduced}%)`}
        stroke="#a34e32"
        stroke-width="1.4"
      />
      <path
        d="M-79 -1q8 -5 19 -6m-3 15q14 6 29 6m14 -29q10 -3 21 -3m36 32q17 -1 28 -5m-6 -19 13 3"
        fill="none"
        stroke="#e98d5c"
        stroke-width="2"
      />
      <path
        d="M-55 -4q11 -5 22 -3m19 15q20 4 33 -1m17 -11q9 -1 15 1"
        fill="none"
        stroke="#813e2d"
        stroke-width="2.3"
        opacity={0.55 * reduced}
      />
    </g>
  {/if}
{/snippet}
