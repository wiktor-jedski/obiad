<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { bacon } from "./ChickenGratinFood.svelte";
  import { bay } from "./OssobucoFood.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  export { bean, meat, rasher, pan, contents, orange, herbs, clock, waterPour };
  export const waterDelivered = (t: number) => ease(t, 0.21, 0.75);
  export const beans = sites(44);
  export const aromatics = sites(43);
  export const strips = [
    [-46, -5],
    [-5, -9],
    [38, -4],
    [-28, 8],
    [21, 9],
  ];
  // Positions relative to the centre of the saucepan or serving dish.
  export const cuts = [
    { kind: "rib", x: -40, y: -3, a: -13 },
    { kind: "rib", x: 25, y: 7, a: 12 },
    { kind: "chorizo", x: 35, y: -7, a: -16 },
    { kind: "chorizo", x: -12, y: 8, a: 15 },
    { kind: "shoulder", x: -3, y: -7, a: 3 },
    { kind: "shoulder", x: 56, y: 3, a: -8 },
    { kind: "shoulder", x: -56, y: 6, a: 4 },
  ] as const;
  export type Meat = (typeof cuts)[number]["kind"];
  export const broth = "#533335";
</script>

{#snippet waterPour(t: number, x: number, y: number, id: string)}
  {@const approach = ease(t, 0, 0.19)}
  {@const tipped = ease(t, 0.19, 0.73)}
  {@const away = ease(t, 0.76, 1)}
  {@const angle =
    (24 * approach + ((Math.atan2(46, 10) * 180) / Math.PI - 24) * tipped) *
    (1 - away)}
  {@const radians = (angle * Math.PI) / 180}
  {@const surface =
    tipped === 0
      ? Math.max(
          0,
          28 *
            (Math.tan((24 * Math.PI) / 180) * Math.cos(radians) -
              Math.sin(radians)),
        )
      : 0}
  {@const head = part(t, 0.19, 0.21)}
  {@const tail = part(t, 0.73, 0.75)}
  {#if head > tail}
    <path
      d="M{x - 4 * tail} {y - 60 + 60 * tail} Q{x - 4 * head} {y -
        60 +
        60 * tail +
        18 * (head - tail)} {x - 4 * head} {y - 60 + 60 * head}"
      fill="none"
      stroke="#90c3d0"
      stroke-width={5.5 * (1 - 0.65 * tipped)}
    />
  {/if}
  {#if away < 1}
    <g
      transform="translate({x + 80 * away} {y -
        60 -
        68 * away}) scale(.77) rotate({-angle}) translate(27 25)"
    >
      <path
        d="M19 -19 Q42 -24 36 -2 Q34 9 20 9 L20 3 Q32 3 32 -10 Q34 -16 22 -13Z"
        fill="#c6d9d4"
        stroke="#546b6e"
      />
      <path
        id="{id}-glass"
        d="M-27 -25 L-16 -23 H22 L18 21 Q0 25 -17 21Z"
        fill="#cbdedb"
        stroke="#546b6e"
      />
      {#if tipped < 1}
        <clipPath id="{id}-water"><use href="#{id}-glass" /></clipPath>
        <g clip-path="url(#{id}-water)" style="mix-blend-mode:multiply">
          <g transform="translate(-27 -25) rotate({angle})">
            <rect
              x="-80"
              y={surface}
              width="160"
              height="100"
              fill="#9acdd9"
              stroke="none"
            />
          </g>
        </g>
      {/if}
      <path
        d="M8 -19h10 M12 -9h6 M8 0h10 M12 9h5"
        fill="none"
        stroke="#506968"
        stroke-width="1.6"
      />
      <g
        fill="#384e50"
        stroke="none"
        font-size="9"
        font-family="sans-serif"
        font-weight="bold"
        ><text x="-5" y="-14">1</text><text x="-6" y="4">½</text></g
      >
    </g>
  {/if}
{/snippet}

{#snippet bean(i: number, plump = 1)}
  <g transform="scale({0.77 + 0.23 * plump})">
    <path
      d="M-7 0 C-8 -3 -5 -5 -2 -5 Q3 -6 6 -3 Q9 0 6 3 Q3 6 -2 4 C-3 2 -6 4 -7 0Z"
      fill={["#302835", "#392c38", "#2e2832", "#493747"][i % 4]}
      stroke="#251d26"
      stroke-width="1.15"
    />
    <path
      d="M-4 -.9 q.8 -1.6 3.2 -1.8"
      fill="none"
      stroke="#b3a5a9"
      stroke-width="1.2"
    />
  </g>
{/snippet}
{#snippet rasher(crisp: number)}<g transform="scale(.48 .8)"
    >{@render bacon(crisp)}</g
  >{/snippet}
{#snippet meat(kind: Meat, brown: number)}
  {#if kind === "rib"}
    <path
      d="M-22 3 q-2 -3 2 -5 l8 -3 4 5 -9 5 q-4 3 -5 -2Z M11 -4 l6 -5 q4 -2 6 1 q2 3 -2 5 l-7 4Z"
      fill="#e5cfa7"
      stroke="#987f62"
      stroke-width="1.4"
    />
    <path
      d="M-17 1 Q-14 -8 -3 -9 Q7 -11 14 -8 Q20 -7 16 0 Q12 6 0 7 Q-13 12 -17 5Z"
      fill={`hsl(${9 + 13 * brown} ${42 + brown * 4}% ${68 - brown * 30}%)`}
      stroke="#764b3c"
      stroke-width="1.5"
    />
    <path
      d="M-13 1 q7 -5 16 -5 m3 1 4 -1 M-3 4 q7 0 12 -3"
      fill="none"
      stroke={`hsl(32 54% ${83 - 24 * brown}%)`}
      stroke-width="1.8"
    />
  {:else if kind === "chorizo"}
    <path
      d="M-14 -2 Q-9 -9 -1 -7 Q3 -4 13 -7 Q18 -6 17 0 Q12 7 3 6 Q-2 2 -8 6 Q-14 8 -16 3Z"
      fill={`hsl(${12 - 4 * brown} ${67 - 15 * brown}% ${53 - 17 * brown}%)`}
      stroke="#743b2d"
      stroke-width="1.45"
    />
    <ellipse
      cx="-12"
      cy="1"
      rx="4.7"
      ry="6.4"
      transform="rotate(26 -12 1)"
      fill="#c56545"
      stroke="#85442e"
      stroke-width="1"
    />
    <path
      d="M-13 -2 l1 1 m0 3 1 -1 m6 -5 q3 -1 7 0 m7 1 3 -1"
      fill="none"
      stroke="#efb481"
      stroke-width="1.6"
    />
  {:else}
    <path
      d="M-14 -6 l14 -7 16 6 -3 13 -15 5 -12 -6Z"
      fill={`hsl(${9 + 14 * brown} 42% ${68 - 30 * brown}%)`}
      stroke="#774b40"
      stroke-width="1.6"
    />
    <path
      d="M-14 -6 l14 -7 16 6 -16 6Z"
      fill={`hsl(${10 + 14 * brown} 48% ${78 - 29 * brown}%)`}
      stroke="#925d49"
      stroke-width="1.1"
    />
    <path
      d="M0 -1 l-2 12 m-8 -16 5 2 m8 -5 4 1 M4 3 l6 -2"
      fill="none"
      stroke={`hsl(32 52% ${83 - 20 * brown}%)`}
      stroke-width="1.3"
    />
  {/if}
{/snippet}
{#snippet pan(x: number, y: number, inside: string)}
  <g transform="translate({x} {y}) scale(1.34 1.24) translate(-160 -112)"
    ><SoupVessel fill={inside} /></g
  >
{/snippet}
{#snippet contents(water: number, cooked = 0)}
  <!-- Surface coordinates use the actual inside ellipse of the shared heavy pot. -->
  <ellipse
    rx={73 + 8 * water}
    ry={14 + 5 * water}
    cy={3 - 3 * water}
    fill={water > 0
      ? `hsl(${19 - 11 * cooked} ${34 - 9 * cooked}% ${26 - 3 * cooked}%)`
      : "#a17950"}
    stroke="none"
  />
  {#each strips as s, i (s)}<g
      transform="translate({s[0]} {s[1]}) rotate({-14 + i * 11}) scale(.72)"
      >{@render rasher(1)}</g
    >{/each}
  {#each cuts as c (c)}<g
      transform="translate({c.x} {c.y + water * 2}) rotate({c.a}) scale({0.79 -
        0.09 * water})">{@render meat(c.kind, 1)}</g
    >{/each}
  {#each beans as b (b.i)}<g
      transform="translate({74 * b.x} {15 * b.y}) rotate({b.angle}) scale(.72)"
      >{@render bean(b.i)}</g
    >{/each}
  {#if water > 0}
    <ellipse
      rx="81"
      ry="19"
      fill={cooked ? broth : "#958075"}
      opacity={water * mix(0.58, 0.13, cooked)}
      stroke="none"
    />
    <g
      fill="none"
      stroke={cooked ? "#986851" : "#cbb4a0"}
      opacity={water * 0.8}
      stroke-width="1.15"
      ><path
        d="M-69 -1 q5 -2 11 -2 m30 14 q8 1 14 0 m41 -21 q6 -1 12 1 m16 16 7 -1"
      /></g
    >
  {/if}
  {#each [-1, 1] as side (side)}<g
      transform="translate({side * 24} {-6 + side * 2}) rotate({side *
        18}) scale(.82)">{@render bay()}</g
    >{/each}
{/snippet}
{#snippet orange()}
  <path
    d="M-18 -6 Q0 -11 18 -6 Q13 12 -1 12 Q-14 12 -18 -6Z"
    fill="#ed932e"
    stroke="#b96e28"
    stroke-width="1.4"
  />
  <path
    d="M-16 -5 Q0 -9 16 -5 Q12 8 0 9 Q-11 8 -16 -5Z"
    fill="#f5a640"
    stroke="#ffdf9a"
    stroke-width="2.1"
  />
  <path
    d="M0 -6 -10 4 m10 -10 -3 14 m3 -14 7 12 m-7 -12 12 7"
    fill="none"
    stroke="#ffe0a2"
    stroke-width="1.3"
  />
{/snippet}
{#snippet herbs(i: number)}<path
    transform="rotate({i * 37})"
    d="M-3 0 Q-6 -4 -2 -3 Q-1 -6 1 -3 Q6 -5 4 -1 L1 2 -1 4 0 1Z"
    fill={i % 2 ? "#509043" : "#387745"}
    stroke="#345c34"
    stroke-width=".6"
  />{/snippet}
{#snippet clock(
  x: number,
  y: number,
  text: string,
  elapsed: number,
  width = 56,
)}
  {@const dialX = 11 - width / 2}
  <g transform="translate({x} {y})" stroke-width="1.5">
    <rect
      x={-width / 2}
      y="-11"
      rx="8"
      {width}
      height="23"
      fill="#f5e7cc"
      stroke="#817656"
    />
    <circle cx={dialX} r="6.3" fill="#fff7de" stroke="#847355" /><path
      d="M{dialX} 0v-4"
      transform="rotate({295 * elapsed} {dialX} 0)"
      stroke="#655743"
    />
    <text
      x="7"
      y="4.5"
      text-anchor="middle"
      font-size="11"
      fill="#574b3e"
      stroke="none"
      font-weight="700"
      font-family="system-ui,sans-serif">{text}</text
    >
  </g>
{/snippet}
