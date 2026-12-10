<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { spoon, onionDie, ease, part, mix } from "./ZucchiniKitchen.svelte";
  import { cube } from "./ChickenCouscousFood.svelte";
  import { chunk } from "./RatatouilleFood.svelte";
  import { pea } from "./ChickenGratinFood.svelte";
  import { pot } from "./OssobucoFood.svelte";

  type Kind = "chicken" | "onion" | "pepper" | "carrot" | "pea";
  function pieces(kind: Kind, count: number, phase: number) {
    return sites(count).map((s) => ({
      ...s,
      kind,
      key: kind + s.i,
      x: s.x * Math.cos(phase) - s.y * Math.sin(phase),
      y: s.x * Math.sin(phase) + s.y * Math.cos(phase),
    }));
  }
  export const poultry = [
    ...pieces("chicken", 13, 0.8),
    ...pieces("onion", 24, 2.8),
  ].sort((a, b) => a.y - b.y);
  export const vegetables = [
    ...pieces("pepper", 18, 1.7),
    ...pieces("carrot", 37, 0.1),
  ].sort((a, b) => a.y - b.y);
  export const peas = pieces("pea", 43, 2.2);
  export const grains = sites(86);
  const specks = sites(17);
  export { morsel, longGrain, riceBed, powder, fond, snowflake, shreds };
</script>

{#snippet longGrain(i: number, cooked: number, golden: number)}
  <g
    transform="scale({0.78 + 0.22 * cooked} {0.73 + 0.27 * cooked})"
    stroke-width=".6"
  >
    <path
      d="M-5.3 .8 Q-3.4 -1.7 .6 -1.7 Q4.4 -1.9 5.3 -.8 Q4 1.7 -.4 1.8 Q-4.3 2 -5.3 .8Z"
      fill={`rgb(${mix(249, 250, golden)} ${mix(242, 200 - (i % 3) * 6, golden)} ${mix(208, 79 - (i % 3) * 8, golden)})`}
      stroke={golden > 0.45 ? "#bb893d" : "#bbab89"}
    />
    <path
      d="M-2.6 .1 q2 -1 4.3 -.8"
      stroke="#fff1b7"
      stroke-width=".8"
      fill="none"
    />
  </g>
{/snippet}

{#snippet shreds(i: number, cooked = 0)}
  <path
    d={i % 2
      ? "M-8 1 q3 -4 7 -2 t8 -1 l-.7 2 q-4 3 -8 1 q-3 -1 -6 2Z"
      : "M-7 -1 q5 1 8 -2 q3 -2 6 0 l-1 1 q-3 -.5 -6 2 q-4 3 -8 1Z"}
    fill={cooked > 0.55 ? "#df8539" : "#f3a04b"}
    stroke="#b56731"
    stroke-width=".8"
  />
{/snippet}

{#snippet morsel(kind: Kind, i: number, cooked: number, spice = 1, frost = 0)}
  {#if kind === "chicken"}
    {@render cube(cooked, 0)}
    <path
      d="M-8 -4 l6 -4 10 3 -5 4 -5 1Z"
      fill="#d5a548"
      opacity={0.55 * spice}
      stroke="none"
    />
    <path
      d="m-4 -4 2 -.8 m4 7 1.5 -.6"
      fill="none"
      stroke="#856432"
      stroke-width="1.3"
      opacity={spice}
    />
  {:else if kind === "onion"}
    <g transform="scale(.93 {1 - 0.3 * cooked})"
      >{@render onionDie()}<path
        d="M-4 -2 l4 -3 5 2 v6 l-4 2 -5 -2Z"
        fill="#c29149"
        opacity={0.54 * cooked + 0.12 * spice}
        stroke="none"
      /></g
    >
  {:else if kind === "carrot"}{@render shreds(i, cooked)}
  {:else if kind === "pepper"}
    <g transform="scale(.85 {0.83 - 0.17 * cooked})"
      >{@render chunk("pepper", 1)}<path
        d="M-7 2 l4 2 3 0"
        stroke="#a45339"
        stroke-width="1.5"
        fill="none"
        opacity={cooked}
      /></g
    >
  {:else}
    {@render pea()}
    {#if frost > 0}<g opacity={frost} fill="#e2f1e7" stroke="none"
        ><ellipse cx="-1.6" cy="-1.9" rx="2.3" ry="1.4" /><circle
          cx="1.4"
          cy=".1"
          r=".95"
        /></g
      >{/if}
  {/if}
{/snippet}

<!-- Pot and contents use the same local origin: the centre of its open rim. -->
{#snippet riceBed(oiled = 0, turn = 0)}
  <g transform="translate(-160 -93)">{@render pot("#b99049")}</g>
  <path
    d="M-92 1 Q-93 -8 -76 -11 Q-61 -20 -45 -17 Q-30 -25 -13 -21 Q4 -25 18 -22 Q32 -25 47 -18 Q66 -21 76 -12 Q89 -12 90 -4 Q99 4 82 10 Q68 16 53 16 Q37 22 17 20 Q0 25 -17 20 Q-36 24 -56 16 Q-78 16 -89 8Z"
    fill={oiled > 0.55 ? "#dfab4d" : "#e5b34e"}
    stroke="#b28842"
    stroke-width="1.3"
  />
  {#each grains as s (s.i)}
    {@const a = turn * (0.62 + 0.23 * (s.i % 3))}
    <g
      transform="translate({85 * (s.x * Math.cos(a) - s.y * Math.sin(a))} {18 *
        (s.x * Math.sin(a) + s.y * Math.cos(a)) -
        1}) rotate({s.angle + 12 * turn})">{@render longGrain(s.i, 1, 1)}</g
    >
  {/each}
{/snippet}

{#snippet powder(t: number, x: number, y: number, color: string, small = false)}
  {@const tilt = ease(t, 0.06, 0.32)}
  {@const gone = ease(t, 0.73, 0.96)}
  {@const size = small ? 0.61 : 0.72}
  {@const spoonY = Math.max(61, y - 55)}
  {#if t >= 0 && gone < 1}
    <g
      transform="translate({x + 20 * gone} {spoonY -
        2 * gone -
        7 * (1 - tilt)}) rotate({-37 * tilt}) scale({size})"
      opacity={1 - gone}
    >
      {@render spoon()}
      {#if t < 0.69}<ellipse
          transform="rotate(-20)"
          cy="-1.2"
          rx={11 * (1 - ease(t, 0.25, 0.69))}
          ry={4.6 * (1 - ease(t, 0.25, 0.69))}
          fill={color}
          stroke="none"
        />{/if}
    </g>
  {/if}
  {#each specks as s (s.i)}
    {@const fall = part(t, 0.23 + s.i * 0.018, 0.48 + s.i * 0.018)}
    {#if fall > 0}<ellipse
        cx={mix(x + 2 * s.x, x + s.x * 18, fall)}
        cy={mix(spoonY + 2, y + s.y * 4, fall * fall)}
        rx={small ? 1.1 : 1.75}
        ry={small ? 0.8 : 1.15}
        fill={color}
        stroke="none"
      />{/if}
  {/each}
{/snippet}

{#snippet fond()}
  <g fill="#81563b" stroke="none">
    {#each [[86, 116], [102, 103], [126, 134], [168, 105], [190, 127], [215, 114], [153, 131], [139, 112]] as xy, i (xy)}
      <path
        d="M-4 0 q3 -2 5 -1 l3 2 -4 1Z"
        transform="translate({xy[0]} {xy[1]}) rotate({i * 29})"
      />
    {/each}
  </g>
{/snippet}

{#snippet snowflake()}
  <path
    d="M-8 0 H8 M-4 -7 l8 14 M-4 7 l8 -14 M-6 -2 l2 2 -2 2 m12 -4 -2 2 2 2 M-4 -5 l3 1 .5 -3 m2 14 .2 -3 3 .6 M-4 5 l3 -1 .5 3 m2 -14 .2 3 3 -.6"
    fill="none"
    stroke="#ecf8ef"
    stroke-linecap="round"
    stroke-width="1.35"
  />
{/snippet}
