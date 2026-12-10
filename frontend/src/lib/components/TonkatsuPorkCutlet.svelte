<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  export const flecks = sites(64);
  export { flake };
</script>

<script lang="ts">
  import { chop } from "./PorkChopsInMustardCreamSauceFood.svelte";
  import { part } from "./ZucchiniKitchen.svelte";
  let {
    coating = 0,
    seasoned = 0,
    brown = 0,
  }: { coating?: number; seasoned?: number; brown?: number } = $props();
  const id = $props.id();
</script>

{#snippet flake(i: number, brown = 0)}
  <path
    d={i % 3 === 0
      ? "M-2.6 -.4 l1.8 -1.4 3.2 .2 -.7 1.5 -2.6 1Z"
      : "M-1.6 -1.3 l2.4 .3 1.3 1.4 -1.6 .8 -2.5 -1Z"}
    fill={"hsl(" +
      (42 - 11 * brown) +
      " " +
      (63 + 7 * brown) +
      "% " +
      (87 - (i % 4) * 4 - 29 * brown) +
      "%)"}
    stroke={"hsl(" + (36 - 13 * brown) + " 55% " + (62 - 25 * brown) + "%)"}
    stroke-width=".45"
  />
{/snippet}

<!-- The alpha silhouette includes the front edge: the same pork chop keeps its shape through every dip and fry. -->
<defs
  ><g id="{id}-pork">{@render chop()}</g>
  <mask
    id="{id}-skin"
    style="mask-type:alpha"
    maskUnits="userSpaceOnUse"
    x="-38"
    y="-24"
    width="76"
    height="52"><use href="#{id}-pork" /></mask
  ></defs
>
<use href="#{id}-pork" />
{#if seasoned || coating}
  <g mask="url(#{id}-skin)">
    {#if seasoned && coating < 1}<g opacity={seasoned}>
        {#each flecks as f (f.i)}{#if f.i % 2 === 0}<circle
              cx={31 * f.x}
              cy={1 + 16 * f.y}
              r={f.i % 4 ? 0.8 : 1.1}
              fill={f.i % 4 ? "#483a30" : "#fff8dc"}
              stroke="none"
            />{/if}{/each}
      </g>{/if}
    {#if coating > 0 && coating < 2}<g opacity={part(coating)}>
        <rect
          x="-36"
          y="-24"
          width="72"
          height="52"
          fill="#cfbfa6"
          stroke="none"
        />
        <use href="#{id}-pork" opacity=".14" />
        <path
          d="M-34 -21 H36 V3 Q23 19 10 13 Q-1 8 -14 15 Q-25 19 -35 5Z"
          fill="#eee5d3"
          stroke="none"
        />
        {#each flecks as f (f.i)}{#if f.i % 2}<ellipse
              cx={30 * f.x}
              cy={17 * f.y}
              rx="1.7"
              ry=".8"
              fill={f.i % 3 ? "#fffae9" : "#cbb89c"}
              stroke="none"
            />{/if}{/each}
      </g>{/if}
    {#if coating > 1 && coating < 3}<g opacity={part(coating, 1, 2)}>
        <rect
          x="-36"
          y="-24"
          width="72"
          height="52"
          fill="#d09843"
          stroke="none"
        />
        <path
          d="M-35 -22 H35 V3 Q21 19 9 13 Q-1 9 -15 15 Q-25 18 -34 4Z"
          fill="#ebbe64"
          stroke="none"
        />
        <path
          d="M-26 -4 q6 -7 17 -8 M-6 7 q7 -5 16 -3 m4 -12 7 1"
          stroke="#ffe2a0"
          fill="none"
          stroke-width="1.6"
        />
      </g>{/if}
    {#if coating > 2}<g opacity={part(coating, 2, 3)}>
        <rect
          x="-36"
          y="-24"
          width="72"
          height="52"
          fill={"hsl(" + (37 - 11 * brown) + " 60% " + (75 - 32 * brown) + "%)"}
          stroke="none"
        />
        <path
          d="M-36 6 Q-25 21 -15 16 Q-4 9 5 13 Q19 21 34 3 V29 H-36Z"
          fill={"hsl(" + (34 - 12 * brown) + " 54% " + (60 - 27 * brown) + "%)"}
          stroke="none"
        />
        {#each flecks as f (f.i)}<g
            transform="translate({35 * f.x} {1 +
              20 * f.y}) rotate({f.angle}) scale({1.45 - 0.3 * brown} {1.28 -
              0.18 * brown})">{@render flake(f.i, brown)}</g
          >{/each}
      </g>{/if}
  </g>
{/if}
