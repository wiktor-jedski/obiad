<svelte:options namespace="svg" />

<script module lang="ts">
  import { plate } from "./BreadOmeletteFood.svelte";
  import { bowl } from "./ZucchiniKitchen.svelte";
  export { cornDefs, ear, platter, mayonnaise, crumb };
  export type Topping = "pepper" | "cheese" | "herb";
  // Visit successive rows left-to-right, then right-to-left. The same six positions
  // hold the ears on the drying plate, at the grill and under the garnishes.
  export const ears = [
    [-43, -24],
    [43, -24],
    [43, 0],
    [-43, 0],
    [-43, 24],
    [43, 24],
  ];
  export const bits = Array.from({ length: 11 }, (_, i) => ({
    i,
    x: -36 + i * 7.1,
    y: ((i * 7) % 13) - 6,
  }));
  const cols = Array.from({ length: 13 }, (_, i) => i);
  const rows = [-1.5, -0.5, 0.5, 1.5];
  const outline =
    "M-44 -9 C-37 -14 -6 -15 20 -12 Q39 -10 46 -3 Q50 2 44 6 Q32 14 2 14 Q-29 16 -44 10 Q-50 2 -44 -9Z";
  const kernels = ["#ffda5f", "#f4bd40", "#fbd05a", "#ffe082", "#f3c04b"];
</script>

{#snippet crumb(kind: Topping, i: number)}
  {#if kind === "cheese"}
    <path
      d={i % 2
        ? "M-3.8 1.6 q2 -2.6 3.9 -1.6 l2.9 -1.6"
        : "M-3.5 -1.6 l3 2 3.8 -.5"}
      fill="none"
      stroke="#9f814e"
      stroke-width="2.7"
    />
    <path
      d={i % 2
        ? "M-3.8 1.2 q2 -2.6 3.9 -1.6 l2.9 -1.6"
        : "M-3.5 -2 l3 2 3.8 -.5"}
      fill="none"
      stroke="#fff0c6"
      stroke-width="1.9"
    />
  {:else if kind === "herb"}
    <path
      d="M-2.8 -1.7 l2.2 .3 1 -1.4 2.2 1.4 -.8 2.4 -1.4 -.3 -1.3 1.4 -1.8 -1Z"
      fill={i % 2 ? "#377747" : "#548b48"}
      stroke="#345f35"
      stroke-width=".6"
    />
  {:else}
    <path
      d="m-1.6 -.7 1.4 -.8 1.6 1.1 -.7 1.5 -1.5 -.2Z"
      fill={i % 3 ? "#5c493a" : "#fff4d8"}
      stroke="none"
    />
  {/if}
{/snippet}

{#snippet cornDefs(id: string)}
  <defs>
    <clipPath id="{id}-hull"><path d={outline} /></clipPath>
    <linearGradient
      id="{id}-butter"
      x1="0"
      x2="0"
      y1="0"
      y2="1"
      gradientUnits="objectBoundingBox"
    >
      <stop stop-color="#f2cb68" /><stop
        offset=".38"
        stop-color="#ffdc71"
      /><stop offset="1" stop-color="#d49738" />
    </linearGradient>
    <g id="{id}-ear">
      <path
        d="M-44 -5 l-7 .4 q-3 3 .3 7 l8 1Z"
        fill="#dac28a"
        stroke="#ad935a"
        stroke-width="1.25"
      />
      <path
        d={outline}
        fill="url(#{id}-butter)"
        stroke="#ac7d34"
        stroke-width="2"
      />
      <g clip-path="url(#{id}-hull)">
        {#each cols as c (c)}
          {@const x = -43 + 7.13 * c}
          {@const h = 1 - 0.33 * Math.pow(Math.abs((x + 4) / 51), 2)}
          {#each rows as row, r (row)}
            <path
              transform="translate({x + (r % 2) * 0.75} {row * 6.4 * h +
                0.8 * Math.sin(c * 0.3)}) rotate({(c - 6) * 0.8}) scale(1 {h})"
              d="M-2.9 -2.1 q.5 -1.1 3.2 -1 q2.9 -.1 3 1.4 l-.2 3.2 q-.4 1.4 -3.2 1.4 q-2.9 0 -3 -1.5Z"
              fill={kernels[(c * 3 + r * 2) % 5]}
              stroke="#c4913b"
              stroke-width=".65"
            />
          {/each}
        {/each}
        <path
          d="M-43 9 Q-5 18 42 5"
          fill="none"
          stroke="#bb8734"
          stroke-width="4"
          opacity=".55"
        />
      </g>
    </g>
    <g id="{id}-mayo" clip-path="url(#{id}-hull)">
      <path d={outline} fill="#fff1bb" opacity=".62" stroke="none" />
      <path
        d="M-44 -6 Q-25 -12 -3 -9 T36 -6 M-38 -1 Q-26 -5 -8 -2 T12 -2 M-23 8 Q-1 4 16 6 T39 2"
        stroke="#fff4cb"
        fill="none"
        stroke-width="3.5"
        opacity=".94"
      />
      <path
        d="M-35 2 l2 -1 m15 -8 l1.6 .8 m19 9 2.2 -.8 m15 -8 2 -.5 m12 6 1 -.9"
        stroke="#c7b275"
        stroke-width="1.5"
      />
    </g>
    <g id="{id}-char" clip-path="url(#{id}-hull)">
      <path d={outline} fill="#cc893c" opacity=".24" stroke="none" />
      {#each [-33, -16, 1, 18, 34] as mark, i (mark)}
        <g
          transform="translate({mark} {i % 2 ? 1 : -1}) rotate(-19)"
          fill={i % 2 ? "#734829" : "#865534"}
          stroke="none"
        >
          <path
            d="M-2.4 -10 q1.2 -2 3.2 -1 l1.6 4 -1 3 -3.7 -.6Z M-1.5 -3.6 l4.4 .3 -.1 4.7 -3.9 1.3Z M-.9 3.3 l3.6 -.4 1.1 4.6 -3 1Z"
          />
          <path
            d="m-.6 -8.8 1.3 .4 .8 3.5 -1.6 -.6Z m.3 5.9 1.8 .2 -.2 2.4 -1.5 .6Z"
            fill="#513b29"
          />
        </g>
      {/each}
    </g>
  </defs>
{/snippet}

{#snippet ear(
  id: string,
  i: number,
  coat = 0,
  seasoned = false,
  char = 0,
  garnished = false,
)}
  <use href="#{id}-ear" />
  {#if coat >= 1}<use href="#{id}-mayo" />
  {:else if coat > 0}<clipPath id="{id}-wipe-{i}"
      ><rect x="-49" y="-17" width={98 * coat} height="34" /></clipPath
    ><use href="#{id}-mayo" clip-path="url(#{id}-wipe-{i})" />{/if}
  {#if seasoned}{#each bits as b (b.i)}<g transform="translate({b.x} {b.y})"
        >{@render crumb("pepper", b.i + i)}</g
      >{/each}{/if}
  {#if char > 0}<g opacity={char}><use href="#{id}-char" /></g>{/if}
  {#if garnished}
    {#each bits as b (b.i)}
      <g transform="translate({b.x} {b.y - 1}) rotate({(b.i % 3) * 17 - 15})"
        >{@render crumb("cheese", b.i)}</g
      >
      <g transform="translate({b.x + 2.6} {-b.y + 1}) rotate({b.i * 23})"
        >{@render crumb("herb", b.i)}</g
      >
    {/each}
  {/if}
{/snippet}

{#snippet platter()}
  <g transform="scale(1.42 2.13)">{@render plate()}</g>
{/snippet}

{#snippet mayonnaise(amount: number)}
  {@render bowl()}
  <ellipse
    cy={1 - amount}
    rx={56 + 6 * amount}
    ry={10 + 3.3 * amount}
    fill="#f2e4bb"
    stroke="#c4b38d"
    stroke-width="1.4"
  />
  <path
    d="M-49 .5 q11 -8 34 -5 T25 -5 M-32 4 Q-12 8 9 3 T44 1"
    stroke="#fff4d5"
    fill="none"
    stroke-width="2.8"
  />
{/snippet}
