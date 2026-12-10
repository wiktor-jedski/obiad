<svelte:options namespace="svg" />

<script module lang="ts">
  import NoodleNest from "./NoodleNest.svelte";
  import PadThaiBite from "./PadThaiBite.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { tornLeaf } from "./TarbesSaladFood.svelte";
  import { mint } from "./PotatoSaladFood.svelte";
  import { mince } from "./CabbageRollFood.svelte";
  import { sesame } from "./SesameCucumberSaladFood.svelte";
  import { steak } from "./SteakDianeFood.svelte";
  import { zest, zestSites } from "./ChilliPrawnLinguineFood.svelte";
  import { bowl } from "./ZucchiniKitchen.svelte";
  export { ingredient, halfMoon, dressing, sirloin, sliceDefs, steakSlice };
  type Kind =
    "noodles" | "sprout" | "leaf" | "onion" | "pork" | "mint" | "chilli";
  export type Piece = {
    kind: Kind;
    i: number;
    x: number;
    y: number;
    angle: number;
    size: number;
    key: string;
  };
  const cluster = (
    kind: Kind,
    n: number,
    rx: number,
    ry: number,
    size: number,
    turn: number,
  ) =>
    sites(n).map((s) => ({
      kind,
      i: s.i,
      key: kind + s.i,
      x: rx * (s.x * Math.cos(turn) - s.y * Math.sin(turn)),
      y: ry * (s.x * Math.sin(turn) + s.y * Math.cos(turn)),
      angle: s.angle * 0.62,
      size,
    }));
  export const noodles = cluster("noodles", 7, 44, 12, 0.69, 0.32);
  export const sprouts = cluster("sprout", 13, 56, 15, 0.7, 2.1);
  export const greens = [
    ...cluster("leaf", 14, 57, 15, 0.66, 0.8),
    ...cluster("onion", 11, 58, 14, 0.91, 1.8),
  ];
  export const pork = cluster("pork", 26, 55, 14, 0.73, 1.1);
  export const herbs = [
    ...cluster("mint", 8, 55, 14, 0.53, 0.2),
    ...cluster("chilli", 9, 56, 15, 0.8, 0.93),
  ];
  export const plain = [...noodles, ...sprouts];
  export const base = [...plain, ...greens];
  export const porkSalad = [...base, ...pork];
  export const mintSalad = [...base, ...herbs];
  export const seeds = sites(20);
  export const edges = [-40, -29, -18, -7, 4, 15, 26, 40];
  // Cut faces follow the sirloin outline. The crust and seed coat stay on each piece.
  const back = [-4, -11.5, -16, -16.8, -15.5, -15.5, -12];
  const front = [6.5, 13, 16, 15, 15, 15.2, 12.4];
</script>

{#snippet halfMoon()}
  <path
    d="M-12 3Q-7 -10 3 -8Q11 -7 13 1Q7 -5 1 -4Q-7 -3 -12 3Z"
    fill="#d597b9"
    stroke="#84486e"
    stroke-width="1"
  />
  <path
    d="M-10 2Q1 -10 10 -2"
    fill="none"
    stroke="#f3d9e8"
    stroke-width="1.5"
  />
{/snippet}
{#snippet ingredient(b: Piece, soft = 1)}
  {#if b.kind === "noodles"}<NoodleNest bend={soft} />
  {:else if b.kind === "sprout"}<PadThaiBite kind="sprout" />
  {:else if b.kind === "leaf"}{@render tornLeaf(b.i)}
  {:else if b.kind === "onion"}{@render halfMoon()}
  {:else if b.kind === "mint"}{@render mint()}
  {:else if b.kind === "chilli"}<path
      d="M-15 -2Q-8 -5 1 0Q7 3 14 0Q8 5 0 3Q-6 -1 -15 0Z"
      fill="#d75539"
      stroke="#9f3628"
      stroke-width="1.1"
    />
  {:else if b.kind === "pork"}{@render mince(1)}{/if}
{/snippet}
{#snippet dressing(amber: number, stirred: number, amount = 1)}
  <g transform="scale(.8 .76)"
    >{@render bowl()}
    {#if amount > 0}<g transform="scale({Math.sqrt(amount)})"
        ><ellipse
          rx="63"
          ry="13"
          fill="#ced98b"
          stroke="#b8ba83"
          stroke-width="1.2"
        />
        <ellipse
          cx={-19 * (1 - stirred)}
          rx={amber * (22 + 41 * stirred)}
          ry={amber * (6 + 7 * stirred)}
          fill={`rgb(${145 + 41 * stirred} ${102 + 53 * stirred} ${56 + 30 * stirred})`}
          stroke="none"
        />
        {#each zestSites as s (s.i)}<g
            transform="translate({54 * s.x} {10 * s.y}) rotate({s.angle +
              90 * stirred}) scale(.85)">{@render zest(s.i)}</g
          >{/each}
      </g>{/if}
  </g>
{/snippet}
{#snippet sirloin(brown: number, coat: number, oil = 0)}
  {@render steak(brown, 0)}
  {#if oil > 0}<path
      d="M-26 -6q10 -7 21 -4m3 8q9 3 19 -1m4 -5 7 2"
      fill="none"
      stroke="#f5cb91"
      opacity={0.88 * oil}
      stroke-width="2.3"
    />{/if}
  {#each seeds as s (s.i)}{#if s.i < coat * seeds.length}<g
        transform="translate({s.x * 32} {s.y * 13 - 1}) rotate({s.angle +
          80 * s.y}) scale(.73)">{@render sesame(s.i)}</g
      >{/if}{/each}
{/snippet}
{#snippet sliceDefs(id: string)}
  <defs>
    <g id="{id}-crust">{@render sirloin(1, 1)}</g>
    {#each edges.slice(1) as edge, i (edge)}<clipPath id="{id}-slice{i}"
        ><rect
          x={edges[i]}
          y="-24"
          width={edge - edges[i]}
          height="47"
        /></clipPath
      >{/each}
  </defs>
{/snippet}
{#snippet steakSlice(id: string, i: number, showFace: number)}
  {@const x = edges[i + 1]}
  <g clip-path="url(#{id}-slice{i})"><use href="#{id}-crust" /></g>
  {#if i < edges.length - 2 && showFace > 0}
    <path
      d="M{x - 0.6} {back[i + 1]}q{3.8 * showFace} 1 {4.1 *
        showFace} 4.7v{front[i + 1] - back[i + 1] - 5.5}q0 2 {-4.1 *
        showFace} 1.4Z"
      fill="#c78279"
      stroke="#794e3b"
      stroke-width=".95"
    />
    <path
      d="M{x + 0.6 * showFace} {back[i + 1] + 4.3}v{front[i + 1] -
        back[i + 1] -
        8.7}"
      fill="none"
      stroke="#e9aca1"
      stroke-width={1.4 * showFace}
    />
  {/if}
{/snippet}
