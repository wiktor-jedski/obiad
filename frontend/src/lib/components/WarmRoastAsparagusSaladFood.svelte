<svelte:options namespace="svg" />

<script module lang="ts">
  import { tray } from "./FalafelPitaFood.svelte";
  import { rocket, half } from "./PotatoSaladFood.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  export {
    spear,
    woody,
    tomatoFace,
    tomatoHalf,
    roll,
    metalTray,
    leaf,
    potatoHalf,
    platter,
    dressing,
  };
  // Base of each spear. The tips point toward the far rim, leaving lanes for the other food.
  export const spears = [
    [62, 151, 98],
    [73, 151, 96],
    [128, 149, 91],
    [139, 151, 92],
    [186, 151, 86],
    [197, 149, 86],
  ];
  export const tomatoes = [
    [96, 84],
    [155, 84],
    [220, 84],
    [96, 126],
    [160, 126],
    [218, 129],
    [246, 105],
    [250, 150],
  ];
  export const rolls = [
    [243, 83],
    [214, 104],
    [172, 90],
    [151, 103],
    [113, 97],
    [94, 105],
    [48, 137],
    [64, 158],
    [92, 151],
    [123, 157],
    [153, 151],
    [184, 158],
    [216, 152],
    [239, 129],
  ];
  export const tubers = Array.from({ length: 16 }, (_, i) => ({
    i,
    col: i % 4,
    row: Math.floor(i / 4),
  }));
  export const greens = Array.from({ length: 27 }, (_, i) => {
    const r = Math.sqrt((i + 0.5) / 27),
      a = i * 2.39996;
    return {
      i,
      x: r * Math.cos(a),
      y: r * Math.sin(a),
      angle: ((i * 53) % 180) - 90,
    };
  }).sort((a, b) => a.y - b.y);
  export const topping = Array.from({ length: 32 }, (_, i) => {
    const a = (2 * Math.PI * ((i % 16) + (i < 16 ? 0 : 0.46))) / 16,
      r = i < 16 ? 0.91 : 0.58;
    return {
      i,
      x: r * Math.cos(a),
      y: r * Math.sin(a),
      a: ((i * 51) % 140) - 70,
    };
  });
</script>

{#snippet spear(roast = 0, oil = 0, seasoned = 0)}
  <g stroke-linejoin="round" stroke-width="1.25">
    <path
      d="M0 -3.2 Q-34 -4.5 -81 -3.9 L-90 -2.7 Q-94 -1 -91 2 L-80 3.9 Q-44 4.7 -11 4 L0 3.6 L-1 1.8 L1 .4 L-.9 -1Z"
      fill={`hsl(${91 - 16 * roast} 39% ${54 - 16 * roast}%)`}
      stroke="#486738"
    />
    <path
      d="M-85 .8 Q-46 1.8 -4 1 M-74 -1.7 Q-45 -2.5 -21 -1.8"
      fill="none"
      stroke={roast > 0.65 ? "#a1a85c" : "#b5cd82"}
      stroke-width="1"
    />
    <path
      d="M-80 -3 Q-81 -6 -85 -5 L-87 -6 Q-92 -8 -97 -5 L-106 -1.5 Q-110 0 -105 1.8 L-97 5 Q-93 7 -90 5.2 Q-87 6.2 -85 4 L-81 4Z"
      fill={`hsl(${87 - 17 * roast} 31% ${38 - 10 * roast}%)`}
      stroke="#455b39"
    />
    <path
      d="M-104 -.5 l7 .6 -1 -3.8 7 3.2 -1 -4.1 M-96 4 l4 -3.5 5 3.1 -.6 -5.2 5 2.2 M-66 -3 l5 2.6 -3 -2.7 M-42 3.8 l-4 -3.2 1.2 3.2 M-22 -3 l3.6 2 -1.4 -2"
      fill="none"
      stroke={roast > 0.65 ? "#746645" : "#777259"}
      stroke-width="1.25"
    />
    {#if seasoned > 0}<g opacity={seasoned} fill="#473729" stroke="none"
        ><ellipse cx="-24" cy="1.2" rx="1.3" ry=".9" /><circle
          cx="-72"
          cy="-.5"
          r=".92"
        /><path d="M-59 -1 l1 -1.5 2 .8 -.8 1.5Z" fill="#fff4da" /></g
      >{/if}
    {#if oil > 0}<path
        opacity={oil}
        d="M-72 -.8 l10 .2 m10 -.1 18 -.3"
        stroke="#e3ce73"
        fill="none"
        stroke-width="1.4"
      />{/if}
    {#if roast > 0}<path
        opacity={roast}
        d="M-96 -3 l5 -1 m-2 7 4 -.6 M-69 -3.4 l8 .2 M-35 3.6 l9 -.2 M-11 -3.2 l6 .2"
        fill="none"
        stroke="#71472d"
        stroke-width="1.6"
      />{/if}
  </g>
{/snippet}

{#snippet woody()}
  <path
    d="M0 -3.2 Q14 -3.8 33 -4.3 Q37 -1 34 4.6 Q13 3.9 0 3.6 L-1 1.8 L1 .4 L-.9 -1Z"
    fill="#bfca88"
    stroke="#6e8053"
    stroke-width="1.2"
  />
  <path
    d="M5 -.8 Q17 -1.6 32 -1.8 M12 2 l18 .2"
    fill="none"
    stroke="#ece2b2"
    stroke-width="1.25"
  />
  <ellipse
    cx="34"
    rx="1.9"
    ry="4.3"
    fill="#e6d7a9"
    stroke="#938a60"
    stroke-width=".9"
  />
{/snippet}

<!-- Equatorial cross section: four seed chambers separated by the fleshy septa. -->
{#snippet tomatoFace(roast = 0)}
  <circle
    r="15"
    fill={`hsl(${13 - 4 * roast} 75% ${65 - 14 * roast}%)`}
    stroke="#a14432"
    stroke-width="1.2"
  />
  {#each [0, 90, 180, 270] as angle (angle)}
    <g transform="rotate({angle})"
      ><path
        d="M1 -4 Q1 -6 3 -11 Q7 -13 10 -8 L6 -4 Q4 -2 1 -4Z"
        fill={roast > 0.5 ? "#982f25" : "#ba4134"}
        stroke="none"
      /><path
        d="M4.6 -7.3 l1 -1.5 m1.5 2.1 1.1 -1"
        stroke="#efc281"
        fill="none"
        stroke-width="1.6"
      /></g
    >
  {/each}
  <path
    d="M-2.8 -1 L-1 -3 2 -2 3 .6 .8 2.8 -2.5 1Z"
    fill="#f2a378"
    stroke="none"
  />
{/snippet}

{#snippet tomatoHalf(roast = 0, oil = 0, seasoned = 0)}
  <g transform="scale({1 + 0.02 * roast} {1 - 0.23 * roast})">
    <path
      d="M-15 -2 Q-14 8 -8 12 Q-.4 16 8 11 Q14 8 15 -2Z"
      fill={`hsl(${9 - 2 * roast} 61% ${47 - 13 * roast}%)`}
      stroke="#923f30"
      stroke-width="1.5"
    />
    <g transform="translate(0 -2) scale(1 .60)">{@render tomatoFace(roast)}</g>
    {#if roast > 0}<path
        d="M-13 3 q1 5 4 5 m1 -2 2 4 M7 9 l3 -4 m1 -6 2 -1"
        stroke="#813e2d"
        stroke-width="1.1"
        opacity={roast}
        fill="none"
      />{/if}
    {#if seasoned > 0}<g opacity={seasoned}
        ><path
          d="M-8 -4 l2 -.8 M2 2 l1 -.7"
          stroke="#f9ebce"
          stroke-width="1.4"
        /><circle cx="5" cy="-7" r="1" fill="#543c32" stroke="none" /></g
      >{/if}
    {#if oil > 0}<path
        d="M-11 -5 q3 -3 7 -3 m5 9 4 -1"
        stroke="#f5cb83"
        opacity={oil}
        stroke-width="1.5"
        fill="none"
      />{/if}
  </g>
{/snippet}

{#snippet roll(roast = 0, honey = 0)}
  <g
    transform="scale({1 - 0.1 * roast} {1 - 0.07 * roast})"
    stroke-width="1.4"
    stroke="#894a36"
  >
    <path
      d="M-10 -4 Q-10 -8 -3 -8 L6 -6 Q11 -4 10 2 L8 7 Q6 11 0 10 L-8 7 Q-12 5 -10 -4Z"
      fill={`hsl(${8 + 8 * roast} 53% ${68 - 32 * roast}%)`}
    />
    <path
      d="M-9 .7 q4 2.4 8 2 l4 .8 M-8 4 q5 2.5 8 2.8"
      stroke={roast > 0.5 ? "#d18b53" : "#f6d5bd"}
      fill="none"
    />
    <ellipse
      cx=".2"
      cy="-2.9"
      rx="9.6"
      ry="6.0"
      transform="rotate(12)"
      fill={`hsl(${9 + 12 * roast} 58% ${77 - 20 * roast}%)`}
    />
    <path
      d="M7 0 C12 -5 -1 -11 -6 -6 C-13 -.8 1 4 5.1 -.6 C8 -4 -1 -7 -3 -3.8 C-5 -1.4 0 .1 1.6 -1.8"
      stroke={roast > 0.5 ? "#853a23" : "#b95d53"}
      fill="none"
      stroke-width="1.85"
    />
    {#if honey > 0}<path
        d="M-8 -4 q2 -2 4 -2 m4 .2 4 1.2 2.2 4"
        fill="none"
        stroke={roast > 0.6 ? "#ebaf60" : "#f5bf51"}
        opacity={honey}
        stroke-width="1.7"
      />{/if}
    {#if roast > 0}<path
        d="M-9 .5 l2 1.9 M3 8 l2 -.9 M2 -7 l3 1"
        stroke="#723823"
        fill="none"
        opacity={roast}
        stroke-width="1.9"
      />{/if}
  </g>
{/snippet}

{#snippet metalTray()}<g
    transform="translate(160 115) scale(1.09 1.58) translate(-160 -109)"
    >{@render tray()}</g
  >{/snippet}
{#snippet leaf(coat: number)}
  {@render rocket()}
  {#if coat > 0}<path
      d="M-13 -6 q3 -1.4 5 2 m8 0 7 2"
      opacity={coat}
      stroke="#d5cb78"
      fill="none"
      stroke-width="1.7"
    />{/if}
{/snippet}
{#snippet potatoHalf(coat: number)}
  {@render half(1, 0)}
  {#if coat > 0}<g opacity={coat}
      ><ellipse
        rx="7.9"
        ry="13.1"
        fill="#d5a255"
        fill-opacity=".53"
        stroke="none"
      /><path
        d="M-4 -5 q1 -4 3 -5 M1 7 l2 -2"
        stroke="#fff2bd"
        stroke-width="1.8"
        fill="none"
      /><path
        d="M1 -4 l1 -.5 m-5 8 .8 -.6"
        stroke="#82603a"
        stroke-width="1.2"
      /></g
    >{/if}
{/snippet}
{#snippet platter()}<g transform="translate(160 131) scale(1.57 2.21)"
    >{@render plate()}</g
  >{/snippet}
{#snippet dressing(amount: number)}
  {#if amount > 0}<g transform="scale({Math.sqrt(amount)})"
      ><ellipse
        rx="62"
        ry="13.3"
        fill="#b58a45"
        stroke="#92713b"
        stroke-width="1.35"
      />
      <path
        d="M-51 -2 q10 -5 22 -5 M23 7 q10 -1 16 -3"
        fill="none"
        stroke="#e8cb89"
        stroke-width="2"
      />
      {#each greens as g (g.i)}<circle
          cx={g.x * 56}
          cy={g.y * 11}
          r={g.i % 3 ? 0.85 : 1.15}
          fill={g.i % 3 ? "#dfbc70" : "#5f4b39"}
          stroke="none"
        />{/each}</g
    >{/if}
{/snippet}
