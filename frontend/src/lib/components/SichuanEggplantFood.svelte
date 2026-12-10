<svelte:options namespace="svg" />

<script module lang="ts">
  import { bowl, mix } from "./ZucchiniKitchen.svelte";
  import { paste } from "./OssobucoFood.svelte";
  export {
    prepBowl,
    baton,
    scallion,
    peppercorn,
    rubble,
    aromatics,
    beanPaste,
  };
  export const eggSites = [
    [-47, -10, -14],
    [-16, -12, 7],
    [20, -13, -13],
    [45, -8, 17],
    [-60, -3, 9],
    [-30, -3, -9],
    [2, -5, 18],
    [31, -2, 7],
    [58, 1, -17],
    [-50, 6, -4],
    [-20, 6, 11],
    [11, 4, -9],
    [38, 8, -3],
    [-33, 12, -4],
    [-4, 13, 13],
    [22, 13, -8],
  ];
  export const greenSites = Array.from({ length: 24 }, (_, i) => {
    const a = 2.4 * i,
      r = Math.sqrt((i + 0.5) / 24);
    return {
      i,
      x: r * Math.cos(a),
      y: r * Math.sin(a),
      a: ((i * 57) % 160) - 80,
    };
  });
  const band = ["#d8ad5b", "#cc846a", "#d3e2d9", "#aac46e"];
</script>

{#snippet prepBowl(n: number)}
  {@render bowl()}
  <path
    d="M-61 20 Q0 49 61 20 L57 26 Q0 52 -57 26Z"
    fill={band[n - 1]}
    stroke="none"
  />
{/snippet}

<!-- A wedge has two flesh faces, a stripe of aubergine skin, and a triangular end. -->
{#snippet baton(i: number, brown: number, coating: number, gloss: number)}
  {@const top = `rgb(${mix(245, 198, brown) - 49 * coating} ${mix(230, 146, brown) - 61 * coating} ${mix(182, 76, brown) - 31 * coating})`}
  <g stroke="#654537" stroke-width="1.05" stroke-linejoin="round">
    <path d="M-16 -2 L-12 -6 Q1 -6 15 -4 L17 1 L12 5 Q-2 5 -16 2Z" fill={top} />
    <path
      d="M-16 -2 L-12 -6 L-9 0 L-15 2Z"
      fill={coating > 0.45 ? "#bb793b" : brown > 0.45 ? "#d8ac65" : "#ede7b4"}
    />
    <path
      d="M-15 2 L-9 0 Q4 2 17 0 L12 5 Q-1 6 -15 3Z"
      fill={i % 3 === 0 ? "#52384f" : "#754763"}
    />
    <path d="M-8 2 Q1 4 7 3" fill="none" stroke="#a77b98" stroke-width="1.2" />
    <g opacity={brown} fill="#824826" stroke="none"
      ><path
        d="M-7 -4 q2 -2 5 -.8 l-1.6 1.8 -3 .3Z M6 -2 q2 -2 4 -.6 l-1.1 1.6 -2.7 .1Z"
      /><ellipse cx={i % 2 ? 2 : -4} cy="-2.7" rx="1.5" ry=".8" /></g
    >
    <path
      d="M-8 -3 q4 -1 8 0 m4 1 4 .3"
      fill="none"
      stroke="#ffdca2"
      stroke-width="1.3"
      opacity={0.35 + 0.64 * gloss}
    />
  </g>
{/snippet}

{#snippet scallion(i: number, wet = 0)}
  {@const light = i % 5 < 2}
  <g stroke={light ? "#9ca16a" : "#446a43"} stroke-width=".9">
    <path
      d="M-6 -2 L4 -3 Q7 -3 7 0 L6 2 L-4 3Z"
      fill={light ? "#dee1a6" : i % 3 ? "#7fa859" : "#629855"}
    />
    <ellipse
      cx="-5.3"
      cy=".4"
      rx="1.6"
      ry="2.5"
      fill={light ? "#eef1ca" : "#b0c883"}
    /><path d="M-5.4 -.8 v2" stroke-width=".8" />
    <path
      d="M-2 -.8 l5 -.5"
      stroke={light ? "#fff5cf" : "#c3d98e"}
      stroke-width="1.1"
      opacity={0.55 + 0.45 * wet}
    />
  </g>
{/snippet}

{#snippet peppercorn(i: number)}
  <path
    d="M-4 .2 Q-5 -3 -2.8 -4 L-1 -3.2 Q.5 -5 2.8 -3.5 Q5 -3 4 -.6 Q5 1.7 2.5 3.6 Q-.2 5 -2 3 Q-4.7 3.2 -4 .2Z"
    fill={i % 2 ? "#a3513f" : "#bd6a4d"}
    stroke="#783c32"
    stroke-width="1"
  />
  <path
    d="M-2 -.7 Q-.5 -3 2 -1.7 Q2 .3 .1 1.3Z"
    fill={i % 3 ? "#653c32" : "#342e2c"}
    stroke="none"
  /><path
    d="M-.8 2.4 q2 .1 3.1 -1.7"
    stroke="#eba879"
    stroke-width=".85"
    fill="none"
  />
{/snippet}
{#snippet rubble(i: number)}
  <path
    d="M-3.1 1.2 l1 -2.6 2 .3 .4 1.8 -1.8 1.2Z M1.5 -1.6 l1.2 -1.1 1.3 1 -1 1.4Z"
    fill={i % 2 ? "#a45a3d" : "#bb7350"}
    stroke="#724333"
    stroke-width=".55"
  />
  <circle cx="1.2" cy="1.6" r=".95" fill="#664438" stroke="none" />
{/snippet}
{#snippet aromatics(i: number)}
  {#if i % 3 === 0}<path
      d="M-3.5 -1.3 l2.5 -2 3.6 1.3 -.5 3 -3.6 .8Z"
      fill="#f2e3b2"
      stroke="#b6a075"
      stroke-width=".8"
    />
  {:else if i % 3 === 1}<path
      d="M-5 .7 q2 -2.6 4 -1.5 t5 -2"
      fill="none"
      stroke="#b38c48"
      stroke-width="2.5"
    /><path
      d="M-5 .1 q2 -2.6 4 -1.5 t5 -2"
      fill="none"
      stroke="#ecd297"
      stroke-width="1.4"
    />
  {:else}{@render rubble(i)}{/if}
{/snippet}
{#snippet beanPaste()}
  {@render paste()}
  <g fill="#622e26" stroke="none"
    ><ellipse cx="-8" cy="-4" rx="3.2" ry="1.8" /><ellipse
      cx="6"
      cy=".5"
      rx="2.6"
      ry="1.5"
    /><ellipse cx="5" cy="-8" rx="2.3" ry="1.3" /></g
  >
  <path d="M-11 0 l3 -.3 m7 -7 2 -.8" stroke="#f49350" stroke-width="1.3" />
{/snippet}
