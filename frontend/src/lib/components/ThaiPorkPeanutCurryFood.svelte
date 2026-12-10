<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { ring } from "./PotatoSaladFood.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  export { medallion, cob, green, portion };
  export const pork = [
    [-58, -3, -9],
    [-32, -9, 4],
    [-3, -11, -4],
    [29, -9, 9],
    [53, -2, 6],
    [-37, 6, -5],
    [-5, 7, 9],
    [28, 7, -9],
  ];
  export const cobs = [
    [-53, 1, 6],
    [-24, -6, 9],
    [11, -8, -11],
    [51, 3, -7],
    [-19, 10, -10],
    [17, 8, 7],
  ];
  export const herbs = sites(39);
  export const curry = "#cf8252";
  const face =
    "M-14 .5 Q-16 -5 -8 -7 Q-.5 -10 9 -6 Q15 -4 15 1 Q13 5 5 6 Q-5 9 -12 5Z";
</script>

{#snippet medallion(i: number, brown = 0, coat = 0)}
  <g
    transform="scale({i === 7 ? 1.12 : i === 0 ? 0.85 : 0.98} {i === 7
      ? 1.14
      : 1})"
    stroke-width="1.25"
  >
    <path
      d="M-14 0 Q-10 -4 -1 -4 Q11 -8 15 0 L14.5 4 Q10 9 -2 9 Q-11 9 -14 5Z"
      fill={`rgb(${198 - 46 * brown} ${117 - 32 * brown} ${112 - 52 * brown})`}
      stroke="#935f50"
    />
    <path
      d={face}
      fill={`rgb(${mix(235, 211, brown) - 12 * coat} ${mix(159, 157, brown) - 23 * coat} ${mix(151, 115, brown) - 36 * coat})`}
      stroke={brown > 0.5 ? "#a16a49" : "#bd8071"}
    />
    <path
      d="M-11 1 Q-6 -4 -2 -1 Q.5 1 4 -2 Q7 -4 11 -2 M-4 4 q3 -2 6 -1"
      stroke={brown > 0.5 ? "#e6bb8c" : "#f7cfba"}
      fill="none"
      stroke-width="1.35"
    />
    <path
      d="M-10 -3 q4 -4 8 -2 l-4 2 -4 1Z M5 3 q4 -1 7 -3 q-2 5 -8 5Z"
      fill="#98603c"
      stroke="none"
      opacity={brown * 0.87}
    />
  </g>
{/snippet}
{#snippet cob(i: number, cooked = 0)}
  <g transform="scale({0.91 + 0.06 * (i % 3)})" stroke-width="1.1">
    <path
      d="M-14 2 Q-15 -.4 -12 -3 Q-8 -5 0 -4 Q10 -4 17 -2 Q20 -.7 16 1 Q5 5 -9 6 Q-14 7 -14 2Z"
      fill={cooked > 0.5 ? "#edd287" : "#f3de9b"}
      stroke="#b5914a"
    />
    <path
      d="M-11 -1 Q0 -3 13 -1 M-11 2 Q0 -.2 14 -.4 M-10 4 Q1 2 11 1"
      fill="none"
      stroke="#c6a253"
      stroke-width=".9"
    />
    {#each [-9, -5, -1, 3, 7, 11] as x (x)}<path
        d="M{x} -3 q2.9 2.4 1.8 {x < 3 ? 7 : 5}"
        fill="none"
        stroke="#fff0b4"
        stroke-width="1.2"
      />{/each}
  </g>
{/snippet}
{#snippet green(i: number, cook = 0)}
  {#if i % 3 !== 0}<g transform="scale(.86 {1 - 0.23 * cook})"
      >{@render ring(i % 3 === 1 ? 0 : 1)}</g
    >
  {:else}<path
      d="m-3 -.8 5 -1.3 1 2.2 -5 1.5Z"
      fill={cook > 0.5 ? "#82a257" : "#9db965"}
      stroke="#5d8049"
      stroke-width=".8"
    />{/if}
{/snippet}
{#snippet portion()}
  <ellipse rx="76" ry="18.8" fill={curry} stroke="#af6b45" stroke-width="1.2" />
  <path
    d="M-69 -1 q5 -6 22 -10 m62 24 q16 -1 27 -5"
    stroke="#edb27b"
    fill="none"
    stroke-width="1.6"
  />
  {#each herbs as s (s.i)}<g
      transform="translate({70 * s.x} {15 * s.y}) rotate({s.angle}) scale(.72)"
      opacity=".8">{@render green(s.i, 1)}</g
    >{/each}
  {#each pork as m, i (m)}<g
      transform="translate({m[0]} {m[1]}) rotate({m[2]}) scale(.85 .68)"
      >{@render medallion(i, 1, 1)}</g
    >{/each}
  {#each cobs as c, i (c)}<g
      transform="translate({c[0]} {c[1]}) rotate({c[2]}) scale(.82 .8)"
      >{@render cob(i, 1)}</g
    >{/each}
{/snippet}
