<svelte:options namespace="svg" />

<script module lang="ts">
  import {
    drumstick,
    defs as drumstickDefs,
    roastingPan,
  } from "./BakedChickenDrumsticksWithPotatoesFood.svelte";
  import { potato } from "./PierogiFood.svelte";
  import { bowl, ease } from "./ZucchiniKitchen.svelte";
  import { tomato } from "./FalafelPitaFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  export {
    definitions,
    bird,
    pan,
    potatoPiece,
    potatoBowl,
    tomatoFruit,
    string,
  };
  type BirdState = {
    breast?: number;
    thigh?: number;
    inside?: number;
    coat?: number;
    tie?: number;
    brown?: number;
    knot?: number;
    back?: number;
  };
  const body =
    "M-53 4 C-60 -10 -48 -30 -30 -36 C-15 -44 9 -39 24 -30 C37 -22 45 -11 43 2 C41 17 26 33 8 38 C-11 45 -34 39 -45 27 Q-51 18 -53 4Z";
  const freckles = sites(39);
  const herbs = sites(34);
  const sides = [-1, 1];
  // Two halves from the smaller potato and four quarters from the larger one.
  export const pieces = [
    {
      sx: 88,
      s: 0.91,
      side: -1,
      row: 0,
      bx: 106,
      by: 119,
      px: 79,
      py: 99,
      a: -31,
    },
    {
      sx: 88,
      s: 0.91,
      side: 1,
      row: 0,
      bx: 211,
      by: 123,
      px: 243,
      py: 109,
      a: 18,
    },
    {
      sx: 217,
      s: 1.23,
      side: -1,
      row: -1,
      bx: 139,
      by: 109,
      px: 92,
      py: 86,
      a: 18,
    },
    {
      sx: 217,
      s: 1.23,
      side: -1,
      row: 1,
      bx: 135,
      by: 129,
      px: 89,
      py: 132,
      a: -14,
    },
    {
      sx: 217,
      s: 1.23,
      side: 1,
      row: -1,
      bx: 178,
      by: 108,
      px: 209,
      py: 86,
      a: 21,
    },
    {
      sx: 217,
      s: 1.23,
      side: 1,
      row: 1,
      bx: 179,
      by: 130,
      px: 223,
      py: 133,
      a: -23,
    },
  ];
  export const tomatoes = [
    [68, 87],
    [89, 112],
    [66, 116],
    [69, 133],
    [234, 88],
    [222, 108],
    [210, 129],
    [249, 131],
  ];
  const potatoPath =
    "M-34 2 C-35 -13 -24 -22 -12 -20 C-4 -19 -2 -23 10 -22 C25 -22 36 -11 35 4 C34 17 21 22 9 21 C-5 20 -15 25 -26 17 Q-34 13 -34 2Z";
</script>

{#snippet definitions(id: string)}
  {@render drumstickDefs(id)}
  <defs>
    <radialGradient id="{id}-skin" cx="33%" cy="30%" r="78%"
      ><stop stop-color="#f8e3cc" /><stop
        offset=".62"
        stop-color="#edd1b5"
      /><stop offset="1" stop-color="#c99e86" /></radialGradient
    >
    <radialGradient id="{id}-glaze" cx="32%" cy="30%" r="77%"
      ><stop stop-color="#fff1b0" /><stop
        offset=".58"
        stop-color="#ecc88a"
      /><stop offset="1" stop-color="#ca9466" /></radialGradient
    >
    <radialGradient id="{id}-roast" cx="32%" cy="30%" r="78%"
      ><stop stop-color="#edb65f" /><stop
        offset=".45"
        stop-color="#ce873e"
      /><stop offset=".80" stop-color="#af6230" /><stop
        offset="1"
        stop-color="#80401f"
      /></radialGradient
    >
    <clipPath id="{id}-breast"><path d={body} /></clipPath>
    <clipPath id="{id}-spud"><path d={potatoPath} /></clipPath>
    {#each pieces as pc, i (pc)}<clipPath id="{id}-piece{i}"
        ><rect
          x={pc.side < 0 ? -38 : 0}
          y={pc.row > 0 ? 0 : -26}
          width="38"
          height={pc.row === 0 ? 52 : 26}
        /></clipPath
      >{/each}
  </defs>
{/snippet}

{#snippet skin(id: string, path: string, coat: number, brown: number)}
  <path d={path} fill="url(#{id}-skin)" stroke="#9b7461" />
  {#if coat > 0}<path
      d={path}
      fill="url(#{id}-glaze)"
      opacity={coat}
      stroke="#aa7e52"
    />{/if}
  {#if brown > 0}<path
      d={path}
      fill="url(#{id}-roast)"
      opacity={brown}
      stroke="#854a2d"
    />{/if}
{/snippet}

{#snippet pocket(open: number, butter: number)}
  <!-- The pink meat is revealed underneath an intact, raised edge of skin. -->
  {#if open > 0}
    <path
      d="M-25 6 Q-5 9 23 -4 Q24 -1 22 4 Q3 {8 + 9 * open} -10 {9 +
        3 * open} Q-20 10 -25 6Z"
      fill="#eab29b"
      stroke="#b88d76"
      stroke-width="1"
    />
    {#if butter > 0}<g opacity={Math.min(1, open * 4) * butter}
        ><path
          d="M-14 7 Q2 9 19 0 Q13 9 -3 11 Q-11 12 -14 7Z"
          fill="#edc366"
          stroke="none"
        /><path
          d="m-7 8 3 -1 m5 0 3 -1 m6 -2 2 -1"
          fill="none"
          stroke="#617c41"
          stroke-width="1.8"
        /></g
      >{/if}
    <path
      d="M-26 6 Q-20 -6 -11 {-7 - 4 * open} Q2 {-9 - 8 * open} 22 {-4 -
        12 * open} Q27 {-1 - 10 * open} 24 {-2 - 5 * open} Q5 {13 -
        19 * open} -12 8 Q-21 9 -26 6Z"
      fill="#f3d9bd"
      stroke="none"
    />
    <path
      d="M-25 6 Q-16 11 -7 7 Q9 {10 - 17 * open} 24 {-2 - 5 * open} Q27 {-4 -
        9 * open} 22 {-4 - 12 * open}"
      fill="none"
      stroke="#a27e60"
      stroke-width="1.9"
    />
    <path
      d="M-18 6 Q0 {7 - 11 * open} 17 {-3 - 5 * open}"
      fill="none"
      stroke="#fff0d6"
      stroke-width="2.7"
    />
  {/if}
{/snippet}

{#snippet string(tension: number, knot: number)}
  {@const span = 25 - 16 * tension}
  {@const loops = `M57 ${-span} C49 ${-span - 3} 48 ${-span + 4} 53 ${-span + 6} L60 ${span - 2} Q62 ${span + 5} 54 ${span + 4} Q48 ${span + 4} 50 ${span - 2} L61 ${-span + 1} Q62 ${-span - 4} 57 ${-span}`}
  {#each ["#987c5d", "#fff3ce"] as c, i (c)}
    <g fill="none" stroke={c} stroke-width={i ? 1.9 : 3.4}>
      <path
        d={loops}
        pathLength="1"
        stroke-dasharray="{ease(knot, 0, 0.53)} 2"
      />
      {#if knot > 0.49}
        <path
          d="M55 1 Q{45 -
            5 *
              (1 -
                tension)} -12 47 -8 Q46 -3 56 1 Q69 -9 68 -5 Q70 1 56 1 l8 {4 +
            5 * (1 - tension)} m-9 -5 -8 6"
          pathLength="1"
          stroke-dasharray="{ease(knot, 0.49, 1)} 2"
        />
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet bird(id: string, state: BirdState = {})}
  {@const brown = state.brown ?? 0}
  {@const coat = state.coat ?? 0}
  {@const tie = state.tie ?? 0}
  <g stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round">
    {#each sides as sign (sign)}
      <g transform="scale(1 {sign})">
        {@render skin(
          id,
          "M-41 10 Q-55 16 -57 27 Q-56 38 -42 43 Q-23 48 -16 39 Q-9 31 -22 25 Q-36 19 -41 10Z",
          coat,
          brown,
        )}
        <path
          d="M-49 26 Q-46 36 -30 38 Q-42 32 -39 25"
          fill="none"
          stroke={brown > 0.5 ? "#925629" : "#bb977d"}
          stroke-width="1.5"
        />
      </g>
    {/each}
    {@render skin(id, body, coat, brown)}
    <g clip-path="url(#{id}-breast)">
      {#each freckles as f (f.i)}<ellipse
          cx={-7 + 50 * f.x}
          cy={38 * f.y}
          rx={1 + (f.i % 3) * 0.33}
          ry=".82"
          fill={brown > 0.48 ? "#985926" : "#c09978"}
          stroke="none"
          opacity=".59"
        />{/each}
      {#if coat > 0}
        {#each herbs as h (h.i)}<path
            d="M-2 .4 q1 -2.5 4 -1 l-1.6 2Z"
            transform="translate({-5 + 47 * h.x} {35 * h.y}) rotate({h.angle})"
            fill={h.i % 4 ? "#637144" : "#887343"}
            stroke="none"
            opacity={ease(
              coat,
              (h.x + 1) * 0.34,
              Math.min(1, (h.x + 1) * 0.34 + 0.3),
            )}
          />{/each}
      {/if}
    </g>
    {#if (state.back ?? 0) < 0.5}
      <path
        d="M-41 -2 Q-32 -11 -17 -7 C-4 -3 9 -2 22 -6"
        fill="none"
        stroke={brown > 0.5 ? "#a56430" : "#d7ad93"}
        stroke-width="2.1"
      />
      <path
        d="M-40 -12 q10 -13 26 -15 M-36 13 q8 13 19 14"
        fill="none"
        stroke={brown > 0.5 ? "#f0bd76" : "#fff0d6"}
        stroke-width="2.7"
      />
      <g transform="translate(14 2) rotate(-8)"
        >{@render pocket(state.breast ?? 0, state.inside ?? 0)}</g
      >
    {:else}
      <path
        d="M-43 2 Q-15 -3 2 0 Q21 4 34 1 M-30 -8 q8 -8 18 -11 m-12 28 q10 7 19 7"
        fill="none"
        stroke="#aa7348"
        stroke-width="2"
      />
    {/if}
    {#each sides as sign (sign)}
      <g
        transform="translate(32 {sign * 24}) scale(1 {sign}) rotate({14 -
          50 * tie}) scale(.64 .70)"
      >
        {@render drumstick(id, coat * 0.52, brown, (state.back ?? 0) > 0.5)}
        {#if sign === 1}<g transform="translate(-11 4) scale(.72 .78)"
            >{@render pocket(state.thigh ?? 0, state.inside ?? 0)}</g
          >{/if}
      </g>
    {/each}
    {#if state.knot}{@render string(tie, state.knot)}{/if}
  </g>
{/snippet}

{#snippet pan(juices: number)}{@render roastingPan(juices)}{/snippet}

<!-- The same geometrical halves and quarters travel from the board to the bowl to the pan. -->
{#snippet potatoPiece(id: string, i: number, season = 0, brown = 0)}
  {@const pc = pieces[i]}
  <g transform="translate({-17 * pc.side} {-10 * pc.row})"
    ><g clip-path="url(#{id}-piece{i})">
      {@render potato()}
      <g clip-path="url(#{id}-spud)">
        <path
          d={potatoPath}
          fill={`hsl(${44 - 14 * brown} 73% ${67 - 15 * brown}%)`}
          opacity={Math.max(0.63 * season, brown)}
          stroke="none"
        />
        <path
          d="M0 -23 Q{pc.side * 10} -3 0 23Z"
          fill={brown > 0.6 ? "#ebbc6a" : "#fff0c6"}
          stroke="#bea268"
          stroke-width="1"
        />
        {#if pc.row}<path
            d="M0 0 Q{pc.side * 17} {pc.row * 8} {pc.side * 37} 0Z"
            fill={brown > 0.6 ? "#f0c77c" : "#fff2cd"}
            stroke="#bea268"
            stroke-width="1"
          />{/if}
        {#if season > 0}<g
            transform="translate({pc.side * 17} {pc.row * 10})"
            opacity={season}
            ><path
              d="m-7 -4 3 -2 m2 6 2 -1 m5 -6 2 1 m-14 3 2 -2 m7 5 2 .3"
              fill="none"
              stroke="#b66035"
              stroke-width="1.7"
            /><path
              d="m-4 -7 5 -1 m4 8 3 -1"
              fill="none"
              stroke="#fff0ad"
              stroke-width="1.7"
            /></g
          >{/if}
      </g>
    </g></g
  >
{/snippet}

{#snippet potatoBowl()}<g transform="translate(160 123) scale(1.35 1.18)"
    >{@render bowl()}</g
  >{/snippet}

{#snippet tomatoFruit(i: number, roast = 0)}
  <g transform="rotate({i * 33}) scale(.46 {0.47 - 0.06 * roast})">
    {@render tomato()}
    {#if roast > 0}<path
        d="M-13 -2 q1 7 4 10 m14 -16 q-4 3 -1 8 m9 -3 -3 5"
        fill="none"
        stroke="#9c4835"
        stroke-width="1.8"
        opacity={roast}
      />{/if}
  </g>
{/snippet}
