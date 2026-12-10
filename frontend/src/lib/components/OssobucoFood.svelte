<svelte:options namespace="svg" />

<script module lang="ts">
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { measuringCup } from "./CarbonaraFood.svelte";
  import { plate } from "./PierogiFood.svelte";
  import Skillet from "./Skillet.svelte";
  import SoupVessel from "./SoupVessel.svelte";

  export {
    shank,
    mirepoix,
    lemon,
    anchovy,
    anchovyMash,
    pot,
    lid,
    bay,
    platter,
    cupPour,
    skilletPour,
    stream,
    bubbles,
    paste,
  };
  export const potSites = [
    [126, 87],
    [191, 86],
    [123, 106],
    [188, 106],
  ];
  export const panSites = [
    [113, 109],
    [179, 108],
    [110, 131],
    [175, 131],
  ];
  export const plateSites = [
    [124, 114],
    [196, 114],
    [115, 139],
    [192, 139],
  ];
  const face =
    "M-42 -3 C-44 -12 -32 -19 -20 -17 C-12 -23 1 -21 9 -17 C23 -20 38 -13 40 -4 C45 4 38 11 28 12 C18 19 6 17 -2 14 C-14 19 -28 15 -31 10 Q-42 9 -42 -3Z";
  const vegColors = ["#e99745", "#d2dda0", "#f4e3b5", "#86aa65"];
  const dice = Array.from({ length: 64 }, (_, i) => {
    const r = Math.sqrt((i + 0.5) / 64),
      a = i * 2.4;
    return {
      x: 87 * r * Math.cos(a),
      y: 20 * r * Math.sin(a),
      a: (i * 49) % 155,
      c: vegColors[i % 4],
    };
  });
  const flourMarks = Array.from({ length: 42 }, (_, i) => {
    const a = i * 2.4,
      r = Math.sqrt((i + 0.4) / 42);
    return [35 * r * Math.cos(a), 13 * r * Math.sin(a) - 2];
  });
</script>

<!-- Cross-cut hind shank: cream cortical ring around the marrow, individual muscle lobes, and a visible cut edge. -->
{#snippet shank(brown = 0, flour = 0, tied = 1, depth = 0, glaze = 0)}
  {@const h = 15 * (1 - depth)}
  <path
    d="M-42 -3 Q-28 3 -14 3 L33 -5 L41 -4 l0 {h} C39 {8 + h} 35 {11 +
      h} 29 {12 + h} Q19 {20 + h} 0 {15 + h} Q-17 {20 + h} -30 {11 +
      h} Q-42 {10 + h} -42 {h - 3}Z"
    fill="#b87664"
  />
  <path
    d="M-42 -3 Q-28 3 -14 3 L33 -5 L41 -4 l0 {h} C39 {8 + h} 35 {11 +
      h} 29 {12 + h} Q19 {20 + h} 0 {15 + h} Q-17 {20 + h} -30 {11 +
      h} Q-42 {10 + h} -42 {h - 3}Z"
    fill="#805036"
    opacity={brown}
  />
  <path d={face} fill="#d8907e" />
  <path d={face} fill="#a8653c" opacity={brown} />
  <path
    d="M-37 -5 Q-29 -14 -18 -12 Q-7 -17 -7 -12 C-14 -5 -18 -1 -26 0 Q-36 3 -37 -5Z M13 -13 Q26 -16 35 -7 Q21 -8 19 -3Z M-15 10 Q-7 4 0 6 Q7 9 15 11 Q2 14 -5 11Z"
    fill={brown > 0.55 ? "#8a4c30" : "#c87b6d"}
    stroke="none"
  />
  <path
    d="M-36 4 Q-27 9 -16 1 L-9 -4 M3 5 Q0 11 -7 13 M12 -8 Q20 -9 24 -14 M19 2 Q29 3 35 7"
    fill="none"
    stroke={brown > 0.55 ? "#c28e5a" : "#f2c9ad"}
    stroke-width="2.3"
  />
  <path
    d="M-9 -8 Q-6 -15 2 -13 C9 -15 17 -10 17 -4 Q16 3 10 5 Q3 10 -4 5 Q-12 2 -9 -8Z"
    fill="#ebdbb3"
    stroke="#856c50"
    stroke-width="1.5"
  />
  <path
    d="M-4 -6 Q-2 -10 3 -9 Q11 -11 12 -5 Q13 -1 8 1 Q2 5 -2 1 Q-6 0 -4 -6Z"
    fill={brown > 0.65 ? "#b29368" : "#cfaa8a"}
    stroke="#ac8c68"
    stroke-width="1.1"
  />
  <path d="M-2 -5 q3 -3 7 -2" fill="none" stroke="#e9cdaa" stroke-width="1.6" />
  {#if flour > 0}
    <path d={face} opacity={flour * 0.21} fill="#fff7de" stroke="none" />
    <g fill="#f2e7cb" stroke="none" opacity={flour}>
      {#each flourMarks as m (m)}<ellipse
          cx={m[0]}
          cy={m[1]}
          rx="1.9"
          ry="1.1"
        />{/each}
    </g>
  {/if}
  {#if tied > 0 && depth < 0.7}
    <g
      stroke="#f1d8a8"
      stroke-width="2.3"
      fill="none"
      opacity={tied * (1 - depth)}
    >
      <path
        pathLength="1"
        stroke-dasharray="{tied} 2"
        d="M-42 3 Q-41 13 -29 15 Q-16 25 -2 21 Q15 27 30 18 Q41 15 41 5"
      />
      {#if tied > 0.82}<path
          d="M-13 21 q-11 -9 -9 -6 q2 8 11 6 q7 -5 8 -2 q1 4 -8 3 l7 6 m-6 -6 -3 7"
        />{/if}
    </g>
  {/if}
  {#if glaze > 0}
    <path
      d="M-36 -6 Q-29 -13 -18 -12 Q-13 -13 -11 -10 Q-16 -5 -16 -2 Q-19 3 -27 4 Q-34 7 -37 2Z M11 7 Q18 1 32 3 Q38 4 35 8 Q27 14 17 13 Q13 12 11 7Z"
      fill="#975432"
      stroke="none"
      opacity={glaze}
    />
    <path
      d="M-31 -6 q6 -5 11 -4 m37 18 q6 -3 10 -3"
      stroke="#e7ae6a"
      stroke-width="1.45"
      fill="none"
      opacity={glaze}
    />
  {/if}
{/snippet}

{#snippet mirepoix(wilt: number, stir = 0)}
  <g transform="translate(160 93)" stroke="#897751" stroke-width=".75">
    {#each dice as d (d)}
      <g
        transform="translate({d.x +
          3.4 * Math.sin(d.a + stir) * Math.sin(stir)} {d.y +
          1.6 * Math.cos(d.a + stir) * Math.sin(stir)}) rotate({d.a +
          9 * Math.sin(stir)}) scale(1 {1 - 0.38 * wilt})"
      >
        <path d="M-3 -2 l5 -1 2 3 -2 2 -5 -1Z" fill={d.c} />
      </g>
    {/each}
  </g>
{/snippet}

{#snippet lemon()}
  <path
    d="M-16 -3 Q-8 -7 0 -2 Q6 3 16 -1 L13 4 Q6 8 -2 3 Q-8 -2 -16 1Z"
    fill="#eabf46"
    stroke="#aa812a"
    stroke-width="1.1"
  />
  <path
    d="M-13 -3 q6 -2 12 2"
    fill="none"
    stroke="#fff0ad"
    stroke-width="1.3"
  />
{/snippet}
{#snippet bay()}
  <path
    d="M-14 4 Q-8 -9 11 -6 Q13 6 -12 5Z"
    fill="#858952"
    stroke="#545c37"
    stroke-width="1"
  />
  <path
    d="M-15 6 L8 -4 m-12 6 -1 -4 m6 2 3 1"
    fill="none"
    stroke="#ced19b"
    stroke-width="1"
  />
{/snippet}
{#snippet anchovy()}
  <path
    d="M-24 0 C-18 -9 -1 -7 8 -3 Q17 1 24 -2 Q17 7 6 4 Q-5 -2 -18 3Z"
    fill="#ad7a62"
    stroke="#66574c"
    stroke-width="1.4"
  />
  <path
    d="M-20 0 Q-8 -6 5 -1 T20 0"
    stroke="#cdc2a9"
    stroke-width="2"
    fill="none"
  />
  <path
    d="M-11 -3 l3 2 m4 -3 3 2 m4 -1 2 2"
    stroke="#7f6657"
    stroke-width="1"
  />
{/snippet}
{#snippet anchovyMash()}
  <path
    d="M-18 2 Q-22 -4 -16 -6 Q-14 -12 -6 -9 Q-1 -12 6 -8 Q15 -10 15 -5 Q24 -3 18 2 Q12 6 5 4 Q-6 8 -12 4Z"
    fill="#9c725e"
    stroke="#795440"
    stroke-width="1.4"
  />
  <path
    d="M-14 -2 q7 -5 13 -3 m-8 7 q7 -5 13 -4 m-3 5 10 -4"
    stroke="#d5b39a"
    fill="none"
    stroke-width="1.4"
  />
{/snippet}
{#snippet paste()}
  <path
    d="M-18 4 C-23 -1 -15 -7 -10 -8 Q-8 -15 2 -13 Q13 -15 10 -8 Q23 -5 20 2 Q13 9 2 7 Q-11 10 -18 4Z"
    fill="#ac3827"
    stroke="#763120"
    stroke-width="1.5"
  />
  <path
    d="M-9 -6 q10 -6 16 -3 m-19 10 q9 4 20 0"
    fill="none"
    stroke="#d96239"
    stroke-width="2"
  />
{/snippet}

{#snippet pot(fill = "#826847")}
  <g transform="translate(160 93) scale(1.55 1.52) translate(-160 -112)"
    ><SoupVessel {fill} /></g
  >
{/snippet}
{#snippet lid()}
  <path
    d="M-102 0 C-95 -9 -74 -11 -62 -19 Q-36 -37 0 -36 Q38 -36 66 -19 Q75 -12 92 -10 Q104 -7 102 0 Q95 17 0 21 Q-83 20 -100 5Z"
    fill="#be674b"
  />
  <ellipse rx="100" ry="20" fill="none" stroke="#934932" stroke-width="1.8" />
  <path
    d="M-72 -12 Q-49 -26 -24 -28 M-92 3 Q-53 17 -16 16"
    fill="none"
    stroke="#e3a37a"
    stroke-width="3"
  />
  <path d="M-11 -35 v-6 q0 -6 11 -6 t11 6 v6 q-10 5 -22 0Z" fill="#534b42" />
{/snippet}
{#snippet platter()}
  <g transform="translate(160 128) scale(1.85 1.85)">{@render plate()}</g>
{/snippet}
{#snippet stream(
  x: number,
  y: number,
  tx: number,
  ty: number,
  color: string,
  width: number,
  amount: number,
)}
  {#if amount > 0}
    <path
      d="M{x} {y} Q{tx} {y + 8} {tx} {ty}"
      fill="none"
      stroke={color}
      stroke-width={width * amount}
    />
    <ellipse
      cx={tx}
      cy={ty}
      rx={1 + 5 * amount}
      ry={1.6 * amount}
      fill="none"
      stroke={color}
      stroke-width={1.3 * amount}
    />
  {/if}
{/snippet}
{#snippet cupPour(
  t: number,
  x: number,
  y: number,
  tx: number,
  ty: number,
  color: string,
  level = 1,
  size = 0.82,
)}
  {@const tip = ease(t, 0.04, 0.23) - ease(t, 0.84, 0.99)}
  {@const flow = ease(t, 0.22, 0.29) - ease(t, 0.73, 0.83)}
  <g transform="translate(0 {-12 * (1 - tip)})">
    {@render stream(x, y, tx, ty, color, 4.7, flow)}
    <g
      transform="translate({x} {y}) rotate({-61 *
        tip}) scale({size}) translate(27 25)"
    >
      {@render measuringCup(level * (1 - part(t, 0.24, 0.8)), color)}
    </g>
  </g>
{/snippet}
<!-- The left lip is the pan's pivot. The last of the reduction pools against it. -->
{#snippet skilletPour(
  t: number,
  x: number,
  y: number,
  tx: number,
  ty: number,
  color: string,
)}
  {@const tip = ease(t, 0.04, 0.3) - ease(t, 0.84, 1)}
  {@const level = 1 - part(t, 0.28, 0.8)}
  {@render stream(
    x,
    y,
    tx,
    ty,
    color,
    5.5,
    ease(t, 0.27, 0.34) - ease(t, 0.73, 0.83),
  )}
  <g
    transform="translate({x} {y}) rotate({-38 *
      tip}) scale(.47) translate(-44 -118)"
  >
    <Skillet metalHandle />
    {#if level > 0}<ellipse
        cx={mix(144, 53 + 32 * level, tip)}
        cy="119"
        rx={mix(79, 35, tip) * level}
        ry={mix(24, 13, tip) * level}
        fill={color}
        stroke="none"
      />{/if}
  </g>
{/snippet}
{#snippet bubbles(
  t: number,
  x: number,
  y: number,
  width: number,
  height: number,
  intensity: number,
)}
  <g fill="none" stroke="#f1cd9b" stroke-width="1.6" opacity={intensity}>
    {#each [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] as i (i)}
      {@const f = (t * 3 + i * 0.31) % 1}
      <ellipse
        cx={x + Math.cos(i * 2.4) * width * Math.sqrt((i + 0.5) / 10)}
        cy={y + Math.sin(i * 2.4) * height * Math.sqrt((i + 0.5) / 10)}
        rx={1 + f * 3.1}
        ry={0.6 + f * 1.65}
        opacity={1 - f}
      />
    {/each}
  </g>
{/snippet}
