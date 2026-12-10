<svelte:options namespace="svg" />

<script module lang="ts">
  import { potatoRound } from "./PotatoCasseroleDish.svelte";
  import { egg } from "./MushroomCroquetteFood.svelte";
  import { spinach } from "./ChickenGratinFood.svelte";
  import { openedCan } from "./ChiliConCarneFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  export {
    potato,
    eggFace,
    fillet,
    tomatoBit,
    tuna,
    tunaTin,
    crescent,
    saladBit,
    vinaigrette,
  };
  export const rounds = Array.from({ length: 15 }, (_, i) => {
    const col = i % 5,
      row = Math.floor(i / 5);
    return {
      i,
      x: 160 + (col - 2) * (36 + row * 2) + (row % 2 ? 3 : -2),
      y: 89 + 21 * row,
      a: ((i * 23) % 32) - 16,
      bx: (col - 2) * 25 + (row % 2 ? 5 : 0),
      by: (row - 1) * 7 - 3 * Math.cos(col),
      size: col === 0 || col === 4 ? 0.78 : 0.97,
    };
  });
  export const eggs = [
    [117, 101],
    [203, 101],
    [117, 147],
    [203, 147],
  ];
  export const yolks = [
    [-0.7, -0.31, -34],
    [-0.26, -0.64, 12],
    [0.23, -0.65, -14],
    [0.68, -0.31, 32],
    [-0.67, 0.29, -55],
    [-0.24, 0.53, 48],
    [0.23, 0.56, -32],
    [0.68, 0.22, 46],
  ];
  export const dressingBits = sites(31);
  export const kinds = ["onion", "spinach", "tuna", "potato"] as const;
  export type Kind = (typeof kinds)[number];
  const counts = [12, 25, 17, 15];
  export const batches = kinds.map((kind, k) =>
    sites(counts[k]).map((s) => {
      const a = 1.34 * k,
        u = s.x * Math.cos(a) - s.y * Math.sin(a),
        v = s.y * Math.cos(a) + s.x * Math.sin(a);
      return {
        ...s,
        kind,
        u,
        v,
        groupX: [-0.45, -0.04, 0.45, 0.08][k] + s.x * 0.52,
        groupY: [-0.1, -0.42, -0.02, 0.37][k] + s.y * 0.48,
      };
    }),
  );
</script>

{#snippet potato(i: number, gold = 0, oil = 0, seasoned = 0)}
  <!-- The skin remains as the red-brown band around each thick round. -->
  <path
    d="M-18 -1 C-15 -10 15 -11 18 -1 L18 3 C14 12 -14 12 -18 3Z"
    fill="#ab6345"
    stroke="#774936"
    stroke-width="1.3"
  />
  {@render potatoRound(gold, i)}
  <path
    d="M-13 6 q3 1.7 5 1.6 m13 -.5 3 -1"
    stroke="#e8b17d"
    fill="none"
    stroke-width="1.1"
  />
  <path
    d="M-11 -4 q4 -2.7 9 -2.6 m4 7 3 -.5"
    stroke="#fff0ab"
    stroke-width="1.8"
    fill="none"
    opacity={oil * 0.88}
  />
  <g opacity={seasoned} stroke="none"
    ><ellipse cx="-4" cy="1" rx="1" ry=".76" fill="#584231" /><circle
      cx="7"
      cy="-4"
      r=".87"
      fill="#644733"
    /><path d="m1 -4 1.3 -.8 .7 .8 -1.2 .9Z" fill="#fff7de" /></g
  >
{/snippet}

{#snippet eggFace()}
  {@render egg(false)}
  <path
    d="M-13 4 C-13 -6 -6 -21 0 -21 C7 -22 14 -6 14 4 C15 15 7 21 -1 20 C-9 20 -14 13 -13 4Z"
    fill="#fff9e7"
    stroke="#d5cdb6"
    stroke-width=".9"
  />
  <ellipse
    cx=".4"
    cy="4"
    rx="10"
    ry="11.4"
    fill="#efbb43"
    stroke="#ce9931"
    stroke-width="1.1"
  />
  <path
    d="M-6 2 q1 -6 6 -6 m4 15 2 -2"
    fill="none"
    stroke="#ffdc85"
    stroke-width="1.7"
  />
  <circle cx="2.6" cy="2" r="1" fill="#dda836" stroke="none" />
{/snippet}

{#snippet fillet()}
  <!-- A flattened, oil-packed tomato half, with its puckered lobes and seed cavities. -->
  <path
    d="M-43 1 Q-42 -8 -34 -8 L-28 -11 Q-23 -15 -16 -12 Q-9 -16 -4 -13 Q3 -16 11 -12 L19 -13 L23 -10 Q31 -11 35 -7 Q44 -6 43 0 Q40 7 33 7 L27 11 L16 10 Q7 15 1 11 Q-9 15 -14 11 L-24 12 L-29 8 Q-40 9 -43 1Z"
    fill="#963d32"
    stroke="#672c29"
    stroke-width="1.8"
  />
  <path
    d="M-37 0 q8 -1 12 -7 l9 -2 -5 5 -10 3Z M-25 6 q13 -2 17 -8 l10 -5 -8 10 -11 4Z M1 5 q9 -9 18 -11 l7 1 -11 4 -8 7Z M20 6 q9 -6 15 -6 l4 -3"
    fill="#bd5840"
    stroke="#743129"
    stroke-width="1.1"
  />
  <path
    d="M-38 -2 l5 -2 m7 11 4 -1 M-11 -9 q4 -2 7 -2 M12 7 l6 -2 m11 -8 5 .4"
    fill="none"
    stroke="#ef9d63"
    stroke-width="1.7"
  />
  <path
    d="M-24 -.5 l2 -1 m8 5 2 -1 m16 -6 2 -1 m12 6 2 -1"
    fill="none"
    stroke="#e2ac71"
    stroke-width="1.5"
  />
{/snippet}
{#snippet tomatoBit(i: number)}
  <path
    d={i % 2
      ? "M-4 -.6 l2.2 -2.5 4.1 .7 1.9 2.4 -3 2 -3.2 -.4Z"
      : "M-3.7 -1.8 l3.6 -1.2 3.4 .9 -.8 3.8 -4.5 .8Z"}
    fill={i % 3 ? "#ac4935" : "#8d392f"}
    stroke="#743529"
    stroke-width=".78"
  />
  <path d="M-1.6 -1 l2 -.4" fill="none" stroke="#ed9462" stroke-width=".84" />
{/snippet}
{#snippet tuna(i: number)}
  <g transform="scale({i % 3 === 0 ? -0.92 : 1} 1)">
    <path
      d="M-12 1 l2 -5 3 .3 2 -3.1 3.5 .8 1.2 -1.2 5.2 2.5 4.5 -.2 1.5 3.4 -2.6 2.1 .5 2.3 -5.8 1.1 -3 2.5 -6 -1.6 -3.1 .5 -.7 -2.4Z"
      fill={i % 2 ? "#dca58a" : "#d69d85"}
      stroke="#936956"
      stroke-width="1.05"
    />
    <path
      d="M-8 -.6 l6.3 -3.6 m-6 6.4 9.5 -5.5 m-5.3 7 9 -5.4 m-2.7 5 5.1 -3.1"
      fill="none"
      stroke="#f1cbb0"
      stroke-width="1.45"
    />
    <path
      d="m-4.1 .8 4.4 -2.6 m2.1 3.5 4.1 -2.4"
      fill="none"
      stroke="#b97d66"
      stroke-width=".95"
    />
  </g>
{/snippet}
{#snippet tunaTin(level: number)}
  {@render openedCan("corn", 0)}
  <path
    d="M-18.7 9.3 Q0 15.4 18.7 9.3 V31 Q0 37 -18.7 31Z"
    fill="#498992"
    stroke="#496f71"
    stroke-width="1"
  />
  <path
    d="M-10 21 q7 -9 15 -1 l7 -3 v9 l-7 -4 q-8 9 -15 -.5Z"
    fill="#e6dfbb"
    stroke="#496a69"
    stroke-width="1"
  /><circle cx="-6" cy="20.5" r=".9" fill="#435f61" stroke="none" />
  {#if level > 0}<ellipse
      rx={16.6 * level}
      ry={3.5 * level}
      fill="#d5c29d"
      stroke="none"
    />{/if}
{/snippet}
{#snippet crescent()}
  <path
    d="M-16 5 C-15 -10 -3 -17 9 -13 Q17 -10 18 -1 Q13 -10 5 -10 C-4 -11 -12 -3 -14 6Z"
    fill="#e8c4d2"
    stroke="#995976"
    stroke-width="1.1"
  />
  <path
    d="M-12 2 Q-5 -14 9 -10"
    fill="none"
    stroke="#fbebe7"
    stroke-width="1.2"
  />
{/snippet}
{#snippet saladBit(kind: Kind, i: number)}
  {#if kind === "onion"}<g transform="scale(.60 .57)">{@render crescent()}</g>
  {:else if kind === "spinach"}<g transform="scale(.76 .69)"
      >{@render spinach(0)}</g
    >
  {:else if kind === "potato"}<g transform="scale(.78 .87)"
      >{@render potato(i, 1, 1, 1)}</g
    >
  {:else}<g transform="scale(.9)">{@render tuna(i)}</g>{/if}
{/snippet}
{#snippet vinaigrette(amount: number, mixed: number)}
  {#if amount > 0}<g transform="scale({Math.sqrt(amount)})"
      ><ellipse
        rx="66"
        ry="12.3"
        fill="#d3b058"
        stroke="#b4924c"
        stroke-width="1.2"
      />
      <ellipse
        rx="66"
        ry="12.3"
        fill="#b6814b"
        stroke="none"
        opacity={mixed}
      /><path
        d="M-55 -2 q13 -4 26 -4 m49 13 14 -2"
        fill="none"
        stroke="#e4c384"
        stroke-width="1.6"
      />
    </g>{/if}
{/snippet}
