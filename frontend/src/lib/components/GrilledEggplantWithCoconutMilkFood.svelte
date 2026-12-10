<svelte:options namespace="svg" />

<script module lang="ts">
  import { whole } from "./RatatouilleFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  export { definitions, fruit, piece, flake, dressing };
  export const flesh =
    "M-48 -7 Q-36 -14 -21 -13 C0 -13 14 -23 34 -20 C61 -16 60 15 37 19 C10 25 -15 5 -34 4 Q-46 5 -48 -7Z";
  const calyx = "M-53 -14 l7 1 4 5 10 -1 -4 5 8 4 -11 -1 4 5 -11 -5 -5 -4Z";
  export const edges = [-50, -18, 8, 32, 57];
  export const cuts = [0, 1, 2, 3];
  const faces = [
    [-2.8, 9.7],
    [-0.4, 15.7],
    [-0.2, 19.5],
  ];
  const blisters = sites(22),
    flecks = sites(17);
  export const grid = [
    [104, 92],
    [215, 92],
    [104, 121],
    [215, 121],
    [104, 150],
    [215, 150],
  ];
  export const middle = (k: number) => (edges[k] + edges[k + 1]) / 2;
  export const space = (k: number) => -14 + 8.8 * k;
  export const sides = [0, 1];
  export const seam = -4;
  export const apartY = (h: number) => (h ? 1 : -1) * 2.65;
  // Deal the pieces into staggered rows so plating does not reconstruct six whole fruits.
  const places = [8, 10, 12, 10, 8].flatMap((count, row) =>
    Array.from({ length: count }, (_, col) => ({
      x:
        (col - (count - 1) / 2) * (row === 2 ? 15.6 : 16.5) +
        (row % 2 ? 2 : -2),
      y: (row - 2) * 11.3 + (((col * 5 + row) % 3) - 1) * 1.3,
    })),
  );
  export const bites = grid.flatMap(([x, y], i) =>
    cuts.flatMap((k) =>
      sides.map((h) => {
        const n = i * 8 + k * 2 + h,
          place = places[(n * 17) % places.length];
        return {
          i,
          k,
          h,
          n,
          bx: x + 0.77 * (middle(k) + space(k)),
          by: y + apartY(h),
          ...place,
          a: ((n * 47) % 88) - 44,
        };
      }),
    ),
  );
  export const greens = sites(40);
  export const cream = "#fff4db";
</script>

{#snippet definitions(id: string)}
  <defs>
    <clipPath id="{id}-outline"><path d={flesh} /></clipPath>
    <linearGradient
      id="{id}-cooked"
      x2=".16"
      y2="1"
      gradientUnits="objectBoundingBox"
      ><stop stop-color="#9c744e" /><stop
        offset=".40"
        stop-color="#514136"
      /><stop offset=".80" stop-color="#3c3133" /><stop
        offset="1"
        stop-color="#755448"
      /></linearGradient
    >
    <linearGradient
      id="{id}-pulp"
      x2=".16"
      y2="1"
      gradientUnits="objectBoundingBox"
      ><stop stop-color="#edd39b" /><stop
        offset=".45"
        stop-color="#dfca95"
      /><stop offset="1" stop-color="#bca16b" /></linearGradient
    >
    <g id="{id}-raw">{@render whole("eggplant")}</g>
    <g id="{id}-burnt">
      <path d={flesh} fill="url(#{id}-cooked)" stroke="#45362d" />
      <g clip-path="url(#{id}-outline)">
        {#each blisters as b (b.i)}<g
            transform="translate({b.x * 57 + 5} {b.y * 20}) rotate({b.angle *
              0.38}) scale({0.72 + (b.i % 3) * 0.23})"
          >
            <path
              d="M-7 -1 q1 -3 5 -2 l3 -1 6 2 -1 2 -4 2 -6 -1Z"
              fill={b.i % 4 ? "#302a29" : "#ad825b"}
              stroke="#594438"
              stroke-width=".85"
            />
            <path
              d="M-5 -.8 l3 -.9 2 .3"
              fill="none"
              stroke="#b39a79"
              stroke-width=".85"
            />
          </g>{/each}
        <path
          d="M-40 -5 Q-22 -13 -10 -7 T16 -9 Q30 -15 42 -11 M-20 1 Q-5 -3 9 5 T41 8 M1 8 Q15 15 40 14"
          fill="none"
          stroke="#a6886c"
          stroke-width="1.2"
        />
      </g>
      <path d={calyx} fill="#6d6242" stroke="#4a4332" stroke-width="1.4" />
    </g>
    <g id="{id}-flesh">
      <path
        d={flesh}
        fill="url(#{id}-pulp)"
        stroke="#96794e"
        stroke-width="1.5"
      />
      <g clip-path="url(#{id}-outline)" fill="none" stroke-linecap="round">
        <path
          d="M-43 -6 Q-25 -10 -10 -8 T17 -12 Q35 -18 44 -12 M-25 -2 Q-10 -5 6 -1 T38 1 M-3 5 Q15 13 38 9 M17 15 q12 3 21 -1"
          stroke="#b59d67"
          stroke-width="1.5"
        />
        <path
          d="M-39 -8 q12 -4 23 -2 M4 -8 q13 -6 21 -5 M16 6 q12 2 22 -1"
          stroke="#f8e3b1"
          stroke-width="1.8"
        />
        {#each blisters as b (b.i)}<ellipse
            cx={14 + b.x * 36}
            cy={b.y * 12}
            rx="1.5"
            ry=".7"
            fill="#b79b63"
            stroke="none"
          />{/each}
      </g>
    </g>
    {#each cuts as k (k)}<clipPath id="{id}-slice{k}"
        ><rect
          x={edges[k]}
          y="-24"
          width={edges[k + 1] - edges[k]}
          height="50"
        /></clipPath
      >{/each}
    {#each sides as h (h)}
      <clipPath id="{id}-side{h}"
        ><rect
          x="-58"
          y={h ? seam : -26}
          width="120"
          height={h ? 30 : 26 + seam}
        /></clipPath
      >
      <g id="{id}-half{h}" clip-path="url(#{id}-side{h})">
        <use href="#{id}-flesh" />
        <path
          d="M-50 {seam} H58"
          clip-path="url(#{id}-outline)"
          stroke="#fae9b9"
          stroke-width="2.6"
        />
      </g>
    {/each}
    <g id="{id}-glaze" clip-path="url(#{id}-outline)">
      <path
        d="M-51 -7 Q-40 -10 -23 -8 T8 -11 Q25 -18 54 -11 L54 -3 Q47 -8 39 -5 Q32 -4 31 1 Q30 5 27 3 Q25 2 26 -3 Q17 -3 8 0 Q1 3 -8 0 Q-16 -2 -23 -1 Q-35 2 -51 -3Z"
        fill={cream}
        stroke="none"
      />
      <path
        d="M-48 -2 Q-32 -5 -18 -2 T12 1 Q31 -1 56 1 L55 6 Q38 3 28 7 Q24 11 22 7 Q17 5 10 7 Q1 8 -6 4 Q-16 0 -29 2Z"
        fill={cream}
        stroke="none"
      />
      <path
        d="M-26 -5 l2 -.4 m17 -.6 1.7 .6 m16 -2 1.8 1 m18 -4 1.5 -.5 m14 1 1.5 1"
        stroke="#b66544"
        stroke-width="1.5"
      />
    </g>
  </defs>
{/snippet}

{#snippet fruit(id: string, brown: number)}
  {#if brown < 1}<use href="#{id}-raw" />{/if}
  {#if brown > 0}<use href="#{id}-burnt" opacity={brown} />{/if}
{/snippet}

<!-- The original silhouette supplies every bite, including both tapered ends. -->
{#snippet piece(id: string, k: number, h: number, split = 1, coated = 0)}
  {@const edge = k < 3 ? k : 2}
  {@const at = edges[edge + 1]}
  <g transform="translate({-middle(k)} 0)">
    <g clip-path="url(#{id}-side{h})">
      <g clip-path="url(#{id}-slice{k})"
        ><use href="#{id}-half{h}" />{#if coated > 0}<use
            href="#{id}-glaze"
            opacity={coated}
          />{/if}</g
      >
      {#if split > 0}<g
          transform="translate({at} {faces[edge][0]}) scale({split} 1)"
        >
          <ellipse
            rx="3"
            ry={faces[edge][1]}
            fill="#eee0ae"
            stroke="#ac9462"
            stroke-width=".9"
          />
          <path
            d="M-.8 -3 l.9 1.4 m.5 2.8 -.8 1.5"
            fill="none"
            stroke="#b9a06d"
            stroke-width=".95"
          />
        </g>{/if}
    </g>
  </g>
{/snippet}

{#snippet flake(i: number)}
  <path
    d={i % 3
      ? "m-2 -1.2 1.9 -.8 2.4 1.1 -1.4 1.9 -2.6 -.4Z"
      : "m-1.6 -.8 1.3 -1.2 2 1.1 -.7 1.9 -2 -.3Z"}
    fill={i % 6 ? "#ae4732" : "#df9f55"}
    stroke="none"
  />
{/snippet}

{#snippet dressing(level: number, flakes: number, stir = 1)}
  {#if level > 0}
    <g transform="translate(0 {3 * (1 - level)}) scale({Math.sqrt(level)})">
      <ellipse
        rx="63.2"
        ry="13.3"
        fill={cream}
        stroke="#d7c9a9"
        stroke-width="1"
      />
      <path
        d="M-53 1 Q-47 -6 -33 -7 M24 8 q14 -1 19 -4"
        stroke="#fffdf0"
        stroke-width="2"
        fill="none"
      />
      {#each flecks as b (b.i)}{#if flakes > (b.i + 0.3) / flecks.length}
          <g
            transform="translate({mix(23 + 9 * b.x, 55 * b.x, stir)} {mix(
              1 + 2 * b.y,
              11 * b.y,
              stir,
            )}) rotate({b.angle}) scale(.68)">{@render flake(b.i)}</g
          >
        {/if}{/each}
    </g>
  {/if}
{/snippet}
