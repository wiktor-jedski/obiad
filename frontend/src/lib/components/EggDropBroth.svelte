<svelte:options namespace="svg" />

<script module lang="ts">
  import { mushroom } from "./ButtonMushroomSlices.svelte";
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { bowl } from "./KitchenWok.svelte";

  /** The broth surface at (0,0); incoming pods and mushroom slices land at their resting sites. */
  export { broth, tippedBowl, vegetables, ribbons, peaPod };
  const sites = [
    [-48, -5, -11],
    [-25, -9, 16],
    [6, -8, 12],
    [39, -5, -18],
    [-16, 4, -12],
    [21, 5, 7],
    [-52, 4, 13],
    [54, 2, -11],
  ];
  const wisps = [
    [-41, -1, 6],
    [-4, -7, -8],
    [27, -5, 9],
    [-21, 4, 3],
    [8, 6, -3],
    [47, 2, 12],
  ];
  const bubbles = [
    [-58, -1],
    [-29, 7],
    [20, -8],
    [54, 4],
    [12, 6],
    [-34, -7],
    [39, -2],
    [-8, 2],
  ];
</script>

{#snippet peaPod()}
  <path
    d="M-16 4 Q-14 -7 -1 -7 Q8 -7 17 -10 Q13 1 4 5 Q-8 9 -16 4Z"
    fill="#8eb051"
    stroke="#627d3f"
    stroke-width="1.5"
  />
  <path
    d="M-14 3 Q-5 4 4 0 T15 -7"
    fill="none"
    stroke="#597c3c"
    stroke-width="1.2"
  />
  <path
    d="M-9 0 q1 -3 4 -3 M-1 -2 q1 -3 4 -3 M7 -4 l3 -2"
    fill="none"
    stroke="#c2d684"
    stroke-width="1.4"
  />
{/snippet}

{#snippet broth(t: number, heat: number, thick: number)}
  <ellipse
    rx="86"
    ry="19.4"
    fill="#cda358"
    stroke="#9b763d"
    stroke-width="1.3"
  />
  <ellipse rx="84" ry="17.8" fill="#e2b96b" opacity={thick} stroke="none" />
  <path
    d="M-69 -3 Q-57 -10 -40 -10 M-37 12 Q-20 15 -7 13 M42 9 q15 -2 23 -6"
    stroke="#f8d994"
    stroke-width={1.2 + thick}
    fill="none"
  />
  {#each bubbles as [x, y], i (x)}
    {@const b = (t * 2.7 + i * 0.27) % 1}
    <g
      opacity={heat * (0.35 + 0.65 * Math.sin(Math.PI * b))}
      stroke="#f4db94"
      stroke-width="1.5"
      fill="none"
    >
      <ellipse cx={x} cy={y} rx={2 + b * 3.1} ry={1 + b * 1.25} />
      <path d="M{x - 2} {y} q.4 -4 3 -3" />
    </g>
  {/each}
{/snippet}

{#snippet vegetables(added: number, stir = 0)}
  {#each sites as [x, y, angle], i (x)}
    {@const fall = ease(added, 0.12 + i * 0.064, 0.33 + i * 0.064)}
    {@const dx = mix(52 + ((i % 4) - 1.5) * 9, x, fall)}
    {@const dy =
      mix(-65 - Math.floor(i / 4) * 4, y, fall) - 7 * Math.sin(Math.PI * fall)}
    <g
      transform="translate({dx + stir * (i % 2 ? 3 : -4)} {dy +
        stir * (i % 2 ? 1 : -1)}) rotate({angle * fall}) scale({i % 2
        ? 0.72
        : 0.85})"
    >
      {#if i % 2}{@render mushroom()}{:else}{@render peaPod()}{/if}
    </g>
  {/each}
{/snippet}

{#snippet ribbons(amount: number, stirred: number, drift = 0)}
  {#each wisps as [x, y, angle], i (x)}
    {@const set = ease(amount, i * 0.12, 0.33 + i * 0.12)}
    {#if set > 0}
      <g
        transform="translate({mix(9, x, stirred * 0.85 + 0.15) +
          drift * 4} {mix(-1, y, stirred * 0.8 + 0.2) +
          drift * 1.3}) rotate({angle + drift * 4})"
        opacity={set}
      >
        <path
          d="M-18 1 Q-12 -4 -6 -2 T5 -1 Q10 -4 17 -3 Q12 0 7 1 Q3 5 -4 2 Q-13 -2 -18 1Z"
          fill="#fbe3a0"
          stroke="#d7b363"
          stroke-width=".9"
        />
        <path
          d="M-8 -1 q5 4 9 2"
          fill="none"
          stroke="#fff0c1"
          stroke-width="1.3"
        />
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet tippedBowl(
  t: number,
  x: number,
  y: number,
  toX: number,
  toY: number,
  liquid: string,
  remaining = 0,
)}
  {@const tilt = ease(t, 0.06, 0.22) - ease(t, 0.76, 0.93)}
  {@const off = ease(t, 0.85, 1)}
  {@const rotation = (-35 * tilt * Math.PI) / 180}
  {@const lipX = x - 30 * Math.cos(rotation)}
  {@const lipY = y - 30 * Math.sin(rotation)}
  {@const flow = part(t, 0.2, 0.29) - part(t, 0.7, 0.76)}
  {#if flow > 0}
    <path
      d="M{lipX} {lipY} Q{lipX - 4} {lipY + 10} {toX} {mix(lipY, toY, flow)}"
      stroke={liquid}
      stroke-width={liquid === "#edbc4f" ? 3.1 : 4.3}
      fill="none"
    />
  {/if}
  <g
    transform="translate({x + 32 * off} {y - 24 * off}) rotate({(rotation *
      180) /
      Math.PI})"
    opacity={1 - off}
  >
    {@render bowl(liquid, 1 - (1 - remaining) * ease(t, 0.2, 0.74))}
  </g>
{/snippet}
