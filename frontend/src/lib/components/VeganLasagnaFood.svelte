<svelte:options namespace="svg" />

<script module lang="ts">
  import { onionDie } from "./ZucchiniKitchen.svelte";
  import { chunk } from "./RatatouilleFood.svelte";
  export { veg, sheet, portion };
  export const sheets = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];
  export const cream = "#f6e8c6";
  export const spinachWater = "#98b7a0";
</script>

{#snippet veg(i: number, cooked: number)}
  <g transform="scale({1 - 0.1 * cooked})">
    {#if i % 3 === 0}
      <path
        d="M-6 -2 L-2 -5.5 L6 -3 L5.3 2.8 L1 5 L-5.8 2Z"
        fill="#df8338"
        stroke="#ab632e"
        stroke-width="1"
      />
      <path
        d="M-6 -2 L-2 -5.5 L6 -3 L1 .5Z"
        fill="#ffb968"
        stroke="#cb7b3b"
        stroke-width=".8"
      />
    {:else if i % 3 === 1}{@render onionDie()}
    {:else}<g transform="scale(.7)">{@render chunk("zucchini", 0, cooked)}</g
      >{/if}
  </g>
{/snippet}

<!-- The same fluted rectangle goes from rigid dry pasta to a supple, rippled sheet. -->
{#snippet sheet(soft: number)}
  <g stroke="#bb9048" stroke-width="1.3">
    <path
      d="M-40 -8.5 q3 -2 6 0t6 0t6 0t6 0t6 0t6 0t6 0t6 0t6 0t6 0t6 0t6 0t6 0 l{2 +
        soft * 2} {15 +
        soft *
          2} q-3 2 -6 .3t-6 .1t-6 .2t-6 .3t-6 .2t-6 .1t-6 .1t-6 -.1t-6 -.1t-6 -.1t-6 -.2t-6 -.2t-6 -.1Z"
      fill={`hsl(${41 + soft * 3} 76% ${68 + soft * 11}%)`}
    />
    <path
      d="M-36 -5.5 q15 {-1.5 - 2 * soft} 31 -1 t34 0 M-25 4.7 q13 {-1 -
        2 * soft} 29 -.2 t29 -1"
      stroke="#fff0bb"
      stroke-width="1.2"
      fill="none"
    />
    {#if soft > 0}<path
        d="M-33 .4 q11 {-3 * soft} 22 -1 t22 .8"
        stroke="#d5b068"
        stroke-width=".9"
        fill="none"
        opacity={soft * 0.68}
      />{/if}
  </g>
{/snippet}

{#snippet portion()}
  <!-- Cut side shows two bands of pasta around lentils, spinach and white sauce. -->
  <path
    d="M-36 -7 L12 -14 L36 -4 L34 12 L-12 21 L-36 11Z"
    fill="#957449"
    stroke="#825c39"
    stroke-width="1.6"
  />
  {#each [0, 8.5] as y (y)}
    <g transform="translate(0 {y})" stroke-width="1.15">
      <path
        d="M-35 .8 l23 8.6 46 -8.2 -.3 3.2 -45.8 8.1 -23.2 -8.8Z"
        fill="#efce85"
        stroke="#bc914f"
      />
      <path
        d="M-35 -3.4 l23.5 8.6 45.7 -7.8 -.2 2.8 -46 7.8 -23 -8.6Z"
        fill="#5a743e"
        stroke="#56633b"
      />
      <path
        d="M-29 1 q2 -2 4 1 m5 2 2 .7 m11 2.6 3.4 -.8 m7 -1.7 2 .4 m7 -1.7 3 -.6 m8 -1.4 2 .1"
        fill="none"
        stroke="#dcc39a"
        stroke-width="1.7"
      />
    </g>
  {/each}
  <path
    d="M-36 -8 Q-31 -11 -24 -10 L11 -17 Q17 -17 22 -13 L36 -6 Q39 -4 33 -2 L-11 6 Q-15 6 -19 3Z"
    fill="#eac788"
    stroke="#b08a54"
    stroke-width="1.3"
  />
  <path
    d="M-32 -8q6 -3 10 -2l31 -6q6 -1 11 2l12 6q4 2 0 3l-43 8q-8 -.6 -12 -4Z"
    fill="#f1d9a8"
    stroke="none"
  />
  <path
    d="M-20 -7q3 -2 7 -1 m8 5q5 -2 8 -.9 m7 -7q5 -2 8 .1 m3 4 3 -.6"
    stroke="#c69656"
    stroke-width="2.4"
    fill="none"
  />
{/snippet}
