<svelte:options namespace="svg" />

<script module lang="ts">
  import { cube } from "./BeefStewFood.svelte";
  import { bay, pot } from "./OssobucoFood.svelte";
  import { shaker } from "./TongsAndShaker.svelte";
  import { mix, ease } from "./ZucchiniKitchen.svelte";

  export { chunk, broth, bulb, leaf, shreds, seasoned, seasoning };
  // Positions are in the braiser's own coordinates, also used when it changes stations.
  export const beef = [
    [100, 88],
    [132, 83],
    [162, 81],
    [192, 83],
    [220, 90],
    [103, 100],
    [131, 102],
    [161, 105],
    [192, 102],
    [219, 100],
  ];
  export const leaves = [
    [102, 93, -27],
    [176, 83, 22],
    [198, 101, -8],
  ];
  const fibers = Array.from({ length: 11 }, (_, i) => ({
    x: ((i * 13) % 15) - 7,
    y: ((i * 7) % 13) - 6,
    a: ((i * 23) % 45) - 22,
    length: 0.62 + ((i * 5) % 6) * 0.075,
    color: ["#986848", "#bb865d", "#84553f", "#aa7453"][i % 4],
  }));
  const grains = Array.from({ length: 22 }, (_, i) => i);
</script>

{#snippet chunk(i: number, brown: number, waterline = 0, tender = 0)}
  <g transform="rotate({(i % 3) * 8 - 7}) scale(.89 .74)">
    <svg
      x="-18"
      y="-14"
      width="36"
      height={33 - waterline * 20}
      overflow="hidden"
    >
      <g transform="translate(18 14)">
        {@render cube(brown)}
        {#if tender > 0}
          <g opacity={tender} fill="none" stroke-linecap="round">
            <path
              d="M-12 -4 l6 2 7 -3 8 -2 M-9 3 l6 3 6 -1 m-12 4 5 2"
              stroke="#c39775"
              stroke-width="1.7"
            />
            <path
              d="M-11 0 l6 3 4 -.6 M6 4 l5 -2 m-18 7 4 2"
              stroke="#644a36"
              stroke-width="1.4"
            />
          </g>
        {/if}
      </g>
    </svg>
  </g>
{/snippet}

{#snippet bulb(cooked: number, submerged: number)}
  <g transform="scale({1 + 0.18 * cooked} {1 - 0.5 * cooked})">
    <svg
      x="-20"
      y="-25"
      width="40"
      height={42 - 12 * submerged}
      overflow="hidden"
    >
      <g transform="translate(20 25)">
        <path
          d="M-3 -21 l4 3 3 -3 Q4 -15 10 -12 C24 -3 20 12 9 15 Q-4 20 -14 12 Q-24 0 -12 -11 Q-4 -15 -3 -21Z"
          fill="#efe4b6"
          stroke="#aa956c"
          stroke-width="1.5"
        />
        <path
          d="M-3 -21 l4 3 3 -3 Q4 -15 10 -12 C24 -3 20 12 9 15 Q-4 20 -14 12 Q-24 0 -12 -11 Q-4 -15 -3 -21Z"
          fill="#bc9967"
          stroke="none"
          opacity={0.88 * cooked}
        />
        <path
          d="M-5 -12 Q-15 -1 -10 9 M1 -13 Q-4 0 -1 12 M6 -12 Q15 -1 10 10"
          fill="none"
          stroke={cooked > 0.5 ? "#a6885b" : "#cbbd8c"}
          stroke-width="1.2"
        />
      </g>
    </svg>
  </g>
{/snippet}

{#snippet leaf(i: number)}
  <g transform="rotate({leaves[i][2]}) scale(.92)">{@render bay()}</g>
{/snippet}

{#snippet broth(level: number, rich: number)}
  {@render pot("#886747")}
  {#if level > 0}
    <ellipse
      cx="160"
      cy={97 - 4 * level}
      rx={93 * Math.sqrt(level)}
      ry={23 * Math.sqrt(level)}
      fill="#ba986a"
      stroke="none"
    />
    <ellipse
      cx="160"
      cy={97 - 4 * level}
      rx={93 * Math.sqrt(level)}
      ry={23 * Math.sqrt(level)}
      fill="#784a30"
      stroke="none"
      opacity={rich * 0.84}
    />
    <path
      d="M-73 1 q10 -5 19 -4 m80 14 q15 0 23 -4"
      transform="translate(160 {97 - 4 * level}) scale({Math.sqrt(level)})"
      fill="none"
      stroke="#d7b186"
      stroke-width="1.45"
    />
  {/if}
{/snippet}

<!-- One clump becomes a fan of irregular lengthwise muscle fibers at the spoon strike. -->
{#snippet shreds(i: number, spread = 1, crust = 0)}
  <g transform="rotate({((i * 37) % 38) - 19})">
    {#each fibers as fiber, j (fiber)}
      <g
        transform="translate({fiber.x * (0.72 + 0.38 * spread)} {fiber.y *
          (0.55 + 0.58 * spread)}) rotate({fiber.a *
          spread}) scale({fiber.length * (0.7 + 0.3 * spread)} .84)"
      >
        <path
          d="M-13 1 Q-8 -3 -3 -2 L3 -3 Q9 -4 13 -2 L18 -3 Q14 1 8 1 L2 1 Q-6 4 -11 3 L-15 4Z"
          fill={fiber.color}
          stroke="#684731"
          stroke-width=".95"
        />
        <path
          d="M-9 1 q5 -2 8 -2 l5 -1 m3 0 4 -.2"
          fill="none"
          stroke="#ddad80"
          stroke-width="1.1"
          opacity={1 - 0.45 * crust}
        />
        {#if crust > 0}
          <path
            d={j % 2
              ? "M-15 4 l4 -4 5 -2 5 .4 -3 1 -2 1.5 5 -.8 -2 1.9 -6 1.5Z"
              : "M-1 -2 Q7 -5 13 -2 l5 -1 q-3 3.5 -9 4 l1.8 -1.7 -5 .3 1.8 -1.4Z"}
            fill="#512f20"
            stroke="none"
            opacity={crust}
          />
        {/if}
      </g>
    {/each}
  </g>
{/snippet}

{#snippet seasoned(t: number, pepper: boolean, sourceX: number)}
  {#each grains as i (i)}
    {@const f = ease(t, 0.08 + 0.029 * i, 0.32 + 0.029 * i)}
    {#if f > 0}
      {@const tx = 106 + ((i * 37 + (pepper ? 9 : 0)) % 109)}
      {@const ty = 86 + ((i * 11) % 19)}
      <path
        d={pepper
          ? "M-1.6 -.2 l.8 -1.2 1.8 .2 .6 1.1 -1.8 .8Z"
          : "M-1.1 0 l1 -1.4 1.2 1.3 -1.3 1Z"}
        fill={pepper ? "#312b24" : "#fff1d2"}
        stroke="none"
        transform="translate({mix(
          sourceX + 4 * Math.sin((t - 0.05) * 7 * Math.PI),
          tx,
          f,
        )} {mix(63, ty, f * f)}) rotate({i * 29})"
      />
    {/if}
  {/each}
{/snippet}

{#snippet seasoning(t: number, pepper: boolean, sourceX: number)}
  {#if t > 0 && t < 1}
    <g opacity={ease(t, 0, 0.07) - ease(t, 0.87, 1)}
      >{@render shaker(sourceX, pepper, t)}</g
    >
  {/if}
  {@render seasoned(t, pepper, sourceX)}
{/snippet}
