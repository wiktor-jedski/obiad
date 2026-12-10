<svelte:options namespace="svg" />

<script module lang="ts">
  import { bowl } from "./ZucchiniKitchen.svelte";
  import { tray } from "./FalafelPitaFood.svelte";
  import { garlicMash } from "./PaprikaCreamPorkStewFood.svelte";
  export {
    defs,
    drumstick,
    vegetable,
    bigBowl,
    smallBowl,
    herbBits,
    coating,
    roastingPan,
  };
  export { mixingBowl };
  // Bowl and pan positions, in back-to-front order. Keep the same three legs through the roast.
  export const legs = [
    { bx: 123, by: 105, ba: -18, x: 109, y: 100, a: -22 },
    { bx: 194, by: 108, ba: 12, x: 205, y: 101, a: 12 },
    { bx: 155, by: 125, ba: -7, x: 162, y: 134, a: -8 },
  ];
  export const veg = [
    [81, 92],
    [145, 88],
    [179, 86],
    [235, 91],
    [76, 113],
    [141, 112],
    [196, 117],
    [242, 112],
    [67, 135],
    [95, 137],
    [121, 133],
    [216, 137],
    [248, 133],
    [168, 105],
  ].map(([x, y], i) => ({
    x,
    y,
    i,
    bx: 160 + (x - 157) * 0.76,
    by: 116 + (y - 111) * 0.66,
    a: ((i * 47) % 120) - 60,
    onion: [0, 2, 6, 9, 11, 13].includes(i),
  }));
  const body =
    "M-39 6 C-43 -4 -37 -15 -25 -19 C-15 -24 -2 -22 6 -17 C14 -12 23 -10 32 -13 L36 -4 C26 2 17 1 11 8 C4 14 -1 22 -15 23 C-26 24 -35 18 -39 6Z";
  const spots = [
    [-31, 3],
    [-25, -9],
    [-21, 13],
    [-17, -2],
    [-13, -14],
    [-9, 7],
    [-5, 15],
    [-1, -6],
    [5, 1],
    [9, -7],
    [19, -5],
  ];
  const bits = Array.from({ length: 34 }, (_, i) => ({
    i,
    x: Math.cos(i * 2.4) * Math.sqrt((i + 0.5) / 34),
    y: Math.sin(i * 2.4) * Math.sqrt((i + 0.5) / 34),
  }));
</script>

{#snippet defs(id: string)}
  <defs>
    <linearGradient id="{id}-raw" x2=".18" y2="1"
      ><stop stop-color="#f5d5ba" /><stop
        offset=".39"
        stop-color="#edb6a2"
      /><stop offset=".82" stop-color="#d89789" /><stop
        offset="1"
        stop-color="#c27f73"
      /></linearGradient
    >
    <linearGradient id="{id}-spiced" x2=".14" y2="1"
      ><stop stop-color="#e4a866" /><stop
        offset=".5"
        stop-color="#db8c52"
      /><stop offset="1" stop-color="#b96743" /></linearGradient
    >
    <linearGradient id="{id}-brown" x2=".23" y2="1"
      ><stop stop-color="#a55831" /><stop
        offset=".28"
        stop-color="#ebb45e"
      /><stop offset=".58" stop-color="#ce873e" /><stop
        offset="1"
        stop-color="#874322"
      /></linearGradient
    >
  </defs>
{/snippet}

{#snippet drumstick(id: string, season = 0, roast = 0, flipped = false)}
  <g
    stroke="#8f6152"
    stroke-width="1.7"
    stroke-linecap="round"
    stroke-linejoin="round"
  >
    <path
      d="M22 -11 Q34 -13 38 -18 Q40 -24 45 -22 Q49 -21 47 -16 Q53 -17 53 -12 Q53 -7 46 -7 L29 -2Z"
      fill={roast > 0.6 ? "#e7cda5" : "#f3deca"}
      stroke="#ab8d78"
    />
    <path d="M39 -17 q4 -4 5 -2 m1 8 4 -1" stroke="#fff0d6" fill="none" />
    <path d={body} fill="url(#{id}-raw)" />
    {#if season > 0}<path
        d={body}
        fill="url(#{id}-spiced)"
        opacity={season}
      />{/if}
    {#if roast > 0}<path
        d={body}
        fill="url(#{id}-brown)"
        opacity={roast}
      />{/if}
    {#if flipped}
      <path
        d="M-34 7 Q-22 19 -10 13 Q-1 6 8 5 Q15 2 22 -4 M-23 13 q8 -1 11 -7"
        fill="none"
        stroke={roast > 0.5 ? "#98572f" : "#bd8060"}
        stroke-width="2.3"
      />
    {:else}
      <path
        d="M-34 -3 Q-31 -14 -21 -15 M-18 -16 q6 -3 13 0 M-1 13 Q8 2 18 0"
        fill="none"
        stroke={roast > 0.5 ? "#f4cb84" : season > 0.5 ? "#f2bd84" : "#fbe1c8"}
        stroke-width="2.5"
      />
    {/if}
    {#each spots as [x, y], i (x)}
      <ellipse
        cx={x}
        cy={y}
        rx={1.35 + (i % 3) * 0.52}
        ry={0.8 + (i % 2) * 0.24}
        fill={roast > 0.5 ? "#935226" : "#c48f7d"}
        stroke="none"
        opacity={0.48 + roast * 0.4}
      />
      {#if season > 0}<path
          d="M{x - 1} {y + 1} l{2 + (i % 2)} {-1.3 + (i % 3)}"
          stroke={i % 3 ? "#5c6940" : "#963d28"}
          stroke-width="1.45"
          opacity={season}
        />{/if}
    {/each}
  </g>
{/snippet}

{#snippet vegetable(onion: boolean, season = 0, roast = 0)}
  {#if onion}
    <g stroke="#89586a" stroke-width="1.3">
      <path
        d="M-13 3 Q-13 -6 -6 -11 L11 -4 Q8 7 -2 12Z"
        fill={`hsl(${320 + 18 * roast} 33% ${60 - 19 * roast}%)`}
      />
      <path
        d="M-10 2 Q-10 -4 -5 -8 L8 -3 Q5 5 -2 8Z"
        fill={`hsl(${337 + 20 * roast} 44% ${87 - 17 * roast}%)`}
        stroke="#ba8a9d"
      />
      <path
        d="M-7 3 Q-6 -2 -3 -5 M-3 5 Q0 0 2 -3"
        fill="none"
        stroke="#ad7a91"
      />
    </g>
  {:else}
    <g stroke="#b3975c" stroke-width="1.3">
      <path
        d="M-16 2 Q-17 -8 -9 -12 Q1 -16 12 -8 Q17 -3 14 6 Q4 13 -8 12Z"
        fill={`hsl(${45 - 11 * roast} ${65 + 4 * roast}% ${76 - 24 * roast - 4 * season}%)`}
      />
      <path
        d="M-15 2 Q-1 4 13 -6 Q17 1 13 6 Q2 14 -9 11Z"
        fill={`hsl(${47 - 13 * roast} 72% ${87 - 19 * roast - 4 * season}%)`}
        stroke="#bc9957"
      />
      <path
        d="M-9 -6 l4 -3 m5 15 5 -2"
        fill="none"
        stroke={roast > 0.5 ? "#b5813f" : "#ead09a"}
      />
    </g>
  {/if}
  {#if season > 0}<g opacity={season}
      ><path
        d="M-10 -.5 q3 -4 6 -5 M2 6 l3 -.8"
        stroke="#e9b565"
        fill="none"
        stroke-width="2"
      /><path
        d="M-3 -4 l2 1 M4 3 l2 -1.6"
        stroke="#6e7746"
        fill="none"
        stroke-width="1.5"
      /></g
    >{/if}
{/snippet}

{#snippet herbBits(rx: number, ry: number)}
  {#each bits as b (b.i)}<path
      d="M-1.6 .8 L1.6 -.8"
      transform="translate({b.x * rx} {b.y * ry}) rotate({(b.i * 67) % 180})"
      fill="none"
      stroke={b.i % 3 ? "#526f4d" : "#83a068"}
      stroke-width="2"
    />{/each}
{/snippet}
{#snippet coating(rx: number, ry: number)}
  <ellipse {rx} {ry} fill="#c58348" stroke="#aa713f" stroke-width=".9" />
  {@render herbBits(rx * 0.94, ry * 0.88)}
  <path
    d="M{-rx * 0.86} 0 q{rx * 0.2} {-ry * 0.55} {rx * 0.42} {-ry * 0.5} M{rx *
      0.42} {ry * 0.58} l{rx * 0.2} {-ry * 0.27}"
    fill="none"
    stroke="#eebb6f"
    stroke-width="2"
  />
{/snippet}
{#snippet smallBowl(garlic: number, marinade: number)}
  {@render bowl()}
  {#if marinade < 1}<g opacity={1 - marinade}
      >{@render herbBits(30, 8)}<g
        transform="translate(13 -2) scale({0.9 * garlic})"
        >{@render garlicMash()}</g
      ></g
    >{/if}
  {#if marinade > 0}<g opacity={marinade}>{@render coating(61, 13)}</g>{/if}
{/snippet}
{#snippet bigBowl(sauce: number)}
  <g transform="translate(160 119) scale(1.43 1.22)"
    >{@render bowl()}{#if sauce > 0}<g transform="scale({Math.sqrt(sauce)})"
        >{@render coating(63, 14)}</g
      >{/if}</g
  >
{/snippet}
{#snippet mixingBowl(sauce: number)}
  <path d="M58 115 C61 151 100 181 160 181 S259 151 262 115Z" fill="#62999a" />
  <path
    d="M84 146 Q96 160 122 168"
    fill="none"
    stroke="#b9d6c7"
    stroke-width="4"
  />
  <ellipse cx="160" cy="115" rx="102" ry="44" fill="#c4dace" />
  <ellipse
    cx="160"
    cy="115"
    rx="95"
    ry="40"
    fill="#7da5a1"
    stroke-width="1.4"
  />
  {#if sauce > 0}<g transform="translate(160 115) scale({Math.sqrt(sauce)})"
      >{@render coating(92, 38)}</g
    >{/if}
{/snippet}
{#snippet roastingPan(sauce: number)}
  <path
    d="M37 140 Q37 149 42 160 Q43 165 49 165 H267 Q274 165 276 158 L279 141Z"
    fill="#657e83"
    stroke="#475c62"
  />
  <path
    d="M55 105 l-18 1 q-6 2 -7 10 q1 5 6 4 l13 -2 M260 104 l16 2 q7 0 9 10 q1 5 -5 5 l-13 -2"
    fill="none"
    stroke="#697f84"
    stroke-width="6"
  />
  {@render tray()}
  <path d="M48 154 H267" stroke="#a3b6b5" stroke-width="2" />
  {#if sauce > 0}<g transform="translate(158 114) scale({Math.sqrt(sauce)})"
      ><path
        d="M-93 17 Q-88 8 -76 3 Q-68 -12 -39 -16 Q-14 -24 11 -19 Q38 -25 61 -15 Q85 -13 91 0 Q103 9 96 16 Q68 24 48 20 Q12 24 -14 22 Q-50 26 -68 21 Q-93 26 -93 17Z"
        fill="#c88a50"
        stroke="#b87e47"
        stroke-width="1.4"
      /><path
        d="M-81 17 q14 -8 26 -6 M56 16 q16 1 30 -3"
        fill="none"
        stroke="#f2c77f"
        stroke-width="2"
      /></g
    >{/if}
{/snippet}
