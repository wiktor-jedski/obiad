<svelte:options namespace="svg" />

<script module lang="ts">
  import { bread } from "./BreadOmeletteFood.svelte";
  import { sites, strip } from "./MejadraKitchen.svelte";
  import { crumb } from "./GrilledCornWithGarlicMayoGratedCheeseFood.svelte";
  export { onion, broth, crock, toast, grated, cheeseToast };
  export const onions = sites(39);
  export const shreds = sites(45);
  const flecks = sites(11);
  export const stockColor = "#92512d";
</script>

{#snippet onion(i: number, soft: number, brown: number, flour = 0)}
  <g transform="scale({1 - 0.1 * soft} {1 - 0.26 * soft})">
    {@render strip(i, brown)}
    {#if flour > 0}<path
        d="M-10 -.6 Q-5 3 2 1.6 m3 -.8 4 -1.3"
        fill="none"
        stroke="#e9d4a9"
        stroke-width="2.5"
        opacity={flour * 0.75}
      />{/if}
  </g>
{/snippet}

<!-- The same dark stock and soft onion slivers are visible in pot, ladle and crock. -->
{#snippet broth(level: number, stock = 1)}
  {#if level > 0}
    <g
      transform="translate({26 * (1 - level)} {1 - level}) scale({Math.sqrt(
        level,
      )})"
    >
      <ellipse
        rx="94"
        ry="22.7"
        fill="#d5b274"
        stroke="#ac8656"
        stroke-width="1"
      />
      <ellipse
        rx="94"
        ry="22.7"
        fill={stockColor}
        opacity={stock}
        stroke="none"
      />
      <path
        d="M-80 -2 q8 -6 21 -7 m89 -6 q18 .5 29 4 M44 16 q12 -.7 21 -4 m-101 3 9 2"
        fill="none"
        stroke="#ebba77"
        stroke-width="1.7"
        opacity=".8"
      />
    </g>
  {/if}
{/snippet}

{#snippet crock(full: number)}
  <g stroke="#60432e" stroke-width="1.8">
    <path
      d="M-43 1 Q-61 -8 -63 1 Q-65 12 -46 15 M43 1 Q61 -8 63 1 Q65 12 46 15"
      fill="none"
      stroke-width="7"
    />
    <path
      d="M-43 1 Q-61 -8 -63 1 Q-65 12 -46 15 M43 1 Q61 -8 63 1 Q65 12 46 15"
      fill="none"
      stroke="#c08b52"
      stroke-width="3.5"
    />
    <path
      d="M-50 0 Q-49 25 -35 36 Q-26 44 0 45 Q28 44 36 36 Q48 24 50 0Z"
      fill="#a3623a"
    />
    <path
      d="M-46 12 Q0 32 46 12 L42 23 Q0 40 -42 23Z"
      fill="#d9aa70"
      stroke="none"
    />
    <path
      d="M-34 34 Q0 46 35 33"
      stroke="#c98953"
      stroke-width="2.3"
      fill="none"
    />
    <ellipse rx="50" ry="15.6" fill="#eed1a1" />
    <ellipse
      rx="46"
      ry="12.4"
      fill="#b58e65"
      stroke="#ac8057"
      stroke-width="1.1"
    />
  </g>
  {#if full > 0}<g
      transform="translate(0 {2.3 * (1 - full)}) scale({0.48 *
        Math.sqrt(full)} {0.51 * Math.sqrt(full)})"
    >
      {@render broth(1)}
      {#each flecks as f (f.i)}<g
          transform="translate({75 * f.x} {15 * f.y}) rotate({f.angle *
            0.51}) scale(.83 .68)">{@render onion(f.i, 1, 1)}</g
        >{/each}
    </g>{/if}
{/snippet}

{#snippet toast(brown: number)}
  {@render bread()}
  <g opacity={brown}>
    <path
      d="M-25 9 L-27 -6 Q-33 -8 -28 -11 Q-24 -14 -15 -13 Q-8 -15 0 -13 Q8 -15 16 -13 Q23 -14 28 -11 Q32 -8 26 -6 L28 8 Q29 10 24 10 L-21 11 Q-25 12 -25 9Z"
      fill="#ddab65"
      stroke="#ba884c"
      stroke-width="1.2"
    />
    <path
      d="M-24 -7 l10 -2 m7 12 13 -1 M11 -8 l9 1 m-39 14 7 0 m18 -1 9 -1"
      stroke="#be8c4f"
      stroke-width="2.8"
      fill="none"
    />
    {#each flecks as f (f.i)}<ellipse
        cx={24 * f.x}
        cy={8 * f.y}
        rx="1.7"
        ry=".9"
        fill="#996f3e"
        stroke="none"
      />{/each}
  </g>
{/snippet}

{#snippet grated(i: number)}
  {@render crumb("cheese", i)}
{/snippet}

{#snippet cheeseToast(melt: number)}
  {@render toast(1)}
  <g opacity={1 - melt}>
    {#each shreds as s (s.i)}<g
        transform="translate({24 * s.x} {8 * s.y -
          5 * (1 - s.x * s.x - s.y * s.y)}) rotate({s.angle})"
        >{@render grated(s.i)}</g
      >{/each}
  </g>
  {#if melt > 0}<g opacity={melt}>
      <path
        d="M-27 -6 Q-32 -11 -22 -12 Q-12 -16 -3 -12 Q5 -16 13 -13 Q30 -15 28 -7 Q24 -3 28 3 Q32 9 24 11 Q21 12 20 15 Q17 17 16 11 Q8 9 3 12 Q-7 14 -14 11 Q-20 9 -23 12 Q-28 13 -26 7 Q-29 1 -27 -6Z"
        fill="#f2d284"
        stroke="#c1924e"
        stroke-width="1.25"
      />
      <path
        d="M-19 -6 q6 -4 13 -2 m9 11 q8 -4 13 -3"
        fill="none"
        stroke="#fff0bb"
        stroke-width="2.5"
      />
      {#each flecks as f (f.i)}<ellipse
          cx={23 * f.x}
          cy={8 * f.y - 1}
          rx={1.5 + (f.i % 3)}
          ry="1.6"
          fill="#bd8544"
          stroke="none"
          opacity={melt * 0.83}
        />{/each}
    </g>{/if}
{/snippet}
