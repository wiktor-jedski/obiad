<svelte:options namespace="svg" />

<script module lang="ts">
  import { bowl } from "./ZucchiniKitchen.svelte";
  export { heart, trimCap, carrotDie, slurryBowl };
</script>

<!-- Broad vascular base at the left, single tapered apex at the right. -->
{#snippet heart(brown = 0)}
  <path
    d="M-17 -8 C-13 -16 0 -16 10 -8 C16 -4 23 3 23 6 C21 10 5 14 -5 13 C-15 13 -21 5 -19 -3Z"
    fill={`hsl(${349 + 32 * brown} ${42 - 5 * brown}% ${39 - 4 * brown}%)`}
    stroke="#633d38"
    stroke-width="1.7"
  />
  <path
    d="M-14 -7 Q-5 -14 5 -9 Q13 -6 18 2 Q7 -3 -1 -2 Q-10 0 -14 -7Z"
    fill={`hsl(${354 + 28 * brown} 41% ${56 - 7 * brown}%)`}
    stroke="none"
  />
  <path
    d="M-7 7 Q2 9 15 6 M-4 -9 q5 -2 10 1"
    fill="none"
    stroke={brown > 0.55 ? "#c08860" : "#d28e8f"}
    stroke-width="1.45"
  />
  <ellipse
    cx="-14"
    cy="-1.6"
    rx="5.1"
    ry="8.5"
    transform="rotate(12 -14 -1.6)"
    fill={brown > 0.55 ? "#ad7455" : "#c27d7d"}
    stroke="#74433f"
    stroke-width="1.1"
  />
  <path
    d="M-15 -6 q-2 0 -2 3 q1 2 3 .3 q2 -3 -1 -3.3Z M-13 0 q-3 .3 -3 3.2 q3 2 4 -1.4Z"
    fill="#69413a"
    stroke="none"
  />
{/snippet}

{#snippet trimCap()}
  <path
    d="M-18 -4 Q-23 -7 -22 -12 Q-20 -17 -16 -18 L-20 -23 Q-21 -26 -18 -27 L-12 -20 L-11 -29 Q-8 -31 -7 -28 L-6 -19 Q-3 -18 -1 -14 L4 -10Z"
    fill="#aa7578"
    stroke="#805c5b"
    stroke-width="1.4"
  />
  <path
    d="M-12 -18 l1 7 m-6 -9 3 4"
    fill="none"
    stroke="#ddadac"
    stroke-width="1.4"
  />
  <path
    d="M-23 -8 Q-25 -14 -18 -15 Q-17 -20 -10 -16 Q-5 -18 -2 -13 Q3 -14 6 -10 L0 -5 L-9 -6 L-17 -2Z"
    fill="#e6ce9e"
    stroke="#b69779"
    stroke-width="1.25"
  />
  <path
    d="M-6 -10 Q4 -14 10 -8 L18 -1 Q10 -4 4 -3 L-4 -6Z"
    fill="#e6c6bd"
    stroke="#ba9190"
    stroke-width="1.1"
  />
  <path
    d="M-20 -11 q2 -3 4 -2 m4 -1 4 2 M2 -9 q5 0 9 3"
    fill="none"
    stroke="#f7e6c9"
    stroke-width="1.3"
  />
{/snippet}

{#snippet carrotDie()}
  <path
    d="m-5 -3 6 -2 5 2 v5 l-6 2 -5 -3Z"
    fill="#dd8239"
    stroke="#a76332"
    stroke-width="1"
  />
  <path
    d="m-5 -3 6 -2 5 2 -6 2Z"
    fill="#ffb465"
    stroke="#c17539"
    stroke-width=".8"
  /><path d="M0 -1v4.5" stroke="#c77135" stroke-width=".9" />
{/snippet}

{#snippet slurryBowl(water: number, smooth: number, tip = 0)}
  {@render bowl()}
  {#if water > 0}<ellipse
      cx={58 * tip}
      cy=".5"
      rx={(62 - 51 * tip) * Math.sqrt(water)}
      ry={(12 - 8 * tip) * Math.sqrt(water)}
      fill={`rgb(${169 + 77 * smooth},${205 + 35 * smooth},${208 + 7 * smooth})`}
      stroke={smooth > 0.6 ? "#ccbe9e" : "#8cb9bb"}
      stroke-width="1.3"
    />{/if}
{/snippet}
