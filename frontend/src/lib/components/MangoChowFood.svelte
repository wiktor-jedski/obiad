<svelte:options namespace="svg" />

<script module lang="ts">
  import { bowl } from "./ZucchiniKitchen.svelte";
  import { ring } from "./PotatoSaladFood.svelte";

  export { mango, die, dish, bite, garnish, onion, leaves, bonnet, bonnetCap };
  export const cheek =
    "M-56 4 C-53 -11 -34 -22 -12 -26 C9 -30 36 -27 49 -14 C61 -1 56 13 40 22 C25 30 1 32 -17 25 C-31 20 -43 11 -52 10 Q-58 10 -56 4Z";
  // Rows follow the curved silhouette of the fruit, back to front in the bowl.
  export const pile = [
    [-32, -12],
    [-14, -15],
    [4, -17],
    [22, -14],
    [40, -10],
    [-45, -4],
    [-27, -2],
    [-8, -5],
    [11, -6],
    [30, -2],
    [47, -1],
    [-29, 6],
    [-10, 7],
    [10, 5],
    [29, 7],
  ];
</script>

{#snippet mango()}
  <path d={cheek} fill="#ffb72e" stroke="#995a20" stroke-width="2.1" />
  <path
    d="M-48 5 Q-40 -10 -10 -19 Q20 -28 40 -15 M14 23 q13 0 23 -6"
    fill="none"
    stroke="#ffdf70"
    stroke-width="3.4"
  />
  <path
    d="M-30 6 q12 9 22 10 m5 -21 15 -4 m9 16 11 -4"
    stroke="#eda02d"
    stroke-width="1.6"
    fill="none"
  />
{/snippet}

{#snippet die(i: number)}
  <g
    transform="rotate({((i * 13) % 23) - 11})"
    stroke="#a96824"
    stroke-width="1.15"
  >
    <path d="M-9 -5 l8 -4 10 3 -7 5Z" fill={i % 3 ? "#ffcf52" : "#ffda70"} />
    <path d="M-9 -5 l11 4 0 9 -10 -4Z" fill={i % 4 ? "#ffb329" : "#f6a725"} />
    <path d="M2 -1 l7 -5 0 9 -7 5Z" fill="#eb9422" />
    <path d="M-5 -5 l4 -1" stroke="#fff0a7" stroke-width="1.2" />
  </g>
{/snippet}

{#snippet garnish(kind: number, i: number)}
  {#if kind === 0}
    {@render ring(i)}
  {:else if kind === 1}
    <path
      d="M-4 0 l2 -2 1 -2 2 2 3 -1 -1 3 -3 2Z"
      fill={i % 2 ? "#41834c" : "#6aab55"}
      stroke="#345e36"
      stroke-width=".7"
    />
  {:else if kind === 2}
    <path
      d="M-2 -3 l2 -2 2 2 -1 2 -3 0Z M-1 2 l3 -1 1 2 -2 2 -3 -1Z"
      fill={i % 2 ? "#e64f30" : "#f4753f"}
      stroke="#953e24"
      stroke-width=".75"
    />
  {:else}
    <path
      d="M-3 1 q2 -4 4 -2 l2 -1"
      fill="none"
      stroke="#79a13c"
      stroke-width="1.8"
    />
  {/if}
{/snippet}

{#snippet bite(i: number, stage: number)}
  {@render die(i)}
  {#if stage >= 3}
    <g transform="translate(-2 -5) rotate({13 * i}) scale(.78)"
      >{@render garnish(i % 2, i)}</g
    >
  {/if}
  {#if stage >= 4 && i % 3 !== 1}
    <g transform="translate(4 -4) rotate({7 * i}) scale(.84)"
      >{@render garnish(2, i)}</g
    >
  {/if}
  {#if stage >= 5 && i % 2 === 0}
    <g transform="translate(-3 -2) rotate({17 * i})">{@render garnish(3, i)}</g>
  {/if}
  {#if stage >= 6 && i % 3 !== 1}<path
      d="M-6 -5 l4 -1"
      stroke="#fff4ae"
      stroke-width="1.5"
    />{/if}
  {#if stage >= 7 && i % 2}<circle
      cx="3"
      cy="-4"
      r=".95"
      fill="#53433a"
      stroke="none"
    />{/if}
{/snippet}

{#snippet dish(stage: number)}
  {@render bowl()}
  {#if stage >= 6}<ellipse
      cy="1"
      rx="54"
      ry="9"
      fill="#c6b569"
      stroke="none"
    />{/if}
  {#each pile as pos, i (pos)}
    <g transform="translate({pos[0]} {pos[1]})">{@render bite(i, stage)}</g>
  {/each}
{/snippet}

{#snippet onion()}
  <path
    d="M-48 4 Q-56 2 -49 -4 Q-42 -8 -29 -5 L-3 -5 L6 3 Q-19 2 -31 5 Q-41 10 -48 4Z"
    fill="#e9e9bf"
    stroke="#788b52"
  />
  <path
    d="M-19 -5 Q-2 -10 19 -12 L51 -15 Q37 -8 19 -7 L-4 -1Z"
    fill="#5d9c47"
    stroke="#426e3e"
  />
  <path
    d="M-9 -3 Q6 -5 26 -6 L55 -4 Q40 -1 22 -1 L-3 3Z"
    fill="#80ad4c"
    stroke="#497a3b"
  />
  <path
    d="M-4 0 Q12 -2 32 2 L51 7 Q35 5 18 5 L-2 4Z"
    fill="#46844b"
    stroke="#395f3e"
  />
  <path d="M-44 -1 q5 -2 14 -1" stroke="#fff9de" fill="none" />
{/snippet}

{#snippet leaves()}
  <g fill="none" stroke="#5d8a47" stroke-width="2.1"
    ><path d="M-38 7 Q-11 5 27 -9 M-30 8 Q-1 8 24 6 M-23 6 L-1 -9" /></g
  >
  {#each [[-16, 3, -42], [-6, -4, -30], [3, 4, 91], [13, -7, 15], [24, 4, 100], [26, -10, 61]] as l (l)}
    <g transform="translate({l[0]} {l[1]}) rotate({l[2]})">
      <path
        d="M0 4 Q-11 3 -9 -2 Q-15 -7 -8 -8 Q-8 -14 -3 -12 Q0 -17 3 -11 Q9 -13 8 -7 Q14 -6 8 -1 Q7 4 0 4Z"
        fill="#4c9450"
        stroke="#37663e"
        stroke-width="1.4"
      />
      <path
        d="M0 4 L-1 -8 m1 8 -5 -4 m5 2 4 -4"
        fill="none"
        stroke="#96bd6a"
        stroke-width="1"
      />
    </g>
  {/each}
{/snippet}

{#snippet bonnet()}
  <path
    d="M-5 -11 Q-17 -17 -21 -7 Q-31 -5 -26 6 Q-25 16 -14 13 Q-8 22 0 16 Q8 21 15 13 Q28 15 27 4 Q31 -6 18 -9 Q13 -16 3 -10Z"
    fill="#ed5830"
    stroke="#963a27"
  />
  <path
    d="M-18 7 q-3 -6 2 -11 M-9 12 q-5 -8 -1 -15 M4 13 Q8 6 6 -3 M15 8 q3 -4 2 -8"
    fill="none"
    stroke="#ff9454"
    stroke-width="2.4"
  />
{/snippet}

{#snippet bonnetCap()}
  <path
    d="M-3 -10 Q-4 -17 3 -22 L8 -21 Q1 -15 2 -9Z"
    fill="#547d39"
    stroke="#395930"
  />
  <path
    d="M-9 -10 l7 -3 7 3 -6 2Z"
    fill="#688e3c"
    stroke="#537337"
    stroke-width="1"
  />
{/snippet}
