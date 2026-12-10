<svelte:options namespace="svg" />

<script module lang="ts">
  import { thigh } from "./PolloEnSalsaFood.svelte";
  import { bowl } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { tortilla } from "./ChickenTortillaFood.svelte";
  export { chicken, marinade, yogurt, yogurtBowl, strip, pita };
  export const cuts = [0, 1, 2, 3];
  export const bowlSites = [
    [-25, -8, -7],
    [25, -7, 11],
    [-28, 5, 6],
    [24, 5, -11],
  ];
  export const panSites = [
    [104, 108, -10],
    [170, 105, 6],
    [119, 132, 9],
    [186, 128, -12],
  ];
  const flecks = sites(34);
</script>

{#snippet chicken(coat: number, brown = 0, char = 0, edge = 0)}
  {@render thigh(brown, 0, edge)}
  <g opacity={coat * (1 - 0.63 * brown)}>
    <path
      d="M-21 2 Q-19 -3 -12 -3 Q-10 -10 -2 -11 Q9 -15 15 -9 Q22 -8 23 -2 Q24 4 17 7 Q15 12 4 11 Q-7 14 -14 8 Q-22 8 -21 2Z"
      fill="#ce7138"
      fill-opacity=".87"
      stroke="none"
    />
    <path
      d="M-17 1q2 -3 6 -3m4 -4q6 -4 12 -3m.5 13q6 -.5 10 -4"
      fill="none"
      stroke="#edaf62"
      stroke-width="1.7"
    />
    {#each flecks as f (f.i)}<ellipse
        cx={18 * f.x}
        cy={8 * f.y - 1}
        rx={f.i % 3 ? 0.64 : 1.04}
        ry=".59"
        fill={f.i % 3 ? "#7b5736" : "#a14727"}
        stroke="none"
      />{/each}
  </g>
  <path
    d="M-18 6q4 4 9 3m6 2 6 -.2m5 -.1q6 0 10 -5"
    fill="none"
    stroke="#603d2c"
    stroke-width="2.35"
    opacity={edge}
  />
  <g opacity={char} fill="#563727" stroke="none">
    <path
      d="M-16 0q1 -3 5 -4l3 .2 -2 2.3 -3 1.8Z M-4 -7q3 -3 8 -2l-1.6 2.2 -5 1Z M5 1q3 -3 8 -4l1.5 1.2 -3.2 2.6 -4 1.3Z M-7 5l4 -2 3 .3 -1.6 2Z M14 5l4 -3 .4 1.9 -2.7 2Z"
    />
    <path
      d="m-15 -.7 3 -2m10 -4 3 -.7m8 7 3 -1.7"
      fill="none"
      stroke="#332c26"
      stroke-width="1.2"
    />
  </g>
{/snippet}

{#snippet marinade()}
  <ellipse rx="63" ry="13.7" fill="#b75e31" stroke="#99522f" stroke-width="1" />
  <path
    d="M-54 -3q10 -5 20 -5m42 17q17 -.4 28 -4m-22 -13 12 1"
    fill="none"
    stroke="#e9a754"
    stroke-width="1.7"
  />
  {#each flecks as f (f.i)}<ellipse
      cx={57 * f.x}
      cy={11 * f.y}
      rx="1.4"
      ry=".78"
      fill={f.i % 3 ? "#85502c" : "#d18b47"}
      stroke="none"
    />{/each}
{/snippet}

{#snippet yogurt(seasoned: number)}
  <ellipse rx="63.5" ry="14" fill="#f5efdd" stroke="#bdb9a4" stroke-width="1" />
  <path
    d="M-55 1q8 -6 22 -6q9 -1 16 -4m5 14q10 3 26 -.4q12 -4 24 -3m-6 -9 12 2"
    fill="none"
    stroke="#d7cebb"
    stroke-width="2.1"
  />
  <path
    d="M-38 -3q12 -4 17 -4m17 14q13 -.2 19 -3.4"
    fill="none"
    stroke="#fffdf1"
    stroke-width="2.1"
  />
  <g opacity={seasoned}
    >{#each flecks as f (f.i)}<circle
        cx={58 * f.x}
        cy={10.7 * f.y}
        r={f.i % 3 ? 0.75 : 1.05}
        fill="#b4976d"
        stroke="none"
      />{/each}</g
  >
{/snippet}
{#snippet yogurtBowl(seasoned: number)}{@render bowl()}{@render yogurt(
    seasoned,
  )}{/snippet}

<!-- A charred outside edge and a pale, fibrous cut face distinguish these slices from raw strips. -->
{#snippet strip(n: number)}
  <path
    d="M-6 14Q-9 10 -7 2Q-8 -5 -5 -12Q-4 -17 1 -18Q5 -18 6 -13Q8 -8 6 -1Q7 6 3.5 13Q1 19 -2 18Q-5 18 -6 14Z"
    fill="#ad6b3d"
    stroke="#79492f"
    stroke-width="1.2"
  />
  <path
    d="M-6 5l-.5 -4 1.2 -3 .8 1.4 -.8 5Zm1 -12 .6 -4 2 -2.7 .8 1.1 -1.6 4Z M-5.3 10l1 1.4 -.2 3.1 -1.4 -1.9Z"
    fill="#54372a"
    stroke="none"
  />
  <path
    d="M-2.8 12Q-4.1 8 -2.9 1Q-3.5 -6 -.7 -12Q1 -16 3 -15Q5 -14 5.2 -8Q6.3 -3 4.7 2Q5.4 8 2 13Q-.9 18 -2.8 15Z"
    fill="#f3d9b2"
    stroke="#c28c60"
    stroke-width=".8"
  />
  <path
    d={n % 2
      ? "M-1.6 11q2.2 -3.4 1.8 -7m1 -2q-.2 -5 1.8 -8"
      : "M-1.5 8q2.1 -4 1.6 -7m1 -3 1.4 -6"}
    fill="none"
    stroke="#c7a27b"
    stroke-width="1.2"
  />
{/snippet}

{#snippet pita(n: number)}
  <path
    d="M-55 -.6Q-56 12 -41 21Q-24 34 1 32Q27 33 46 21Q59 13 57 0Q20 21 -55 -.6Z"
    fill="#d6b786"
    stroke="#ae8757"
    stroke-width="1.3"
  />
  {@render tortilla(n)}
{/snippet}
