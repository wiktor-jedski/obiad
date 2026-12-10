<svelte:options namespace="svg" />

<script module lang="ts">
  import SoupVessel from "./SoupVessel.svelte";
  import { bowl, mix, onionDie } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { fridge } from "./OpenRefrigerator.svelte";
  import { snowflake } from "./CurryRiceWithChickenFood.svelte";
  export {
    shell,
    meat,
    frond,
    bulb,
    vegetable,
    prawnBit,
    pot,
    surface,
    simmer,
    grit,
    soupBowl,
    coldCabinet,
    liddedBowl,
  };
  export const stock = "#bc6142",
    strained = "#bf694b",
    blended = "#c87a53",
    cream = "#e59a70";
  export const shells = [
    [-44, -2, 8],
    [-11, -8, 17],
    [24, -7, -13],
    [57, 1, 16],
    [-20, 8, 178],
    [22, 9, 180],
  ];
  export const diced = sites(25),
    crumbs = sites(45),
    bits = sites(18);
  export const dishes = [
    [233, 87, 0.66],
    [201, 143, 0.85],
  ];
  const bubbles = sites(16);
</script>

{#snippet tail(cooked: number)}
  <path
    d="M17 7 Q26 10 20 16 Q17 22 5 23 L9 18 L1 17 Q5 13 12 14 Q7 12 6 8 Q12 7 16 11Z"
    fill={`rgb(${mix(119, 224, cooked)} ${mix(145, 112, cooked)} ${mix(146, 77, cooked)})`}
    stroke="#655e50"
    stroke-width="1.2"
  />
  <path
    d="M17 14 Q13 17 10 18 M16 13 L11 10"
    fill="none"
    stroke="#e9c2a8"
    stroke-width="1.1"
  />
{/snippet}
{#snippet meat(cooked = 0, tailOn = false)}
  <g stroke-linejoin="round" stroke-linecap="round">
    {#if tailOn}{@render tail(cooked)}{/if}
    <path
      d="M-25 5 Q-31 -1 -25 -8 Q-20 -15 -10 -15 Q2 -18 11 -10 Q20 -7 23 3 Q25 11 19 15 L14 12 Q19 7 14 2 Q7 -3 -2 0 Q-16 7 -25 5Z"
      fill={`rgb(${mix(179, 255, cooked)} ${mix(199, 226, cooked)} ${mix(199, 205, cooked)})`}
      stroke={`rgb(${mix(105, 191, cooked)} ${mix(136, 104, cooked)} ${mix(135, 78, cooked)})`}
      stroke-width="1.5"
    />
    <path
      d="M-18 -11 q5 4 5 11 M-8 -14 q5 3 5 11 M3 -13 q4 3 4 10 M13 -8 q3 2 3 8"
      fill="none"
      stroke={`rgb(${mix(145, 230, cooked)} ${mix(167, 152, cooked)} ${mix(169, 115, cooked)})`}
      stroke-width="1.9"
    />
    <path
      d="M-23 -6 q3 -4 7 -5 m6 -1 4 -1 M16 -2 l3 5"
      fill="none"
      stroke="#faf2dc"
      stroke-width="1.65"
    />
  </g>
{/snippet}
<!-- The hollow carapace, head and swimmerets lift together; the tail fan belongs to the shell only when the meat is fully peeled. -->
{#snippet shell(cooked = 0, tailAttached = true)}
  {@const color = `rgb(${mix(144, 230, cooked)} ${mix(166, 127, cooked)} ${mix(166, 76, cooked)})`}
  {@const edge = `rgb(${mix(79, 152, cooked)} ${mix(108, 69, cooked)} ${mix(109, 49, cooked)})`}
  <g
    stroke={edge}
    stroke-linejoin="round"
    stroke-linecap="round"
    stroke-width="1.4"
  >
    {#if tailAttached}{@render tail(cooked)}{/if}
    <path
      d="M-33 2 q-2 8 -10 12 m17 -11 q-1 7 -8 12 m15 -12 q0 6 -6 11 m14 -12 q1 6 -4 10"
      fill="none"
    />
    <path
      d="M-29 -6 Q-21 -18 -4 -16 Q14 -17 22 -2 Q26 7 21 13 L17 12 Q19 2 12 -3 Q3 -10 -10 -4 Q-20 1 -26 5 L-38 5 Q-43 5 -45 1 L-55 -7 L-41 -5 Q-36 -11 -29 -6Z"
      fill={color}
    />
    <path
      d="M-25 -9 Q-19 -3 -22 3 M-17 -13 q5 4 4 9 m6 -11 q5 4 4 9 m5 -8 q5 3 4 8 m5 -4 q4 3 3 8"
      fill="none"
      stroke-width="1.7"
    />
    <path
      d="M-42 -.5 Q-51 2 -57 -5 T-69 -8 M-42 1 Q-53 4 -60 2"
      fill="none"
      stroke-width="1.05"
    />
    <circle cx="-40" cy="-4.1" r="1.8" fill="#292b27" stroke="none" /><path
      d="M-35 -6 l4 -.5 M-20 -10 l5 -2"
      fill="none"
      stroke="#f2e9cf"
    />
  </g>
{/snippet}
{#snippet frond()}
  <g stroke="#526e3e" stroke-linecap="round" fill="none">
    <path d="M0 0 Q20 0 42 -6" stroke-width="1.8" />
    {#each [5, 13, 21, 29, 36] as x, i (x)}
      {@const y = -x * x * 0.0034}
      <path
        d="M{x} {y} q3 -4 7 -10 m-6 7 1 -6 m2 3 0 -5 M{x +
          2} {y} q4 4 9 5 m-5 -3 1 4 m0 -4 5 1"
        stroke={i % 2 ? "#68904e" : "#547e42"}
        stroke-width="1.4"
      />
    {/each}
  </g>
{/snippet}
{#snippet bulb()}
  <path
    d="M-32 3 Q-31 -12 -15 -17 Q-4 -21 9 -15 L22 -22 L36 -25 L38 -20 L24 -15 L18 -9 L36 -15 L39 -10 Q24 -4 16 6 Q7 22 -14 20 Q-30 20 -32 3Z"
    fill="#d5deb0"
    stroke="#7c925e"
    stroke-width="1.7"
  />
  <path
    d="M-29 5 Q-16 10 1 -3 T34 -22 M-26 13 Q-10 15 5 2 T34 -12 M-24 -7 Q-13 -13 -3 -12 M-30 -2 Q-13 -1 1 -12"
    fill="none"
    stroke="#a3b780"
    stroke-width="1.8"
  />
  <path
    d="M-31 -1 Q-35 5 -29 12"
    stroke="#b4a779"
    stroke-width="3"
    fill="none"
  />
{/snippet}
{#snippet vegetable(i: number, soft = 0)}
  <g transform="scale(1 {1 - 0.15 * soft})">
    {#if i % 3 === 0}{@render onionDie()}
    {:else if i % 3 === 1}<path
        d="M-5 -2 l5 -3 6 3 -2 5 -6 .5Z"
        fill="#e89950"
        stroke="#b46f40"
        stroke-width="1.1"
      /><path
        d="M-4 -2 l4 2 4 -1"
        fill="none"
        stroke="#f8bc79"
        stroke-width="1.2"
      />
    {:else}<path
        d="M-6 0 Q-3 -5 3 -4 L6 -.5 Q4 4 -3 4Z"
        fill="#cad4a0"
        stroke="#8a9b69"
        stroke-width="1.1"
      /><path
        d="M-3 1 Q0 -2 3 -2"
        fill="none"
        stroke="#edf0c3"
        stroke-width="1.2"
      />{/if}
  </g>
{/snippet}
{#snippet prawnBit(i: number, cook: number)}
  <path
    d="M-6 -1 q1 -4 4 -4 l6 1 q3 2 1 5 l-5 2 -5 -1Z"
    transform="rotate({i * 21})"
    fill={`rgb(${mix(180, 254, cook)} ${mix(199, 220, cook)} ${mix(198, 199, cook)})`}
    stroke={cook > 0.6 ? "#cc967f" : "#8daba8"}
    stroke-width="1.1"
  />
  <path d="M-3 -2 l4 -.6" stroke="#f5ebd6" stroke-width="1.3" fill="none" />
{/snippet}
{#snippet pot(fill = "#887867")}
  <g transform="translate(160 109) scale(1.27) translate(-160 -112)"
    ><SoupVessel {fill} /></g
  >
{/snippet}
{#snippet liquid(color: string, amount: number, rx: number, ry: number)}
  {#if amount > 0}
    {@const h = 1 - amount}
    {@const w = Math.sqrt(1 - h * h)}
    <!-- Only the part of the lowered surface still visible through the rim is drawn. -->
    <path
      d="M{-w} {h} A1 1 0 0 1 {w} {h} A1 1 0 0 1 {-w} {h}Z"
      transform="scale({rx} {ry})"
      fill={color}
      stroke="none"
    />
    {#if amount > 0.8}<path
        d="M{-0.76 * rx} {(-0.13 + 2 * h) * ry} q{0.11 * rx} {-0.29 *
          ry} {0.28 * rx} {-0.29 * ry} m{0.87 * rx} {0.85 * ry} {0.18 *
          rx} {-0.1 * ry}"
        stroke="#ffcca1"
        stroke-width="1.65"
        opacity={(amount - 0.8) * 4}
        fill="none"
      />{/if}
  {/if}
{/snippet}
{#snippet surface(color: string, amount = 1)}
  <g transform="translate(160 109)"
    >{@render liquid(color, amount, 76.7, 19.4)}</g
  >
{/snippet}
{#snippet simmer(t: number, strength: number)}
  {#if strength > 0}{#each bubbles as s (s.i)}
      {@const f = (t * (2 + 3 * strength) + s.i * 0.33) % 1}
      <ellipse
        cx={160 + 67 * s.x}
        cy={109 + 14 * s.y - 1.6 * f}
        rx={1 + strength * 3.7 * f}
        ry={0.65 + strength * 2.6 * f}
        opacity={Math.sin(Math.PI * f) * Math.min(1, strength * 2)}
        fill="none"
        stroke="#ffdab0"
        stroke-width="1.35"
      />
    {/each}{/if}
{/snippet}
{#snippet grit(turn: number, amount: number)}
  {#if amount > 0}<g opacity={amount}>
      {#each crumbs as s (s.i)}
        {@const a = turn * 6.28}
        <path
          d="m-1.8 -.7 2 -1.3 2.2 1.1 -.7 1.6 -2.6 -.1Z"
          fill={["#9b4e35", "#e99d66", "#93744a", "#d0b179"][s.i % 4]}
          stroke="none"
          transform="translate({160 +
            69 * (s.x * Math.cos(a) - s.y * Math.sin(a))} {109 +
            15 * (s.x * Math.sin(a) + s.y * Math.cos(a))}) rotate({s.angle})"
        />
      {/each}</g
    >{/if}
{/snippet}
{#snippet soupBowl(amount: number, color: string)}
  {@render bowl()}
  {@render liquid(color, amount, 63.6, 13.8)}
{/snippet}
{#snippet liddedBowl(color: string, lid: number, frost: number)}
  <g transform="scale(1 .60)"
    >{@render soupBowl(1, color)}
    {#if frost > 0}<g
        opacity={frost}
        stroke="#f0f3db"
        stroke-width="1.6"
        fill="none"
        ><path
          d="M-49 -1 l15 -3 9 4 14 -5 m-15 5 4 6 m43 -11 9 4 16 -4 m-16 4 5 6"
        /></g
      >{/if}
    {#if lid > 0}<g
        transform="translate(0 {-50 * (1 - lid)})"
        opacity={Math.min(1, lid * 4)}
        ><ellipse
          cy="-1"
          rx="71"
          ry="18.5"
          fill="#d4e5e2"
          fill-opacity=".41"
          stroke="#6e9a98"
          stroke-width="3"
        /><path
          d="M-66 3 q9 10 32 12 M-23 16 q9 2 19 2"
          stroke="#c6e0d5"
          stroke-width="2.3"
          fill="none"
        /></g
      >{/if}
  </g>
{/snippet}
{#snippet coldCabinet()}
  {@render fridge()}
  <rect
    x="160"
    y="17"
    width="113"
    height="38"
    rx="4"
    fill="#b7d0d3"
    stroke="#8aa4a6"
  /><path
    d="M165 20 h102 l-5 5 -7 -1 -5 3 -5 -3 -9 2 -7 -2 -6 2 -8 -2 -7 2 -7 -1 -6 2 -6 -3 -6 1 -7 -2Z"
    fill="#e9f4f0"
    stroke="none"
  />
  <path
    d="M169 47 h97 l4 5 H163Z"
    fill="#dcebe8"
    stroke="#99b1b1"
    stroke-width="1"
  /><g transform="translate(254 34) scale(.7)">{@render snowflake()}</g>
  <path d="M276 15 l32 10 v38 l-32 -9Z" fill="#d7e4dc" stroke="#8ca6a5" /><path
    d="M282 24 l20 6 v22 l-20 -6Z"
    fill="#bfd3d1"
    stroke="#a0b7b3"
  />
{/snippet}
