<svelte:options namespace="svg" />

<script module lang="ts">
  import ChickenBreast, { breastOutline } from "./ChickenBreast.svelte";
  import { penne, tubes } from "./PastaWithMincedMeatAndSpinachFood.svelte";
  import { floret } from "./TofuStirFryFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { spoon, ease, part } from "./ZucchiniKitchen.svelte";

  export { definitions, chickenStrip, onionMoon, bite, spoonfuls };
  export const edges = [85, 103, 114, 126, 139, 155];
  export const centers = [
    [128, 97],
    [137, 108.5],
    [145, 120],
    [153, 132.5],
    [157, 146],
  ];
  export type Kind = "chicken" | "onion" | "broccoli" | "carrot" | "penne";
  export type Bit = {
    kind: Kind;
    i: number;
    x: number;
    y: number;
    angle: number;
    key: string;
  };
  function pieces(
    kind: Kind,
    points: ReturnType<typeof sites>,
    turn: number,
  ): Bit[] {
    return points.map((s) => ({
      kind,
      i: s.i,
      key: kind + s.i,
      angle: s.angle,
      x: s.x * Math.cos(turn) - s.y * Math.sin(turn),
      y: s.x * Math.sin(turn) + s.y * Math.cos(turn),
    }));
  }
  export const chicken = pieces("chicken", sites(5), 1.1);
  export const onion = pieces("onion", sites(12), 0.4);
  export const meat = [...chicken, ...onion].sort((a, b) => a.y - b.y);
  export const vegetables = [
    ...pieces("broccoli", sites(10), 0.3),
    ...pieces("carrot", sites(15), 1.9),
  ].sort((a, b) => a.y - b.y);
  export const pasta = pieces("penne", tubes, 0);
  export const all = [...pasta, ...meat, ...vegetables].sort(
    (a, b) => a.y - b.y,
  );
  export const bowlScale = (b: Bit) => (b.kind === "chicken" ? 0.74 : 0.78);
  export const spice = ["#9f4e2c", "#c9793e", "#916c43", "#677947"];
  const grains = sites(13);
</script>

{#snippet definitions(id: string)}
  <defs>
    <g id="{id}-raw"><ChickenBreast /></g>
    <g id="{id}-done"><ChickenBreast cooked /></g>
    <clipPath id="{id}-breast"><path d={breastOutline} /></clipPath>
    <pattern
      id="{id}-spices"
      width="19"
      height="11"
      patternUnits="userSpaceOnUse"
      ><path
        d="m1 4 2 -1 m8 5 1 -.4"
        stroke="#9b5234"
        stroke-width="2.3"
      /><path
        d="m5 7 2 .3 m8 -5 1.4 1"
        stroke="#806a44"
        stroke-width="1.7"
      /></pattern
    >
    {#each centers as c, i (c)}<clipPath id="{id}-strip{i}"
        ><rect
          x="90"
          y={edges[i]}
          width="130"
          height={edges[i + 1] - edges[i]}
        /></clipPath
      >{/each}
  </defs>
{/snippet}

{#snippet chickenStrip(id: string, i: number, coat = 0, brown = 0)}
  <g transform="translate({-centers[i][0]} {-centers[i][1]})"
    ><g clip-path="url(#{id}-strip{i})">
      <use href="#{id}-raw" />
      {#if coat > 0}<path
          d={breastOutline}
          fill="#d68b49"
          stroke="none"
          opacity={coat * 0.7}
        />{/if}
      {#if brown > 0}<use href="#{id}-done" opacity={brown} />{/if}
      {#if coat > 0}<g clip-path="url(#{id}-breast)"
          ><rect
            x="92"
            y="87"
            width="125"
            height="70"
            fill="url(#{id}-spices)"
            stroke="none"
            opacity={coat}
          />
          {#if brown > 0}<path
              d="M113 101 q8 -5 17 -4 m-24 15 q12 -7 18 -5 m22 10 16 -2 m-43 8 q13 -6 22 -6 m13 17 q8 -4 18 -4 m-51 17 20 -4 m34 -1 q5 -2 12 -1"
              stroke="#a45d37"
              stroke-width="2.7"
              fill="none"
              opacity={brown}
            />{/if}
        </g>{/if}
    </g></g
  >
{/snippet}

{#snippet onionMoon(coat = 0, brown = 0)}
  <path
    d="M-14 3 Q-14 -11 -4 -19 Q1 -23 5 -19 Q15 -12 15 3 Q3 7 -14 3Z"
    fill="#fff0d0"
    stroke="#ad8e61"
    stroke-width="1.5"
  />
  <path
    d="M-14 3 Q-14 -11 -4 -19 Q1 -23 5 -19 Q15 -12 15 3 Q3 7 -14 3Z"
    fill={brown > 0.35 ? "#d4a266" : "#dfad70"}
    stroke="none"
    opacity={coat * (0.42 + 0.4 * brown)}
  />
  <path
    d="M-10 2 Q-9 -10 1 -16 Q11 -8 11 2 M-6 2 Q-6 -4 1 -11 Q7 -4 7 2"
    fill="none"
    stroke={brown > 0.35 ? "#b78d59" : "#d7bd93"}
    stroke-width="1.4"
  />
{/snippet}

{#snippet bite(b: Bit, id: string, coat = 1, brown = 1, vegCook = 1, salt = 0)}
  {#if b.kind === "chicken"}<g transform="scale(.60 .77)"
      >{@render chickenStrip(id, b.i, coat, brown)}</g
    >
  {:else if b.kind === "onion"}<g transform="scale(.65 .48)"
      >{@render onionMoon(coat, brown)}</g
    >
  {:else if b.kind === "broccoli"}<g
      transform="scale({0.44 + (b.i % 3) * 0.045})"
      >{@render floret()}
      <path
        d="M-12 -9 q4 -4 8 -2 m8 2 q3 -4 7 -3"
        stroke="#376638"
        fill="none"
        stroke-width="2.3"
        opacity={vegCook * 0.85}
      /></g
    >
  {:else if b.kind === "carrot"}<path
      d="M-12 -2 l22 -1.2 2.6 1.7 -.8 3.4 -23 1.2Z"
      fill={vegCook > 0.5 ? "#e79245" : "#f29a4a"}
      stroke="#a9602e"
      stroke-width="1.1"
    /><path
      d="m-9 -.5 17 -.7"
      stroke="#ffd18b"
      fill="none"
      stroke-width="1.3"
    />
  {:else}<g transform="scale(.81)">{@render penne(1)}</g>{/if}
  {#if salt > 0 && (b.kind === "chicken" || b.kind === "onion")}<g
      opacity={salt}
      stroke="none"
      ><ellipse cx="-3" cy="-1.6" rx="1.4" ry=".8" fill="#463c31" /><path
        d="m2 -2 2 -.6 .4 1.2 -1.8 .4Z"
        fill="#fff4da"
      /></g
    >{/if}
{/snippet}

<!-- Two measured spoonfuls; each leaves the spoon only when it tips over the food. -->
{#snippet spoonfuls(t: number, x: number, y: number, oil: boolean)}
  {@const n = Math.min(1, Math.floor(t * 2))}
  {@const phase = t * 2 - n}
  {@const tip = ease(phase, 0.12, 0.43) - ease(phase, 0.7, 0.93)}
  {@const empty = ease(phase, 0.31, 0.64)}
  {@const scale = oil ? 0.93 : 0.66}
  {@const sx = x + (n - 0.5) * 17}
  {@const sy = y - (oil ? 43 : 57) - 14 * (1 - ease(phase, 0, 0.1))}
  {#if t < 1}
    <g
      opacity={1 - ease(phase, 0.82, 1)}
      transform="translate({sx} {sy}) rotate({-46 * tip}) scale({scale})"
    >
      {@render spoon()}
      {#if oil}<ellipse
          rx={12 * (1 - empty)}
          ry={4.6 * (1 - empty)}
          transform="rotate(-20)"
          fill="#e6bd52"
          stroke="#c6a147"
          stroke-width=".9"
        />
      {:else}<path
          transform="scale({1 - empty})"
          d="M-12 1 q2 -6 8 -7 q8 -4 16 .3 Q8 2 -7 4Z"
          fill="#b15e36"
          stroke="#935331"
          stroke-width="1"
        />{/if}
    </g>
    {#if oil}
      {@const stream = ease(phase, 0.3, 0.38) - ease(phase, 0.57, 0.72)}
      {#if stream > 0}<path
          d="M{sx - 7} {sy + 5} Q{sx - 10} {sy + 18} {sx - 10} {sy +
            5 +
            (y - sy - 5) * ease(phase, 0.3, 0.4)}"
          fill="none"
          stroke="#e9c45e"
          stroke-width={3.7 * stream}
        />{/if}
    {:else}
      {#each grains as g (g.i)}
        {@const drop = part(phase, 0.29 + g.i * 0.013, 0.53 + g.i * 0.012)}
        {#if drop > 0 && drop < 1}<ellipse
            cx={sx - 6 + g.x * (4 + 16 * drop)}
            cy={y - 54 + 54 * drop * drop + g.y * 3}
            rx="1.6"
            ry="1.2"
            fill={spice[g.i % 4]}
            stroke="none"
          />{/if}
      {/each}
    {/if}
  {/if}
{/snippet}
