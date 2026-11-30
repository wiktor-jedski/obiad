<svelte:options namespace="svg" />

<script module lang="ts">
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { ring, garnish } from "./PotatoSaladFood.svelte";
  /** Draw the seed and its removable hull separately, then build the egg layer and toppings. */
  export { bean, skin, crumb, eggs, round };
  /** Bean positions shared by the sieve, the mixing dish and the baked frittata. */
  export const beans = sites(13, 77, 21, 0.45);
  /** Feta positions retained from scattering through serving. */
  export const crumbs = sites(19, 80, 22, 1.9);
  /** Sliced scallion positions carried from the eggs to the finished wedge. */
  export const greens = sites(31, 84, 24, 2.7);
  function sites(n: number, rx: number, ry: number, offset: number) {
    return Array.from({ length: n }, (_, i) => {
      const a = i * 2.39996 + offset,
        r = Math.sqrt((i + 0.5) / n);
      return {
        i,
        x: rx * r * Math.cos(a),
        y: ry * r * Math.sin(a),
        a: Math.sin(a * 1.7) * 55,
      };
    });
  }
</script>

{#snippet bean()}
  <path
    d="M-10 -1 Q-11 -7 -4 -9 Q4 -12 9 -7 Q14 -2 9 2 Q7 4 3 2 Q1 2 0 6 Q-2 10 -7 7 Q-11 5 -10 -1Z"
    fill="#8ebf56"
    stroke="#4b743d"
    stroke-width="1.5"
  />
  <path
    d="M-7 0 Q-6 -6 -1 -6 M0 4 q1 -7 7 -8"
    fill="none"
    stroke="#bad778"
    stroke-width="1.8"
  />
{/snippet}

{#snippet skin(open = 0)}
  <path
    d="M-11 2 C-16 -5 -8 -12 1 -12 C12 -13 17 -8 16 -1 C16 8 6 8 1 7 Q-7 11 -11 2Z"
    fill="#c1c799"
    stroke="#747c59"
    stroke-width="1.6"
  />
  <path
    d="M-10 0 q-2 -6 5 -8 M12 -3 Q12 2 8 3"
    fill="none"
    stroke="#e1dfb8"
    stroke-width="1.5"
  />
  <path
    d="M-10 0 Q-6 {-4 - 5 * open} 2 -7 Q{-2 + 2 * open} {-3 + 10 * open} -10 0Z"
    fill={open > 0 ? "#858c62" : "#91986d"}
    stroke="#848b62"
    stroke-width="1"
  />
{/snippet}

{#snippet crumb(i: number)}
  <g transform="rotate({(i * 31) % 125}) scale(1.13)"
    >{@render garnish(i * 3)}</g
  >
{/snippet}

{#snippet eggs(amount: number, set: number, brown: number)}
  {#if amount > 0}
    <g transform="scale({Math.sqrt(amount)})">
      <path
        d="M-89 1 Q-91 -13 -65 -21 Q-37 -29 -8 -27 Q22 -30 51 -24 Q86 -18 90 -3 Q95 10 69 20 Q47 29 15 27 Q-13 30 -44 25 Q-81 19 -89 5Z"
        fill={`hsl(${44 - 8 * brown} 79% ${58 + 12 * set - 6 * brown}%)`}
        stroke="#ba8a38"
        stroke-width="1.5"
      />
      <path
        d="M-86 7 Q-79 20 -45 25 Q3 36 52 24 Q77 19 86 8"
        stroke="#cf8d3e"
        stroke-width={1 + 3.1 * set}
        fill="none"
      />
      <path
        d="M-72 -7 q8 -7 20 -8 M-16 11 q8 -1 16 -4 M27 -16 q12 -2 24 2"
        fill="none"
        stroke="#ffe49b"
        stroke-width="2.4"
        opacity={1 - set}
      />
      <g fill="#c48a47" stroke="none" opacity={brown}>
        {#each crumbs as s (s)}<ellipse
            cx={s.x + 4}
            cy={s.y - 1}
            rx={2 + (s.i % 4)}
            ry="1.4"
            transform="rotate({s.a / 3} {s.x + 4} {s.y - 1})"
          />{/each}
      </g>
    </g>
  {/if}
{/snippet}

{#snippet round(amount: number, scatter: number, set: number, brown: number)}
  {@render eggs(amount, set, brown)}
  {#each greens as s (s)}
    {#if amount > (s.i + 0.5) / greens.length}
      <g
        transform="translate({s.x * Math.sqrt(amount)} {s.y *
          Math.sqrt(amount)}) rotate({s.a}) scale(.7)">{@render ring(s.i)}</g
      >
    {/if}
  {/each}
  {#each beans as s (s)}
    {@const at = 0.04 + s.i * 0.022}
    {@const f = part(scatter, at, at + 0.24)}
    {#if scatter >= at}
      <g
        transform="translate({mix(-48, s.x, f)} {mix(
          -51,
          s.y,
          f * f,
        )}) rotate({s.a * f}) scale(.84)">{@render bean()}</g
      >
    {/if}
  {/each}
  {#each crumbs as s (s)}
    {@const at = 0.46 + s.i * 0.018}
    {@const f = ease(scatter, at, at + 0.17)}
    {#if scatter >= at}
      <g
        transform="translate({mix(47, s.x, f)} {mix(
          -48,
          s.y,
          f * f,
        )}) rotate({s.a}) scale(.84)">{@render crumb(s.i)}</g
      >
    {/if}
  {/each}
{/snippet}
