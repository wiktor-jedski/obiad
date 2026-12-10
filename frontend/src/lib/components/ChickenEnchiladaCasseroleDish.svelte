<svelte:options namespace="svg" />

<script module lang="ts">
  import { roastingPan } from "./BakedChickenDrumsticksWithPotatoesFood.svelte";
  import { tortilla } from "./ChickenTortillaFood.svelte";
  import { chickenStrip } from "./AjiFood.svelte";
  import { cheeseStrand } from "./StuffedPeppersWithMincedMeatAndZucchiniFood.svelte";
  import { ease, part } from "./ZucchiniKitchen.svelte";

  export { dish, contents, tortillaAt, strandAt, cheeseAt, cutFace };
  export const red = "#aa402b";
  export const surfaceY = (layer: number) => -4.5 * layer;
  export const tortillaX = (i: number) => (i === 0 ? -47 : 47);
  /** Area covered by sauce across the bottom of the casserole dish. */
  export const sauceBed =
    "M-92 -26 Q-88 -28 -78 -27 L81 -27 Q89 -28 92 -22 L104 23 Q106 27 99 27 H-103 Q-109 27 -106 21Z";
  const pool =
    "M-48 2Q-50 -7 -41 -13Q-37 -21 -24 -20Q-12 -26 0 -22Q15 -26 26 -20Q44 -20 45 -11Q52 -7 48 2Q52 10 41 13Q36 23 23 20Q16 26 6 22Q-8 26 -18 21Q-31 25 -37 17Q-50 17 -46 8Z";
  const melted =
    "M-44 1Q-47 -5 -39 -9Q-41 -17 -31 -16Q-24 -22 -14 -18Q-6 -23 2 -18Q16 -23 23 -16Q32 -17 34 -12Q48 -13 45 -6Q50 0 42 5Q48 12 38 13Q35 21 25 16L22 19Q20 24 17 20Q16 15 11 18Q4 22 -6 17Q-17 23 -23 17Q-35 22 -38 12Q-47 13 -41 7Q-47 6 -44 1Z";
  export const chickenRows = Array.from({ length: 4 }, (_, g) =>
    Array.from({ length: 10 }, (_, i) => ({
      g,
      i,
      x: (g % 2 ? 47 : -47) - 31 + (i % 5) * 15 + 3 * Math.floor(i / 5),
      y: (g < 2 ? -10 : 8) + (i < 5 ? -3 : 4) + ((i * 7) % 5),
      a: ((i * 29 + g * 11) % 61) - 29,
      release: 0.49 + 0.046 * (i % 5) + 0.011 * Math.floor(i / 5),
    })),
  );
  export const jack = Array.from({ length: 60 }, (_, i) => ({
    i,
    x: -85 + (i % 12) * 15.2 + ((i * 3) % 5),
    y: -17 + Math.floor(i / 12) * 8.0 + ((i * 7) % 4),
    a: ((i * 31) % 111) - 55,
  }));
  export const cheeseDrop = (x: number) => 0.13 + 0.59 * part(x, -86, 88);
  export const sauceOn = (f: number) => ease(f, 0.46, 0.54);
  export const spread = (f: number) => ease(f, 0.54, 0.82);
  const marks = [
    [-32, -5, 2],
    [-16, 9, 3],
    [-7, -13, 4],
    [12, 3, 3],
    [24, -9, 4],
    [36, 5, 2],
    [5, 11, 2],
    [-28, -11, 2],
  ];
  const yoke = [
    [-90, 9],
    [-59, 20],
    [-22, -12],
    [1, 1],
    [32, 20],
    [78, -13],
    [92, 7],
  ];
</script>

{#snippet dish()}<g transform="translate(-158 -110)">{@render roastingPan(0)}</g
  >{/snippet}
{#snippet tortillaAt(i: number)}<g transform="scale(.82 .83)"
    >{@render tortilla(i)}</g
  >{/snippet}
{#snippet strandAt(a: number)}<g transform="rotate({a}) scale(.74 .72)"
    >{@render chickenStrip()}</g
  >{/snippet}
{#snippet cheeseAt(a: number)}<g transform="rotate({a}) scale(1.02 .95)"
    >{@render cheeseStrand()}</g
  >{/snippet}

<!-- Only the portion reached by the ladle can be wet. Bottom sauce and sauce between layers have different footprints. -->
{#snippet coating(id: string, f: number, wide: boolean)}
  {@const load = sauceOn(f)}
  {@const wipe = spread(f)}
  {@const x = wide ? -59 : -20}
  {#if load > 0}
    <clipPath id="{id}-swipe"
      ><ellipse
        cx={x + (wide ? 60 : 21) * wipe}
        cy="0"
        rx={load * ((wide ? 30 : 16) + (wide ? 102 : 47) * wipe)}
        ry={load * ((wide ? 16 : 12) + (wide ? 32 : 22) * wipe)}
      /></clipPath
    >
    <g clip-path="url(#{id}-swipe)">
      <path
        d={wide ? sauceBed : pool}
        fill={red}
        stroke="#8c382a"
        stroke-width="1.1"
      />
      {#if wide}<path
          d="M-89 16q17 3 35 1m10-34q11-3 27-1m60 36q21 3 37-1m-28-32q12-3 23 0"
          stroke="#d7774c"
          stroke-width="2"
          fill="none"
        />
      {:else}<path
          d="M-36 9q10 3 17 0m-9-21q9-4 17-2m24 25q9 2 17-2m-5-21 7 3"
          fill="none"
          stroke="#df8457"
          stroke-width="1.7"
        />{/if}
    </g>
  {/if}
{/snippet}

{#snippet contents(id: string, base: number, work: number, baked = 0, time = 0)}
  {@render coating(id + "-base", base, true)}
  {#each [0, 1, 2] as layer (layer)}
    {@const here = work - 4 * layer}
    {@const melt = ease(baked, 0.02, 0.68)}
    {@const golden = ease(baked, 0.53, 0.98)}
    {#if here > 0}
      <g transform="translate(0 {surfaceY(layer)})">
        {#each [0, 1] as i (i)}
          {#if 2 * here >= i + 0.74}<g transform="translate({tortillaX(i)} 0)"
              >{@render tortillaAt(i)}</g
            >{/if}
        {/each}
        {#if here > 1}{#each chickenRows as row, g (g)}
            {#each row as s (s.i)}
              {#if 4 * (here - 1) >= g + s.release + 0.1}<g
                  transform="translate({s.x} {s.y})">{@render strandAt(s.a)}</g
                >{/if}
            {/each}
          {/each}{/if}
        {#if here > 2}{#each [0, 1] as i (i)}<g
              transform="translate({tortillaX(i)} 0)"
              >{@render coating(
                id + "-" + layer + "-" + i,
                part(2 * (here - 2) - i),
                false,
              )}</g
            >{/each}{/if}
        {#if here > 3 && melt < 1}<g opacity={1 - melt}
            >{#each jack as s (s.i)}
              {#if here - 3 >= cheeseDrop(s.x) + 0.16}<g
                  transform="translate({s.x} {s.y})">{@render cheeseAt(s.a)}</g
                >{/if}
            {/each}</g
          >{/if}
        {#if melt > 0}
          {#each [0, 1] as i (i)}<g
              transform="translate({tortillaX(i)} 0) scale({i === 1
                ? -1
                : 1} 1)"
              opacity={melt}
            >
              <path
                d={melted}
                fill="#f2d594"
                stroke="#c59c5e"
                stroke-width="1.2"
              />
              <path
                d="M-35 -5q4-6 15-7m0 22q6 3 12 0m21-20q7-3 14 2m4 14q4 1 7-1"
                fill="none"
                stroke="#fff0c8"
                stroke-width="2.5"
              />
              {#if layer === 2}{#each marks as m, k (m)}<g
                    transform="translate({m[0]} {m[1]}) rotate({((k % 3) - 1) *
                      15}) scale({m[2] / 3})"
                    opacity={golden}
                  >
                    <path
                      d="M-5 1q-2-2 2-4q4-2 8 0q1 3-3 4q-5 1-7 0Z"
                      fill="#d5a35b"
                      stroke="none"
                    /><path
                      d="M-2 0q1-2 5-1"
                      stroke="#ab753e"
                      fill="none"
                      stroke-width="1.4"
                    />
                  </g>{/each}{/if}
            </g>{/each}
          {#if layer === 2}{#each yoke as dot, i (dot)}
              {@const pulse = (time * 4.6 + i * 0.37) % 1}
              <ellipse
                cx={dot[0]}
                cy={dot[1] - 0.9 * pulse}
                rx={1.7 + 3.4 * pulse}
                ry={1 + 1.9 * pulse}
                fill="#b84b2e"
                stroke="#f5c990"
                stroke-width="1.4"
                opacity={melt * (1 - pulse * pulse)}
              />
            {/each}{/if}
        {/if}
      </g>
    {/if}
  {/each}
{/snippet}

<!-- Cross section of the served front corner: three tortillas enclose ribbons of chicken, red sauce and melted Jack. -->
{#snippet cutFace()}
  {#each [0, 1, 2] as k (k)}
    <g transform="translate(0 {k * 5.2})">
      <path
        d="M3 -6L5 13Q5 17 10 17H93Q100 17 99 12L94 -6V-.8L99 17.2Q100 22.2 93 22.2H10Q5 22.2 5 18.2L3 -.8Z"
        fill="#b55136"
        stroke="#98432f"
        stroke-width=".8"
      />
      <path
        d="M3 -.8L5 18.2Q5 22.2 10 22.2H93Q100 22.2 99 17.2L94 -.8"
        fill="none"
        stroke="#efcc89"
        stroke-width="1.75"
      />
      <path
        d="M8 16l5 3 6 .3m6-.8 7 1.4 5-.9m8 .1 6 1 4-.8m5 .2 8-1 4 1.1m7-.4 9 .5m7-3 2-4"
        stroke="#ebcc9d"
        fill="none"
        stroke-width="1.95"
      />
    </g>
  {/each}
{/snippet}
