<svelte:options namespace="svg" />

<script module lang="ts">
  import { bone } from "./AjiFood.svelte";
  import { roast, carrot } from "./BeefStewFood.svelte";
  import { sprig } from "./ChickenCouscousFood.svelte";
  import { onionHalf } from "./MejadraOnion.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  export {
    leg,
    beef,
    lobe,
    root,
    leek,
    herbs,
    onion,
    peel,
    chunk,
    mince,
    cookedDie,
  };
  export const grain = sites(55);
  export const stockColor = "#dfb665";
</script>

<!-- The bone, muscle and skin stay separate so the cooked leg can be pulled apart. -->
{#snippet leg(cooked = 0, boned = 0, skinned = 0)}
  <g
    transform="translate({15 + 23 * boned} {-4 -
      31 * boned}) rotate(-14) scale(1.05 .72)">{@render bone()}</g
  >
  <g transform="translate({-22 * boned} {7 * boned})">
    <path
      d="M-36 11 C-49 -1 -43 -18 -27 -22 Q-14 -28 -3 -20 Q6 -14 14 -14 L26 -17 Q34 -13 29 -6 Q14 -2 8 8 Q3 19 -15 21 Q-29 24 -36 11Z"
      fill={`hsl(${13 + 17 * cooked} ${48 - 14 * cooked}% ${75 - 6 * cooked}%)`}
      stroke="#986c56"
    />
    <path
      d="M-35 3 q9 -16 25 -15 M-26 13 Q-12 -2 3 -5 M-12 13 q9 -11 18 -13"
      fill="none"
      stroke={cooked ? "#ebd4aa" : "#f0b5a2"}
      stroke-width="2.4"
    />
  </g>
  <g
    transform="translate({-17 * boned - 62 * skinned} {3 * boned -
      5 * skinned}) rotate({-24 * skinned} -22 -12)"
  >
    <path
      d="M-41 -2 Q-43 -17 -28 -23 Q-18 -29 -5 -21 Q7 -13 17 -16 Q10 -8 -2 -6 Q-9 -4 -16 -6 Q-30 -13 -36 2Z"
      fill={cooked ? "#e5cc98" : "#efd5b6"}
      stroke="#b29370"
      stroke-width="1.5"
    />
    <path
      d="M-36 -12 q7 -7 16 -7 m5 0 4 2 M-28 -13 l1 1 m5 -4 1 1 m7 1 1 1"
      stroke="#c2a079"
      stroke-width="1.4"
      fill="none"
    />
  </g>
{/snippet}
{#snippet beef(cooked = 0)}
  {#if cooked < 1}<g transform="scale(.43 .58) translate(-158 -116)"
      >{@render roast()}</g
    >{/if}
  {#if cooked > 0}<g opacity={cooked}>
      <path
        d="M-34 -8 Q-31 -18 -8 -15 Q9 -19 25 -12 L34 -6 L33 8 Q21 18 2 14 Q-20 18 -32 10Z"
        fill="#927357"
        stroke="#67503c"
      />
      <path
        d="M-34 -9 Q-24 -20 -6 -15 Q13 -20 29 -11 Q38 -4 25 3 Q7 9 -10 6 Q-28 10 -34 -3Z"
        fill="#b49370"
        stroke="#83684f"
      />
      <path
        d="M-26 -7 q8 -6 15 -4 m-9 12 q12 -9 24 -9 m-2 9 q11 -8 19 -7"
        stroke="#debf96"
        stroke-width="1.7"
        fill="none"
      />
    </g>{/if}
{/snippet}
{#snippet lobe()}<path
    d="M-44 -9 Q-53 -13 -57 -4 Q-65 3 -59 9 Q-53 17 -43 13 L-38 7 Q-44 1 -40 -6Z"
    fill="#f7e1b4"
    stroke="#b99672"
  /><path
    d="M-54 1 q3 -4 6 -4 m-9 10 5 1"
    stroke="#d8bc8d"
    fill="none"
    stroke-width="1.5"
  />{/snippet}

<!-- Prepared root outlines run left-to-right for vertical chopping passes. -->
{#snippet root(kind: number, bare = 0)}
  {#if kind === 0}<g transform="scale(.61 .8)">{@render carrot()}</g>
  {:else if kind === 1}<path
      d="M0 2 Q24 -3 50 -11 Q65 -17 78 -12 Q89 -9 85 1 Q81 13 70 12 Q28 6 0 2Z"
      fill="#efe4c0"
      stroke="#a58e63"
      stroke-width="1.6"
    /><path
      d="M13 1 Q42 -4 71 -10 M42 -1 l3 2 m21 5 3 -4"
      stroke="#c5af82"
      fill="none"
      stroke-width="1.6"
    /><ellipse
      cx="78"
      cy="-1"
      rx="6"
      ry="10"
      fill="#f6edce"
      stroke="#c1ac80"
      stroke-width="1.2"
    />
  {:else}<path
      d="M1 8 Q4 -8 25 -19 Q36 -25 50 -24 L82 1 Q66 17 42 17 Q18 18 1 8Z"
      fill="#e9dfbc"
      stroke="#a38c66"
    /><path
      d="M1 8 Q37 18 69 -4 L82 1 Q66 18 41 18 Q13 18 1 8Z"
      fill={bare ? "#f3e7c7" : "#b6a37a"}
      stroke="#ac976c"
    /><path
      d="M15 5 q17 -3 32 -16 M28 7 l6 -2 m16 -13 4 -1"
      stroke="#c8ba91"
      fill="none"
      stroke-width="1.5"
    />{/if}
  {#if kind !== 2 && bare < 1}<path
      d="M8 1 Q48 -5 72 -11 M28 4 l5 .7 m11 -8 4 -.6 m14 8 4 -.8"
      stroke={kind ? "#a6956e" : "#c57539"}
      stroke-width="2.1"
      fill="none"
      opacity={1 - bare}
    />{/if}
{/snippet}
{#snippet chunk(kind: number)}
  <path
    d="M-11 -5 L-3 -10 L11 -6 L13 3 L4 9 L-10 5Z"
    fill={["#e79948", "#e4d4a9", "#d6c59c"][kind]}
    stroke={["#b3783f", "#ae9a70", "#ac986e"][kind]}
    stroke-width="1.5"
  />
  <path
    d="M-11 -5 Q-11 -11 -4 -11 Q3 -12 4 -6 Q4 0 -2 2 Q-10 2 -11 -5Z"
    fill={["#ffb967", "#f4eacb", "#eee3c5"][kind]}
    stroke={["#c98749", "#bdac80", "#b3a075"][kind]}
    stroke-width="1"
  />
{/snippet}
{#snippet leek()}
  <path
    d="M-30 -3 l30 -3 18 -4 14 2 -15 9 -15 6 -30 0Z"
    fill="#9cb976"
    stroke="#688558"
  /><path
    d="M-29 -3 Q-15 -4 -2 -6 L12 -8 1 5 -29 7Z"
    fill="#edf0c9"
    stroke="#94a478"
    stroke-width="1.2"
  /><ellipse
    cx="-29"
    cy="2"
    rx="4"
    ry="5.1"
    fill="#c7d7a2"
    stroke="#91a26e"
  /><path
    d="M-10 1 Q14 -4 24 -8 M6 2 l18 -8"
    stroke="#74965c"
    fill="none"
    stroke-width="1.2"
  />
{/snippet}
{#snippet herbs(lovage = false)}
  {#if lovage}<g stroke="#466b44" stroke-width="1.5"
      ><path d="M-29 8 q28 -9 54 -13 m-42 9 8 -13 m5 9 10 7" fill="none" /><path
        d="M-11 -7 q3 -12 12 -15 l-1 6 3 -1 q-3 10 -14 10Z M0 -2 Q13 -14 24 -13 l-4 4 5 1 q-9 8 -25 6Z M-1 0 q12 -2 22 8 l-6 0 1 3 Q6 11 -1 0Z"
        fill="#82a864"
      /></g
    >
  {:else}{@render sprig()}{/if}
{/snippet}
{#snippet peel(i: number)}<g transform="rotate({i * 11 - 10})"
    ><path
      d="M-15 -4 Q-9 -15 -3 -8 L2 -12 Q1 -4 13 -1 L17 7 Q0 5 -6 10 Q-14 8 -15 -4Z"
      fill={i % 2 ? "#b77846" : "#cc9157"}
      stroke="#98643f"
      stroke-width="1.3"
    /><path
      d="M-9 -5 q2 8 15 9"
      fill="none"
      stroke="#e8b17a"
      stroke-width="1.4"
    /></g
  >{/snippet}
{#snippet onion(char = 0, showFace = 0)}
  <g transform="translate(-37 13) scale(1 .74)">{@render onionHalf()}</g>
  {#if char > 0}<path
      d="M-36 12 Q-6 17 36 13 Q22 22 -6 21 Q-29 20 -36 12Z"
      fill="#554334"
      opacity={char}
    />{/if}
  {#if showFace > 0}<g transform="translate(0 11) scale(1 {showFace})"
      ><ellipse rx="36" ry="16" fill="#d5a967" stroke="#8c6637" /><g
        fill="none"
        stroke="#6e4a31"
        stroke-width="3"
        ><ellipse rx="28" ry="11" stroke-dasharray="26 5 41 12" /><ellipse
          rx="18"
          ry="7"
          stroke-dasharray="14 4 24 6"
        /><ellipse rx="8" ry="3" /></g
      ></g
    >{/if}
{/snippet}
{#snippet cookedDie(gold: number)}<path
    d="M-5 -2 L-1 -5 L6 -3 L5 3 L1 5 L-5 3Z"
    fill={`hsl(${45 - 7 * gold} ${55 + 13 * gold}% ${85 - 21 * gold}%)`}
    stroke={gold > 0.55 ? "#ae834f" : "#b5a47a"}
    stroke-width="1.1"
  /><path
    d="M-4 -1 L1 1 5 -2 M1 1 v3"
    stroke="#d2b37a"
    fill="none"
    stroke-width=".8"
  />{/snippet}
{#snippet mince(moist = 0, loosen = 0)}
  <path
    d="M-56 4 Q-61 -3 -50 -8 Q-46 -15 -34 -13 Q-25 -22 -15 -16 Q-4 -23 7 -17 Q18 -23 27 -15 Q42 -17 47 -9 Q61 -8 58 2 Q49 12 30 12 Q10 19 -7 13 Q-36 18 -56 4Z"
    fill={`hsl(29 30% ${mix(54, 41, moist)}%)`}
    stroke="#806247"
    stroke-width="1.8"
  />
  {#each grain as g (g.i)}<path
      d="M-3.1 .8 q1.7 -3.2 4.1 -2.4 l1.8 1.7 -2.4 1.1Z"
      transform="translate({g.x * 52 + loosen * 2 * Math.sin(g.i)} {g.y * 12 -
        1.6}) rotate({g.angle})"
      fill={["#8d6a4e", "#bf9465", "#cc9759", "#b99976", "#725b47"][g.i % 5]}
      stroke="none"
    />{/each}
  {#if moist > 0}<path
      d="M-36 0 q5 -2 9 -.5 m14 -9 9 -.8 m24 13 8 -2"
      fill="none"
      stroke="#d3ab77"
      opacity={moist * 0.87}
      stroke-width="1.8"
    />{/if}
{/snippet}
