<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { ease, mix, onionDie } from "./ZucchiniKitchen.svelte";
  import { mince } from "./CabbageRollFood.svelte";
  import { bite } from "./StuffedPepperFood.svelte";
  import { kidney } from "./CabbageAndMincedMeatCasseroleFood.svelte";
  import { chopped } from "./ChickenCouscousFood.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  export {
    onions,
    sauce,
    crumbles,
    tomatoes,
    veg,
    seasoningBit,
    seasoned,
    garnish,
    finished,
    openedCan,
    bubbles,
    stirring,
  };
  export const onionSites = sites(28);
  export const meats = sites(40);
  export const tomatoSites = sites(17);
  export const additions = sites(46).map((s) => ({
    ...s,
    // SAFETY: The three branches select pepper, bean, or corn, exactly the members of Veg.
    kind: (s.i % 7 === 0 || s.i % 7 === 4
      ? "pepper"
      : s.i % 2 === 0
        ? "bean"
        : "corn") as Veg,
  }));
  export const herbs = sites(16);
  export type Veg = "pepper" | "corn" | "bean";
  const bubblesAt = sites(11);
  const flakes = sites(27);
  export const stock = "#d9af66";
  export const surface = "#9b402b";
</script>

{#snippet onions()}
  {#each onionSites as s (s.i)}
    <g
      transform="translate({146 + 79 * s.x} {120 + 22 * s.y}) rotate({s.angle +
        26}) scale(.71 .59)"
      opacity=".62">{@render onionDie()}</g
    >
  {/each}
{/snippet}

<!-- All pan food uses skillet coordinates, including when a portion is put in the serving bowl. -->
{#snippet sauce(level: number, cooked: number)}
  {#if level > 0}
    <g
      transform="translate(146 {121 + 4 * (1 - level)}) scale({Math.sqrt(
        level,
      )})"
    >
      <ellipse
        rx="91"
        ry="28"
        fill={`hsl(${12 + 2 * cooked} ${61 - 6 * cooked}% ${44 - 6 * cooked}%)`}
        stroke="#893e2d"
        stroke-width="1.3"
      />
      <path
        d="M-85 0 Q-78 -9 -61 -13 M-48 18 q16 5 31 5 M60 10 q9 -2 17 -6 M14 -19 q10 -1 18 2"
        fill="none"
        stroke="#e6854e"
        stroke-width="1.8"
        opacity=".84"
      />
    </g>
  {/if}
{/snippet}

{#snippet crumbles(stir: number, coated: number)}
  {#each meats as s (s.i)}
    {@const push =
      Math.sin(Math.PI * stir) * Math.sin(4 * Math.PI * stir + s.i * 0.47)}
    <g
      transform="translate({146 + 79 * s.x + 5 * push} {120 +
        22 * s.y +
        1.9 * push}) rotate({s.angle + 11 * push}) scale({0.92 -
        0.13 * coated})"
    >
      {@render mince(1)}
      <path
        d="M-5 1 q2 3 6 1 q4 1 6 -2 q1 5 -4 5 q-5 2 -8 -1Z"
        fill="#95472d"
        stroke="none"
        opacity={0.88 * coated}
      />
    </g>
  {/each}
{/snippet}

{#snippet tomatoes(stir: number)}
  {#each tomatoSites as s (s.i)}
    {@const j = 3 * Math.sin(stir * Math.PI) * Math.cos(11 * stir + s.i)}
    <g
      transform="translate({146 - 78 * s.x + j} {121 -
        23 * s.y +
        j * 0.4}) rotate({s.angle}) scale(.73 .61)">{@render bite("tomato")}</g
    >
  {/each}
{/snippet}

{#snippet veg(kind: Veg)}
  {#if kind === "bean"}{@render kidney()}
  {:else if kind === "corn"}{@render bite("corn")}
  {:else}
    <path
      d="M-10 -.6 Q-5 -2 0 -4 L9 -3 8 .5 Q2 .2 -3 3 L-8 4Z"
      fill="#ce5035"
      stroke="#8c382a"
      stroke-width="1.2"
    />
    <path
      d="M-7 0 q5 -2 9 -2"
      fill="none"
      stroke="#f48a58"
      stroke-width="1.5"
    />
  {/if}
{/snippet}

{#snippet seasoningBit(kind: number)}
  {#if kind === 2}<path
      d="m-2 -1 3 1 -1 1 -3 -1Z m2 -1 1 -2 1 1 -1 2Z"
      fill="#81874a"
      stroke="#616d3e"
      stroke-width=".45"
    />
  {:else}<path
      d="m-1.6 -.9 2.4 -.8 .9 1.8 -1.5 1.3 -2 -.4Z"
      fill={["#fff6df", "#39332e", "", "#fff2d6", "#bc9859"][kind]}
      stroke={["#bcb293", "#614d3a", "", "#d0b98e", "#886d38"][kind]}
      stroke-width=".55"
    />{/if}
{/snippet}
{#snippet seasoned()}
  {#each flakes as s (s.i)}<g
      transform="translate({146 + s.x * 79} {120 +
        s.y * 23}) rotate({s.angle}) scale(.76)"
      >{@render seasoningBit(s.i % 5)}</g
    >{/each}
{/snippet}
{#snippet garnish()}
  {#each herbs as s (s.i)}<g
      transform="translate({146 + s.x * 76} {118 +
        s.y * 21}) rotate({s.angle}) scale(.75)">{@render chopped()}</g
    >{/each}
{/snippet}
{#snippet finished(level: number, parsley = false)}
  {@render sauce(level, 1)}{@render crumbles(0, 1)}{@render tomatoes(
    0,
  )}{@render seasoned()}
  {#each additions as s (s.i)}<g
      transform="translate({146 + 80 * s.y} {119 -
        22 * s.x}) rotate({s.angle}) scale(.83)">{@render veg(s.kind)}</g
    >{/each}
  {#if parsley}{@render garnish()}{/if}
{/snippet}

<!-- A rolled-rim food can, viewed at its pouring lip (19,0). The paper label identifies the contents. -->
{#snippet openedCan(kind: "corn" | "bean" | "tomato", level: number)}
  <g stroke="#586766" stroke-width="1.5">
    <path d="M-19 0 Q0 -5 19 0 V39 Q0 47 -19 39Z" fill="#b7c4c0" />
    <path
      d="M-19 9 Q0 15 19 9 V31 Q0 37 -19 31Z"
      fill={kind === "corn"
        ? "#f2d89a"
        : kind === "bean"
          ? "#e4be9e"
          : "#f1cb98"}
    />
    <path d="M-16 5 Q0 11 16 5 M-16 36 Q0 41 16 36" fill="none" />
    <ellipse rx="19" ry="5.1" fill="#627173" />
    <ellipse
      rx={16.5 * level}
      ry={3.5 * level}
      fill={kind === "bean"
        ? "#854c42"
        : kind === "corn"
          ? "#dbbd7b"
          : "#bd4a32"}
    />
    <g transform="translate(0 22) scale(1.05)">
      {#if kind === "tomato"}
        <path
          d="M-9 -2 Q-9 -9 -2 -7 Q6 -11 9 -4 Q12 2 6 6 Q0 10 -6 6 Q-10 3 -9 -2Z"
          fill="#c94f35"
          stroke="#a34a34"
        /><path
          d="m0 -5 -5 -2 5 1 1 -4 1 4 4 -1 -4 3Z"
          fill="#62814e"
          stroke="none"
        />
      {:else}{@render veg(kind)}{/if}
    </g>
  </g>
{/snippet}

{#snippet bubbles(t: number, strength = 1)}
  {#each bubblesAt as s (s.i)}
    {@const wave = (t * 4 + 0.37 * s.i) % 1}
    <ellipse
      cx={146 + 83 * s.x}
      cy={120 + 24 * s.y - 1.8 * wave}
      rx={1 + 3.1 * wave}
      ry={0.7 + 1.3 * wave}
      fill="none"
      stroke="#f2bf87"
      stroke-width="1.25"
      opacity={strength * (1 - wave)}
    />
  {/each}
{/snippet}
{#snippet stirring(t: number)}
  {#if t > 0 && t < 1}
    {@const reach = ease(t, 0, 0.12) - ease(t, 0.86, 1)}
    {@const angle = 4 * Math.PI * ease(t, 0.1, 0.9)}
    <g opacity={Math.min(1, reach * 3)}
      ><WoodenSpoon
        x={146 + 51 * Math.cos(angle) + 30 * (1 - reach)}
        y={119 + 11 * Math.sin(angle) - 44 * (1 - reach)}
        angle={29 + 14 * Math.cos(angle)}
      /></g
    >
  {/if}
{/snippet}
