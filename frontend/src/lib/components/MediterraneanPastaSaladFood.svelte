<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { bowl } from "./ZucchiniKitchen.svelte";
  import { tuna } from "./TunaNicoiseFood.svelte";
  export {
    plum,
    farfalle,
    olive,
    ring,
    pearl,
    leaf,
    foodDefs,
    plumBit,
    leafBit,
    bite,
    dish,
    salad,
  };
  const counts = {
    tomato: 12,
    basil: 8,
    pasta: 21,
    olive: 12,
    cheese: 9,
    tuna: 9,
  };
  export type Kind = keyof typeof counts;
  // SAFETY: Kind is derived from this counts literal, with no keys added before enumeration.
  const kinds = Object.keys(counts) as Kind[];
  export const pieces = kinds
    .flatMap((kind, k) =>
      sites(counts[kind]).map((s) => {
        const a = 1.19 * k + 0.44,
          u = s.x * Math.cos(a) - s.y * Math.sin(a),
          v = s.x * Math.sin(a) + s.y * Math.cos(a);
        return {
          ...s,
          kind,
          key: kind + s.i,
          u,
          v,
          angle: kind === "tomato" ? 61 + s.angle : s.angle,
          order: s.i / (counts[kind] - 1),
        };
      }),
    )
    .sort((a, b) => a.v - b.v);
  export type Piece = (typeof pieces)[number];
  export const batch = (k: Kind) =>
    pieces.filter((s) => s.kind === k).sort((a, b) => a.i - b.i);
  export const batches = {
    tomato: batch("tomato"),
    basil: batch("basil"),
    pasta: batch("pasta"),
    olive: batch("olive"),
    cheese: batch("cheese"),
    tuna: batch("tuna"),
  };
  export const stages: Kind[][] = [
    ["tomato"],
    ["tomato", "basil"],
    ["tomato", "basil", "pasta"],
    ["tomato", "basil", "pasta", "olive", "cheese", "tuna"],
  ];
  export const xAt = (s: Piece) => 160 + s.u * 79;
  export const yAt = (s: Piece) => 124 + s.v * 16 - 4 * (1 - s.u * s.u);
  export const center = (i: number) => (i % 4 < 2 ? -8 : 8);
  const plumTomatoOutline =
    "M0 -21 C10 -22 16 -14 16 -2 C17 9 12 20 1 21 C-10 22 -16 13 -16 1 C-17 -12 -11 -21 0 -21Z";
</script>

{#snippet farfalle(soft = 1)}
  <g
    transform="scale({0.82 + 0.18 * soft} {0.79 + 0.21 * soft})"
    stroke-width="1.05"
    stroke="#ae803e"
  >
    <path
      d="M-12 -7.5 Q-7 -7 -1.5 -2.4 Q0 -3 1.6 -2.5 Q6 -7 12 -7.4 L11 -4.7 12.8 -3 11.3 -.8 13 1.3 11.4 3.2 12.6 6.7 Q7 7.5 1.4 2.4 L-1.6 2.6 Q-7 7 -12.4 6.8 L-11 4.1 -13 2.3 -11.4 .3 -13 -1.7 -11 -4Z"
      fill={`hsl(42 80% ${60 + 14 * soft}%)`}
    />
    <path
      d="M-10 -4 Q-4 -1 -1.1 .7 M-9 4.3 Q-4 3 -.9 .3 M2 -.1 Q7 -4.8 10 -4 M1.8 1.4 Q5 1.1 10 4.6"
      fill="none"
      stroke="#cf9d4b"
      stroke-width="1.05"
    />
    <path
      d="M-1.6 -2.2 Q.8 -3.2 2 -1.7 L1.6 2.3 Q-.2 3.1 -1.5 2Z"
      fill="#dfb15d"
    /><path
      d="M-8 -5.3 l4.4 2.1 m8.5 5.2 3.2 1.5"
      fill="none"
      stroke="#fff0bb"
    />
  </g>
{/snippet}
{#snippet plum()}
  <path
    d={plumTomatoOutline}
    fill="#de4b37"
    stroke="#9f362a"
    stroke-width="1.8"
  />
  <path
    d="M-11 -7 q1 -7 6 -9 M8 13 q-2 3 -5 4"
    fill="none"
    stroke="#f89068"
    stroke-width="2.3"
  />
  <path d="m-1 -18 3 -.2" stroke="#af5133" stroke-width="1.6" />
{/snippet}
{#snippet leaf()}
  <path
    d="M-18 2 Q-15 -8 -4 -10 Q10 -13 20 -3 Q14 8 3 10 Q-10 13 -18 2Z"
    fill="#659752"
    stroke="#40693e"
    stroke-width="1.6"
  />
  <path
    d="M-19 3 Q-1 -1 17 -3 M-9 1 l4 -6 M0 -.7 l4 6 M6 -1.8 l4 -5"
    fill="none"
    stroke="#acd08a"
    stroke-width="1.3"
  />
{/snippet}
{#snippet foodDefs(id: string)}
  <defs>
    <g id="{id}-plum">{@render plum()}</g><g id="{id}-leaf">{@render leaf()}</g>
    <clipPath id="{id}-flesh"><path d={plumTomatoOutline} /></clipPath>
    {#each [0, 1, 2, 3] as i (i)}
      <clipPath id="{id}-q{i}"
        ><rect
          x={i < 2 ? -22 : 0}
          y={i % 2 === 0 ? -24 : 0}
          width="22"
          height="24"
        /></clipPath
      >
    {/each}
    <clipPath id="{id}-leaf0"
      ><path
        d="M-25 -16 H-1 L1 -7 -2 -5 1 -2 -1 1 2 3 -1 6 1 10 -1 16 H-25Z"
      /></clipPath
    >
    <clipPath id="{id}-leaf1"
      ><path
        d="M-1 -16 H25 V16 H-1 L1 10 -1 6 2 3 -1 1 1 -2 -2 -5 1 -7Z"
      /></clipPath
    >
  </defs>
{/snippet}
<!-- The two crossing cuts divide one stationary plum into four solid pieces. -->
{#snippet plumBit(id: string, i: number, opened = 1, cut = 1)}
  {@const q = i % 4}
  {@const sign = q < 2 ? -1 : 1}
  <g transform="translate({-center(i)} {i % 2 === 0 ? 10 : -10})"
    ><g clip-path="url(#{id}-q{q})">
      <use href="#{id}-plum" />
      <g clip-path="url(#{id}-flesh)">
        <g transform="scale({sign} 1)" opacity={opened}>
          <path
            d="M0 -21 Q8 -18 10 -7 Q14 8 2 21 H0Z"
            fill="#ee8059"
            stroke="#bc4e39"
            stroke-width="1"
          />
          <path
            d="M3 -13 l1.8 2 M6 -6 l1.3 2 M6 4 l-1.6 2 M3 12 l-1 2"
            stroke="#ffda91"
            fill="none"
            stroke-width="2.1"
          />
        </g>
        <g transform="scale({sign} {i % 2 === 0 ? -1 : 1})" opacity={cut}>
          <path
            d="M0 0 H17 Q11 6 1 4Z"
            fill="#f3a372"
            stroke="#ba543b"
            stroke-width="1"
          />
          <path d="m6 2 2.4 -.5" stroke="#ffdf9a" stroke-width="1.7" />
        </g>
      </g>
    </g></g
  >
{/snippet}
{#snippet leafBit(id: string, i: number)}
  <g
    transform="translate({i % 2 ? -9 : 9} 0)"
    clip-path="url(#{id}-leaf{i % 2})"><use href="#{id}-leaf" /></g
  >
{/snippet}
{#snippet olive()}
  <path
    d="M-22 0 C-22 -8 -13 -12 -1 -12 C12 -13 22 -6 22 0 C22 8 11 13 -2 12 C-16 12 -22 7 -22 0Z"
    fill="#9aab52"
    stroke="#647138"
    stroke-width="1.7"
  />
  <ellipse
    cx="17.4"
    cy="-.7"
    rx="2.9"
    ry="4.2"
    fill="#626b33"
    stroke="#798544"
    stroke-width=".8"
  /><path
    d="M-14 -5 q7 -5 15 -3.6"
    fill="none"
    stroke="#cad37f"
    stroke-width="2.3"
  />
{/snippet}
{#snippet ring(i: number, face = 1)}
  <g
    transform="scale({0.45 + 0.55 * face} {i % 4 === 0 || i % 4 === 3
      ? 0.85
      : 1})"
    stroke-linejoin="round"
  >
    <path
      fill-rule="evenodd"
      d="M-8 .3 C-8 -6.6 -4.2 -10.6 .8 -10.5 C6 -10.5 8.8 -6 8.4 .3 C8.6 6.3 5.1 10.1 0 10.4 C-5 10.7 -8.3 6.4 -8 .3Z M-2.8 -1 C-3.4 2.7 -1.3 5 1 4.4 C3.5 4.1 4 1.5 3.7 -.8 C3 -4.5 .4 -5.1 -1.2 -4 Q-2.8 -3 -2.8 -1Z"
      fill="#b5bf65"
      stroke="#6e793c"
      stroke-width="1.35"
    />
    <path
      d="M-5.8 -2 q.2 -4 3.6 -5.7 M4.5 6.8 Q1 9 -2.2 8"
      fill="none"
      stroke="#d7da90"
      stroke-width="1.3"
    />
  </g>
{/snippet}
{#snippet pearl(i: number)}
  <g transform="rotate({(i % 3) * 13})"
    ><path
      d="M-8 -.6 C-8.3 -5.4 -4.5 -8.2 .3 -7.9 C5.5 -8.2 8.4 -4.6 8.2 .6 C8.1 5.3 5 8.1 .4 8.2 C-4.9 8.3 -8 5 -8 -.6Z"
      fill="#faf3dc"
      stroke="#b6ab8c"
      stroke-width="1.25"
    /><path
      d="M-4.6 -2.7 q1 -2.8 4.2 -2.8"
      fill="none"
      stroke="#fffefa"
      stroke-width="2.2"
    /><path
      d="M2.2 5.8 q2.9 -.4 3.6 -3"
      fill="none"
      stroke="#ddd1b1"
      stroke-width="1.6"
    /></g
  >
{/snippet}
{#snippet bite(id: string, s: Piece, oil = 0, pepper = 0)}
  {#if s.kind === "tomato"}<g transform="scale(1.03 .81)"
      >{@render plumBit(id, s.i)}</g
    >
  {:else if s.kind === "basil"}<g transform="scale(.60)"
      >{@render leafBit(id, s.i)}</g
    >
  {:else if s.kind === "pasta"}{@render farfalle()}
  {:else if s.kind === "olive"}<g transform="scale(.68)">{@render ring(s.i)}</g>
  {:else if s.kind === "cheese"}{@render pearl(s.i)}{:else}{@render tuna(
      s.i,
    )}{/if}
  {#if oil > 0}<path
      d={s.kind === "tomato" ? "M-1 -5 q2 -1.5 2 -3" : "M-5 -.8 q1.5 -2 4 -2.2"}
      stroke="#ffdf8d"
      stroke-width="1.5"
      opacity={oil * 0.88}
      fill="none"
    />{/if}
  {#if pepper > 0 && s.i % 3 === 0}<g
      fill="#504339"
      stroke="none"
      opacity={pepper}
      ><circle cx="-2" cy="-2" r="1" /><ellipse
        cx="2.6"
        cy=".4"
        rx=".85"
        ry=".65"
      /></g
    >{/if}
{/snippet}
{#snippet dish()}<g transform="translate(160 125) scale(1.36 1.10)"
    >{@render bowl()}</g
  >{/snippet}
{#snippet salad(id: string, stage: number, oil = 0, pepper = 0)}
  {#each pieces as s (s.key)}{#if stages[stage].includes(s.kind)}<g
        transform="translate({xAt(s)} {yAt(s)}) rotate({s.angle})"
        >{@render bite(id, s, oil, pepper)}</g
      >{/if}{/each}
{/snippet}
