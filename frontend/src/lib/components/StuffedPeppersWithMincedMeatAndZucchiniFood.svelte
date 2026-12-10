<svelte:options namespace="svg" />

<script module lang="ts">
  import { mince } from "./CabbageRollFood.svelte";
  import { shred } from "./ZucchiniKitchen.svelte";
  import { tray } from "./FalafelPitaFood.svelte";

  export { wholePepper, shell, cap, seeds, filling, linedTray, cheeseStrand };
  export const peppers = Array.from({ length: 8 }, (_, i) => ({
    i,
    x: -78 + (i % 4) * 52,
    y: i < 4 ? -13 : 18,
    lidX: -94.5 + 27 * i,
  }));
  const red = ["#d95d46", "#ee8568", "#aa4534", "#f4a476", "#7b392d"];
  const gold = ["#e9ad46", "#f8cc6f", "#c18632", "#f9d783", "#89632f"];
  const skin = (i: number) => (i % 3 === 1 ? gold : red);
  const rim =
    "M-28 0 C-30 -6 -20 -10 -12 -9 Q-5 -12 2 -9 Q13 -12 19 -8 Q28 -7 28 -1 Q29 5 20 7 Q10 12 1 8 Q-9 12 -17 8 Q-27 8 -28 0Z";
  const sides =
    "C28 11 25 25 22 33 Q19 44 10 40 Q3 46 -5 40 Q-14 44 -18 38 C-24 34 -25 20 -28 0";
  const crown =
    "M-28 0 C-29 -11 -23 -17 -16 -18 Q-10 -22 -3 -17 Q4 -23 11 -18 Q20 -21 25 -14 Q29 -9 28 -1";
  const bits = [
    [-16, 0],
    [-10, -5],
    [-4, 3],
    [2, -7],
    [7, 1],
    [13, -4],
    [17, 1],
  ];
  const cheeseSites = [
    [-15, -2, -16],
    [-6, -4, 19],
    [7, -5, -12],
    [14, -1, 22],
    [-7, 2, -13],
    [5, 1, 39],
  ];
</script>

{#snippet ribs(i: number)}
  <path
    d="M-20 1 Q-21 17 -16 28 M-10 34 q3 5 5 2 M15 5 q2 15 -4 28"
    fill="none"
    stroke={skin(i)[2]}
    stroke-width="2.1"
  />
  <path
    d="M-22 5 q1 9 2 12 M-3 9 q3 8 2 16"
    fill="none"
    stroke={skin(i)[1]}
    stroke-width="3.4"
  />
{/snippet}

{#snippet crownDetails(i: number, stem: boolean)}
  <path
    d="M-23 -7 q2 -8 8 -7 M9 -13 q6 -5 12 2"
    fill="none"
    stroke={skin(i)[1]}
    stroke-width="3"
  />
  {#if stem}
    <path
      d="M-11 -14 l7 -3 Q-7 -26 -2 -32 l6 2 q-5 5 -3 13 l9 3 -8 2 -4 -2 -5 2Z"
      fill="#6c8748"
      stroke="#455936"
      stroke-width="1.7"
    />
    <path d="M-1 -29 l3 1" stroke="#b6c380" />
  {:else}
    <ellipse
      cx="0"
      cy="-15"
      rx="6"
      ry="3.4"
      fill="#82543b"
      stroke="#d5a361"
      stroke-width="1.4"
    />
  {/if}
{/snippet}

{#snippet wholePepper(i: number)}
  <path d={crown + sides + "Z"} fill={skin(i)[0]} stroke="#654434" />
  {@render ribs(i)}{@render crownDetails(i, true)}
{/snippet}

{#snippet cap(i: number, roast = 0, stem = true)}
  <path
    d={crown + "Q27 5 19 6 Q12 11 1 7 Q-9 11 -18 7 Q-25 7 -28 0Z"}
    fill={skin(i)[0]}
    stroke="#684332"
  />
  {@render crownDetails(i, stem)}
  <path
    d="M-25 -5 q2 -4 4 -5 m25 14 6 -1 m6 -11 4 3"
    fill="none"
    stroke="#8f5534"
    stroke-width="2.7"
    opacity={roast}
  />
{/snippet}

{#snippet seeds()}
  <path
    d="M-14 -1 Q-14 -7 -8 -7 Q-4 -11 1 -8 Q8 -10 12 -5 L16 -3 L8 -2 L13 3 L7 3 Q1 8 -5 4 Q-10 6 -12 2 L-17 1Z"
    fill="#ebc68a"
    stroke="#b18c60"
    stroke-width="1.4"
  />
  <g fill="#fbe5ac" stroke="#b59362" stroke-width=".9">
    {#each [[-10, -2], [-7, 2], [-4, -5], [-1, -1], [3, 3], [6, -4], [9, -1]] as xy (xy)}
      <ellipse
        cx={xy[0]}
        cy={xy[1]}
        rx="2.3"
        ry="1.5"
        transform="rotate(-22 {xy[0]} {xy[1]})"
      />
    {/each}
  </g>
{/snippet}

{#snippet filling()}
  <path
    d="M-23 0 Q-22 -6 -15 -5 Q-11 -11 -3 -8 Q2 -13 8 -8 Q17 -9 18 -5 Q25 -4 24 0 Q24 4 16 6 Q8 9 -1 6 Q-9 9 -17 5 Q-23 5 -23 0Z"
    fill="#966c48"
    stroke="#735238"
    stroke-width="1.4"
  />
  {#each bits as b, j (b)}
    <g transform="translate({b[0]} {b[1]}) rotate({j * 24}) scale(.57)"
      >{@render mince(1)}</g
    >
    {#if !(j % 2)}<g
        transform="translate({b[0] + 2} {b[1] - 1}) rotate({j * 13 -
          23}) scale(.36)">{@render shred(j)}</g
      >{/if}
  {/each}
{/snippet}

{#snippet cheeseStrand()}
  <path
    d="M-7 1 q5 -2 13 -1"
    fill="none"
    stroke="#aa925b"
    stroke-width="3.7"
  /><path
    d="M-7 .5 q5 -2 13 -1"
    fill="none"
    stroke="#fff0c1"
    stroke-width="2.8"
  />
{/snippet}

{#snippet shell(
  i: number,
  roast = 0,
  load = 0,
  cheese = 0,
  melt = 0,
  opening = true,
)}
  <path
    d={"M-28 0 Q-10 -11 3 -8 Q24 -11 28 -1 " + sides + "Z"}
    fill={skin(i)[0]}
    stroke="#674434"
  />
  {@render ribs(i)}
  <g fill="none" stroke="#875135" opacity={roast} stroke-width="2.3">
    <path d="M-22 15 q-1 6 3 8 m-1 7 3 5 M12 35 q4 -4 3 -8 M20 15 l1 -4" />
  </g>
  {#if opening}
    <path d={rim} fill={skin(i)[3]} stroke={skin(i)[2]} stroke-width="1.9" />
    <path
      d="M-22 -1 Q-22 -6 -13 -6 Q-6 -9 1 -5 Q8 -8 15 -5 Q23 -6 22 0 Q21 5 13 4 Q5 8 -1 4 Q-8 8 -14 4 Q-21 5 -22 -1Z"
      fill={skin(i)[4]}
      stroke={skin(i)[2]}
      stroke-width="1.3"
    />
    <path
      d="M-18 0 q3 -4 7 -3 M3 2 q3 -3 6 -3"
      fill="none"
      stroke={skin(i)[2]}
      stroke-width="1.5"
    />
    {#if load > 0}<g
        transform="translate(0 {2 - 2 * load}) scale({Math.sqrt(load)} {load})"
        >{@render filling()}</g
      >{/if}
    {#if cheese > 0}
      {#each cheeseSites as c, j (c)}
        {#if cheese >= (j + 0.5) / cheeseSites.length}<g
            transform="translate({c[0]} {c[1] - 2}) rotate({c[2]})"
            >{@render cheeseStrand()}</g
          >{/if}
      {/each}
      <path
        d="M-21 -2 Q-15 -9 -7 -6 Q-3 -10 3 -7 Q12 -10 18 -5 Q27 -2 17 2 Q12 2 13 7 Q12 12 9 7 L8 3 Q2 5 -2 2 Q-8 6 -13 2 Q-18 4 -21 -2Z"
        fill="#ffebac"
        stroke="#d0ad71"
        stroke-width="1.3"
        opacity={melt}
      />
    {/if}
  {:else}
    <path
      d="M-27 0 Q-22 7 -14 5 Q-6 10 2 5 Q13 9 20 4 Q25 4 28 -1"
      fill="none"
      stroke={skin(i)[3]}
      stroke-width="3"
    />
  {/if}
{/snippet}

{#snippet linedTray()}
  <g transform="scale(1.06 1.53) translate(-158 -109)">
    {@render tray()}
    <path
      d="M59 85 l16 2 30 -3 44 2 38 -2 36 2 21 -4 9 11 -2 4 14 38 -29 -1 -43 3 -44 -2 -34 2 -39 -2 -26 2 4 -17Z"
      fill="#eee3c9"
      stroke="#b8aa8a"
      stroke-width="1.1"
    />
    <path
      d="M59 85 l8 8 -6 21 m175 -27 8 -5 3 10 m5 35 10 6"
      fill="none"
      stroke="#ccbfa2"
      stroke-width="1.2"
    />
  </g>
{/snippet}
