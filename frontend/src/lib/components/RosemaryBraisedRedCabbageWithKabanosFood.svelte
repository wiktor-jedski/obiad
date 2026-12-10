<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  export { cabbageFace, apple, ribbon, appleChunk, log, bite, juices };
  type Produce = "cabbage" | "onion" | "apple" | "chilli";
  export const produce = sites(77)
    .map((s) => {
      const kind: Produce =
        s.i % 9 === 1
          ? "apple"
          : s.i % 9 === 3
            ? "onion"
            : s.i % 9 === 6
              ? "chilli"
              : "cabbage";
      return { ...s, kind };
    })
    .sort((a, b) => a.y - b.y);
  export const links = sites(24).sort((a, b) => a.y - b.y);
  const layers = [1, 0.75, 0.49];
  const outer =
    "M0 -43 C17 -47 31 -42 43 -37 C64 -31 72 -14 70 3 Q68 27 43 36 Q21 46 0 42 Q-25 46 -44 34 Q-69 23 -71 2 C-75 -18 -58 -35 -42 -38 Q-21 -48 0 -43Z";
  const fruit =
    "M0 -28 Q-16 -40 -31 -29 Q-46 -21 -42 -2 C-42 14 -33 32 -21 38 Q-10 42 -2 36 Q8 42 21 37 C35 29 43 13 43 -7 Q44 -26 30 -32 Q14 -39 0 -28Z";
</script>

{#snippet cabbageFace()}
  <path d={outer} fill="#79466f" stroke="#593751" stroke-width="2.4" />
  <path
    d="M-65 -3Q-69 -20 -47 -32Q-35 -39 -16 -37Q-4 -43 10 -37Q34 -42 53 -24Q72 -8 60 12Q49 30 29 31Q15 39 1 36Q-16 40 -32 31Q-55 27 -65 -3Z"
    fill="#d5a5cc"
    stroke="#a873a0"
  />
  {#each layers as k (k)}
    <g transform="translate(0 13) scale({k}) translate(0 -13)" fill="none">
      <path
        d="M-4 32Q-11 20 -26 19Q-43 18 -47 6Q-61 1 -58 -13Q-52 -22 -54 -24 M-44 -29Q-34 -34 -21 -28Q-13 -21 -19 -19Q-26 -21 -26 -25 M-14 -34Q0 -38 8 -31Q15 -23 22 -28Q37 -37 47 -22 M8 29Q15 18 29 19Q42 21 44 12Q42 7 36 11Q29 15 33 8Q39 0 48 -1Q59 -1 58 -12 M50 -18Q43 -24 40 -17Q42 -11 36 -11"
        stroke="#844577"
        stroke-width="5.1"
      />
      <path
        d="M-4 31Q-13 18 -27 17Q-44 16 -45 4Q-57 -2 -55 -13 M11 28Q23 15 31 16 M-39 -29Q-28 -31 -23 -25 M28 -27Q37 -28 42 -22"
        stroke="#f2d9e7"
        stroke-width="2.2"
      />
    </g>
  {/each}
  <path
    d="M-15 38 Q-5 19 0 -3 Q7 19 16 38 Q1 47 -15 38Z"
    fill="#f1d5df"
    stroke="#c394b3"
    stroke-width="1.6"
  />
  <path
    d="M-7 35l5 -15m6 13 -2 -14"
    fill="none"
    stroke="#d7b3c2"
    stroke-width="1.3"
  />
{/snippet}

{#snippet apple(face: number)}
  <path d={fruit} fill="#a2b95c" stroke="#647d3f" stroke-width="2.5" />
  <g opacity={1 - face}>
    <path
      d="M25 -25 Q36 -19 36 -4 Q35 8 24 20 Q30 -4 23 -11 Q15 -20 25 -25Z"
      fill="#c4985f"
      stroke="none"
    />
    <path
      d="M-34 -8Q-35 -20 -25 -25 M-34 -1l1 5"
      fill="none"
      stroke="#dce49c"
      stroke-width="3.5"
    />
    <path
      d="m14 -19 1 .6 m17 10 1.1 .2 m-55 21 1 .5 m6 4 1 .2 m32 6 1 .4 m7 -28 .6 1"
      fill="none"
      stroke="#708b46"
      stroke-width="1.7"
    />
  </g>
  {#if face > 0}<g opacity={face}>
      <path
        d={fruit}
        transform="translate(.2 0) scale(.93 .94)"
        fill="#f9ebba"
        stroke="#d2c995"
        stroke-width="1.35"
      />
      <path
        d="M-32 -11q0 -8 8 -11m40 47q11 -8 14 -18"
        stroke="#fff6d8"
        stroke-width="2.6"
        fill="none"
      />
    </g>{/if}
  <path
    d="M-2 -28 Q-3 -38 3 -45 L7 -44 Q0 -35 2 -28Z"
    fill="#7e603a"
    stroke="#665038"
    stroke-width="1.3"
  />
{/snippet}

{#snippet ribbon(i: number, soft: number)}
  <g transform="scale({i % 2 ? -1 : 1} {1 - 0.23 * soft})" stroke-width="1.2">
    <path
      d="M-16 2Q-10 -4 -6 -3Q-.5 -1 3 -3Q8 -8 15 -5Q10 -5 7 -1Q3 3 -4 1Q-9 -.5 -13 4L-16 4Z"
      fill={`hsl(${307 + 26 * soft} ${31 + 10 * soft}% ${48 + (i % 4) * 5 - 17 * soft}%)`}
      stroke="#70375a"
    />
    <path
      d="M-12 1Q-9 -2 -6 -1.7 M4 -1.7q3 -3 6 -3"
      fill="none"
      stroke={`hsl(${312 + 17 * soft} 46% ${79 - 27 * soft}%)`}
      stroke-width="1.3"
    />
  </g>
{/snippet}
{#snippet appleChunk(i: number, soft: number)}
  <path
    d="M-7 -3Q-1 -8 5 -5L8 -.5 3 6 -5 5Z"
    fill={`hsl(${48 - 22 * soft} ${68 - 20 * soft}% ${83 - 27 * soft}%)`}
    stroke={soft > 0.5 ? "#976053" : "#aa965b"}
    stroke-width="1.1"
  />
  {#if i % 3 !== 0}<path
      d="M-7 -3 L-5 5 3 6"
      fill="none"
      stroke={soft > 0.5 ? "#8f5859" : "#8fa54e"}
      stroke-width="2.1"
    />{/if}
  <path
    d="M2 -4l3 3 -3 3"
    fill="none"
    stroke={soft > 0.5 ? "#cf9382" : "#fff4ce"}
    stroke-width="1.1"
  />
{/snippet}
{#snippet log(i: number, cooked: number)}
  <path
    d="M-17 -3.4Q-12 -5 -5 -3.7Q3 -2 14 -4.1Q17 -4.3 18 -1.7L17 2.4Q7 5 -4 3.6Q-11 2.7 -16 3.9Q-19 2 -17 -3.4Z"
    fill={`hsl(${16 - 4 * cooked} 54% ${43 - 9 * cooked + (i % 3) * 2}%)`}
    stroke="#753b2b"
    stroke-width="1.2"
  />
  <ellipse
    cx="-16.2"
    cy=".1"
    rx="2.3"
    ry="3.6"
    fill={cooked > 0.5 ? "#ba7660" : "#d18a71"}
    stroke="#84432d"
    stroke-width="1"
  />
  <path
    d="m-16.6 -1.6 .5 1 m-.8 1.6 .65 -.3 M-11 -1.7l5 -.15m4 0 2 .4 m8 .1 4 -.6"
    stroke={cooked > 0.5 ? "#cf987a" : "#edb08b"}
    stroke-width="1.1"
    fill="none"
  />
{/snippet}
{#snippet bite(kind: Produce, i: number, soft: number)}
  {#if kind === "cabbage"}{@render ribbon(i, soft)}
  {:else if kind === "onion"}<ellipse
      rx="9.6"
      ry="3.9"
      fill="none"
      stroke={`hsl(322 35% ${67 - 23 * soft}%)`}
      stroke-width="2.2"
    /><path
      d="M-6 .1Q-1 -3 6 -.4"
      fill="none"
      stroke={soft > 0.5 ? "#b47798" : "#e3bed5"}
      stroke-width="1.2"
    />
  {:else if kind === "apple"}{@render appleChunk(i, soft)}
  {:else}<path
      d="M-3.4 -.8l2.5 -2 3.4 1 .8 2.4 -3.1 1.6 -3.3 -1.2Z"
      fill="#c34d3f"
      stroke="#923a34"
      stroke-width=".8"
    />{/if}
{/snippet}
{#snippet juices(level: number, soft: number, reduced: number)}
  {#if level > 0}
    <ellipse
      cx="160"
      cy={95 + 5 * reduced}
      rx={mix(91, 66, reduced) * Math.sqrt(level)}
      ry={mix(22, 12, reduced) * Math.sqrt(level)}
      fill={`hsl(${338 + 6 * reduced} ${38 + 10 * soft}% ${43 - 15 * soft - 4 * reduced}%)`}
      stroke="#71354a"
      stroke-width="1.25"
    />
    <g
      opacity={level * (1 - 0.5 * reduced)}
      transform="translate(160 {95 + 5 * reduced}) scale({Math.sqrt(level) *
        (1 - 0.26 * reduced)})"
      stroke="#bc788b"
      stroke-width="1.4"
      fill="none"
      ><path d="M-81 4q6 6 19 7m82 7q16 -.8 29 -4m19 -18q8 2 11 5" /></g
    >
  {/if}
{/snippet}
