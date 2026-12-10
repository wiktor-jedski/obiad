<svelte:options namespace="svg" />

<script module lang="ts">
  import ChickenBreast, { breastOutline } from "./ChickenBreast.svelte";
  import { bowl, ease, part, mix } from "./ZucchiniKitchen.svelte";
  import { dish } from "./PorkChopsInMustardCreamSauceFood.svelte";
  import { coating } from "./BakedChickenDrumsticksWithPotatoesFood.svelte";

  export {
    definitions,
    fillet,
    cracker,
    crumb,
    crust,
    marinadeBowl,
    casserole,
    spread,
  };
  // Centres of the four breasts, in back-to-front order, relative to their vessel.
  export const inBowl = [
    [-39, -11],
    [37, -11],
    [-42, 9],
    [39, 9],
  ];
  export const inDish = [
    [-48, -15],
    [43, -15],
    [-47, 14],
    [46, 14],
  ];
  export const filletScale = "scale(.76 .46)";
  const surface =
    "M105 118 Q106 102 122 98 Q139 91 155 100 Q175 106 192 123 Q205 134 202 138 Q202 143 191 144 Q175 147 165 144 Q153 150 139 145 Q126 148 116 142 Q105 141 106 131 Q103 125 105 118Z";
  const points = Array.from({ length: 29 }, (_, i) => {
    const a = i * 2.39996,
      r = Math.sqrt((i + 0.4) / 29),
      u = r * Math.cos(a),
      v = r * Math.sin(a);
    return { i, x: -1 + 43 * u, y: -1 + 10 * u + 17 * v };
  });
</script>

{#snippet definitions(id: string)}
  <defs>
    <clipPath id="{id}-outline"><path d={breastOutline} /></clipPath>
    <pattern
      id="{id}-herbs"
      patternUnits="userSpaceOnUse"
      width="21"
      height="17"
    >
      <path d="m3 5 3 -2 m7 10 2.4 .8" stroke="#51653d" stroke-width="2" />
      <circle cx="14" cy="4" r="1.1" fill="#69472c" stroke="none" />
      <path d="m6 11 2 -1" stroke="#e9cd86" stroke-width="2" />
    </pattern>
  </defs>
{/snippet}

{#snippet fillet(id: string, oil = 0, cheese = 0, brown = 0)}
  <g transform="translate(-155 -122)">
    <ChickenBreast cooked={brown >= 0.65} />
    <g clip-path="url(#{id}-outline)">
      {#if oil > 0}<g opacity={oil}>
          <path
            d={breastOutline}
            fill="#dca553"
            fill-opacity=".29"
            stroke="none"
          />
          <path d={breastOutline} fill="url(#{id}-herbs)" stroke="none" />
          <path
            d="M110 109 q8 -10 21 -10 m45 24 q9 5 14 10"
            fill="none"
            stroke="#f1c697"
            stroke-width="2.3"
          />
        </g>{/if}
      {#if cheese > 0}
        <svg x="100" y="86" width={108 * cheese} height="71" overflow="hidden">
          <g transform="translate(-100 -86)">
            <path
              d={surface}
              fill={`hsl(${48 - 10 * brown} 79% ${78 - 14 * brown}%)`}
              stroke="#b69150"
              stroke-width="1.45"
            />
            <path
              d="M109 119 Q120 100 137 101 M122 135 Q142 122 158 126 M165 136 q12 -4 23 0"
              stroke="#fff1b1"
              fill="none"
              stroke-width="2.5"
            />
          </g>
        </svg>
      {/if}
    </g>
  </g>
{/snippet}

{#snippet crumb(i: number, brown = 0)}
  {@const shade = [76, 68, 82, 73][i % 4] - brown * (16 + (i % 4) * 2)}
  <path
    d={i % 3 === 0
      ? "M-4 -1 0 -3 4 -.6 2 2 -3 1.8Z"
      : i % 3 === 1
        ? "M-3.8 1 -2 -2.7 2 -1.6 3.4 1.3 -.5 2.5Z"
        : "M-3 1 -1.4 -2.3 2.7 -.7 2.1 1.8Z"}
    fill={`hsl(${42 - 12 * brown} 68% ${shade}%)`}
    stroke={`hsl(${32 - 7 * brown} 46% ${52 - 17 * brown}%)`}
    stroke-width=".85"
  />
  {#if i % 3 === 0}<path
      d="m-1.6 -.7 2 -.6"
      stroke="#f8e0a1"
      stroke-width="1"
    />{/if}
{/snippet}

{#snippet cracker()}
  <path
    d="M-23 -13 Q-20 -17 -16 -15 Q-12 -17 -8 -15 Q-4 -17 0 -15 Q4 -17 8 -15 Q12 -17 16 -15 Q21 -17 23 -13 L23 11 Q23 16 17 15 Q13 17 9 15 Q5 17 1 15 Q-3 17 -7 15 Q-11 17 -15 15 Q-22 17 -23 12Z"
    fill="#dfb575"
    stroke="#9b7041"
    stroke-width="1.7"
  />
  <rect
    x="-19"
    y="-12"
    width="38"
    height="24"
    rx="4"
    fill="#ead199"
    stroke="#ce9e63"
    stroke-width="1"
  />
  {#each [-12, 0, 12] as x (x)}{#each [-6, 5] as y (y)}<ellipse
        cx={x}
        cy={y}
        rx="1.6"
        ry="1.35"
        fill="#a77d50"
        stroke="none"
      />{/each}{/each}
{/snippet}

<!-- The same fragments fall onto the cheese, toast in the oven, and reach the plate. -->
{#snippet crust(t: number, brown = 0)}
  {#each points as c (c.i)}
    {@const at = 0.06 + c.i * 0.021}
    {@const fall = part(t, at, at + 0.24)}
    {#if fall > 0}<g
        transform="translate({mix(-27 + (54 * at) / 0.72, c.x, fall)} {mix(
          -92,
          c.y,
          fall * fall,
        )}) rotate({37 * c.i + 75 * (1 - fall)}) scale({0.9 +
          (c.i % 4) * 0.16})">{@render crumb(c.i, brown)}</g
      >{/if}
  {/each}
{/snippet}

{#snippet spread(mustard: number)}
  <path
    d="M-43 2 Q-42 -5 -33 -7 Q-36 -11 -24 -11 Q-19 -16 -9 -12 Q0 -11 9 -14 Q18 -15 25 -9 Q37 -9 36 -5 Q49 -1 44 6 Q35 14 18 12 Q6 17 -10 12 Q-24 15 -31 10 Q-42 12 -43 2Z"
    fill={`hsl(${49 - 2 * mustard} ${57 + 24 * mustard}% ${90 - 12 * mustard}%)`}
    stroke="#b9a375"
    stroke-width="1.6"
  />
  <path
    d="M-31 1 q10 -8 19 -5 t18 -2 m-18 13 q9 2 18 -1 t17 -2"
    fill="none"
    stroke="#fff5d5"
    stroke-width="2.5"
  />
{/snippet}

{#snippet marinadeBowl(level: number)}
  <g transform="scale(1.48 1.42)"
    >{@render bowl()}
    {#if level > 0}<g transform="scale({Math.sqrt(level)})"
        >{@render coating(63, 14)}</g
      >{/if}
  </g>
{/snippet}

{#snippet casserole(
  id: string,
  cheese: number,
  crumbs: number,
  brown = 0,
  omit = -1,
)}
  <g transform="translate(-160 -123)">{@render dish()}</g>
  {#each inDish as s, i (s)}
    {#if i !== omit}<g transform="translate({s[0]} {s[1]}) {filletScale}">
        {@render fillet(id, 1, cheese, brown)}{#if crumbs > 0}{@render crust(
            crumbs,
            brown,
          )}{/if}
      </g>{/if}
  {/each}
{/snippet}
