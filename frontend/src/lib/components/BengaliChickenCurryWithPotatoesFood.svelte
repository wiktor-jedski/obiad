<svelte:options namespace="svg" />

<script module lang="ts">
  import { cube, chopped, sprig } from "./ChickenCouscousFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";

  // Keep the large chicken piece at the front for the probe, and a potato beside it for the fork.
  export const pieces = [
    [110, 103, 0],
    [141, 99, 1],
    [169, 101, 0],
    [190, 106, 1],
    [83, 113, 1],
    [104, 116, 0],
    [127, 110, 1],
    [152, 112, 0],
    [179, 115, 1],
    [207, 117, 0],
    [76, 125, 0],
    [119, 124, 1],
    [141, 123, 0],
    [160, 121, 1],
    [197, 129, 0],
    [100, 132, 1],
    [127, 136, 0],
    [148, 139, 1],
    [171, 134, 0],
    [189, 139, 1],
  ].map(([x, y, potato], i) => ({
    x,
    y,
    potato: !!potato,
    i,
    angle: ((i * 29) % 50) - 25,
    size: i === 18 ? 1.26 : 0.79 + 0.06 * (i % 3),
  }));
  export const herbs = sites(28);
  const pulpBits = sites(38);
  export { potatoBite, morsel, cilantro, masala };
</script>

{#snippet potatoBite(cook: number)}
  <!-- Cream cut faces, with a russet-red strip of skin still on the curved outside. -->
  <path
    d="M-9 -4 Q-6 -9 1 -8 L9 -4 L10 2 L4 8 Q-1 9 -7 5 L-10 1Z"
    fill={"hsl(" + mix(45, 37, cook) + " 75% " + mix(82, 64, cook) + "%)"}
    stroke="#9f7046"
    stroke-width="1.2"
  />
  <path
    d="M-9 -4 L-2 0 L9 -4 L10 2 L4 8 L-2 5Z"
    fill={"hsl(" + mix(40, 34, cook) + " 65% " + mix(72, 52, cook) + "%)"}
    stroke="none"
  />
  <path
    d="M-9 -4 Q-8 1 -3 3 Q0 6 4 8 Q0 10 -7 6 Q-12 3 -9 -4Z"
    fill={cook > 0.6 ? "#965133" : "#aa5747"}
    stroke="#884a39"
    stroke-width=".8"
  />
  <path
    d="M-5 -5 l4 -1 M3 -3 l3 -1"
    stroke={cook > 0.6 ? "#f4cb73" : "#fff0c1"}
    stroke-width="1.4"
    fill="none"
  />
{/snippet}

{#snippet morsel(potato: boolean, cooked: number, coat: number)}
  {#if potato}{@render potatoBite(cooked)}{:else}{@render cube(
      cooked,
      coat,
    )}{/if}
{/snippet}

{#snippet cilantro(i: number, wilt: number)}
  <g
    transform="rotate({i * 31}) scale({1 - 0.18 * wilt})"
    opacity={1 - 0.12 * wilt}
  >
    {#if i % 3 === 0}<g transform="scale(.24 .27)">{@render sprig()}</g
      >{:else}{@render chopped()}{/if}
  </g>
{/snippet}

<!-- Local coordinates: use (146,120) in the skillet or resize to fit the serving bowl. -->
{#snippet masala(amount: number, spices: number, cooked: number)}
  {#if amount > 0}
    <g transform="scale({Math.sqrt(amount)})">
      <path
        d="M-91 0 Q-89 -10 -73 -15 Q-63 -22 -43 -21 Q-21 -31 0 -26 Q19 -30 39 -23 Q58 -24 69 -17 Q88 -15 90 -5 Q98 5 78 13 Q65 21 47 20 Q24 29 4 26 Q-18 29 -41 22 Q-65 22 -75 14 Q-91 12 -91 0Z"
        fill={"hsl(" +
          mix(9, 21, spices) +
          " 65% " +
          (46 - 7 * spices - 3 * cooked) +
          "%)"}
        stroke="#973e28"
        stroke-width="1.4"
      />
      {#each pulpBits as s (s.i)}
        <g
          transform="translate({83 * s.x} {22 * s.y}) rotate({s.angle * 0.31})"
          stroke="none"
        >
          <path
            d="M-4 0 q2 -2.6 6 -1.3 l1 1.5 q-3 1 -7 -.2Z"
            fill={s.i % 3 ? "#da753f" : "#9d402b"}
            opacity=".8"
          />
          {#if s.i % 3 === 0}<ellipse
              cx="2.3"
              cy="1.2"
              rx="1.3"
              ry=".7"
              fill="#edb66d"
            />{/if}
        </g>
      {/each}
      <path
        d="M-77 -4 q6 -5 16 -6 M40 17 q15 -1 24 -6 M-35 18 q7 2 17 2"
        fill="none"
        stroke="#e79c50"
        stroke-width="1.8"
        opacity=".8"
      />
    </g>
  {/if}
{/snippet}
