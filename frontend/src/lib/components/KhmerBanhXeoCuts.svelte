<svelte:options namespace="svg" />

<script module lang="ts">
  import { board, part, mix, ease } from "./ZucchiniKitchen.svelte";
  import { onionHalf } from "./MejadraOnion.svelte";
  import ChefKnife from "./ChefKnife.svelte";
  /** The long lean-and-fat cross section of a thin belly slice, raw to lightly browned. */
  export { porkBelly };
</script>

<script lang="ts">
  let { onion, progress: t }: { onion: boolean; progress: number } = $props();
  const id = $props.id();
  const bounds = [-2, 7, 15, 23, 31, 39, 47, 55, 63, 76];
  const slices = [0, 1, 2, 3, 4, 5, 6, 7, 8];
  const time = $derived(
    (onion ? part(t, 0.28, 0.96) : part(t, 0.025, 0.94)) * 8,
  );
  const n = $derived(Math.min(7, Math.floor(time)));
  const local = $derived(time - n);
  const cut = $derived(Math.min(8, n + Number(local >= 0.56)));
  const down = $derived(ease(local, 0.12, 0.56) - ease(local, 0.6, 0.83));
  const travel = $derived(ease(local, 0.81, 1));
</script>

{#snippet porkBelly(cooked = 0)}
  <path
    d="M-48 -2 Q-32 -6 -16 -3 T14 -3 Q33 -6 49 -2 L50 4 Q34 10 18 7 T-13 8 Q-31 10 -49 5Z"
    fill={`hsl(${9 + 13 * cooked} ${54 - 13 * cooked}% ${69 - 21 * cooked}%)`}
    stroke={cooked > 0.65 ? "#865430" : "#9a6050"}
    stroke-width="1.6"
  />
  <path
    d="M-47 -1 Q-30 -4 -16 -1 T14 -1 Q32 -4 47 -1 Q33 1 17 2 T-13 2 Q-31 1 -47 2Z"
    fill={cooked > 0.6 ? "#dfb17e" : "#f6dfc9"}
    stroke="none"
  />
  <path
    d="M-42 5 q14 2 24 0 t19 0 M14 5 q9 0 15 -1"
    fill="none"
    stroke={cooked > 0.6 ? "#e2ba8b" : "#efd1ba"}
    stroke-width="1.5"
  />
  <path
    d="M-48 5 Q-31 10 -11 8 T17 7 Q34 10 50 4"
    fill="none"
    stroke="#9f6032"
    stroke-width="1.8"
    opacity={cooked}
  />
{/snippet}

<g
  stroke="#41382d"
  stroke-width="2"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {@render board()}
  {#if onion}
    {@const peeled = ease(t, 0.025, 0.26)}
    <g transform="translate(128 136)">
      {#if cut < 8}
        <clipPath id="{id}-remaining"
          ><rect x={bounds[cut]} y="-55" width="84" height="65" /></clipPath
        >
        <g clip-path="url(#{id}-remaining)">{@render onionHalf()}</g>
      {/if}
      {#each slices as i (i)}
        {#if i < cut || cut === 8}
          {@const pull = ease(
            time,
            Math.min(i, 7) + 0.56,
            Math.min(i, 7) + 0.91,
          )}
          <clipPath id="{id}-onion-{i}"
            ><rect
              x={bounds[i]}
              y="-54"
              width={bounds[i + 1] - bounds[i]}
              height="63"
            /></clipPath
          >
          <g
            transform="translate({(i === 8 ? 5 : -30 + i * 2.7) * pull} {(3 +
              (i % 2) * 2) *
              pull}) rotate({(i === 8 ? 5 : -8) * pull} {bounds[i]} 0)"
            ><g clip-path="url(#{id}-onion-{i})">{@render onionHalf()}</g></g
          >
        {/if}
      {/each}
      <g
        transform="translate({-55 * peeled} {7 * peeled -
          23 * Math.sin(Math.PI * peeled)}) rotate({-72 * peeled} 0 0)"
        opacity={1 - 0.3 * peeled}
      >
        <path
          d="M0 -1 Q1 -25 22 -41 L34 -49 l6 2 6 7 Q55 -36 59 -29 Q36 -43 26 -33 Q9 -21 5 0Z"
          fill="#bb8143"
          stroke="#956333"
          stroke-width="1.6"
        />
        <path d="M5 -6 Q10 -27 33 -43" fill="none" stroke="#d5a467" />
      </g>
    </g>
    {#if t >= 0.25}
      {@const edge = mix(bounds[n + 1], bounds[Math.min(n + 2, 8)], travel)}
      <ChefKnife
        transform="translate({128 + edge} {136 -
          43 * (1 - down) -
          24 * ease(t, 0.96, 1)}) rotate(-89) scale(.8) translate(48 22)"
      />
    {/if}
  {:else}
    <g transform="translate(117 134)">
      {#if cut < 8}
        <clipPath id="{id}-slab"
          ><rect
            x="-54"
            y="-49"
            width="124"
            height={49 - cut * 4.65}
          /></clipPath
        >
        <g clip-path="url(#{id}-slab)">
          <path
            d="M-48 0 L-36 -41 Q-17 -46 0 -43 T34 -44 Q48 -46 60 -42 L49 0 Q33 6 11 2 T-22 3Z"
            fill="#dda08a"
            stroke="#955f50"
            stroke-width="1.6"
          />
          <path
            d="M-39 -33 q17 -5 33 -2 t27 -1 q17 -3 32 -1 M-42 -24 q19 -4 38 -2 t37 -1 M-45 -12 q18 -4 36 -1 t33 -.5 q14 -3 27 -2"
            fill="none"
            stroke="#efd4b8"
            stroke-width="2.5"
          />
        </g>
        <g transform="translate({cut * 1.35} {-cut * 4.65})"
          >{@render porkBelly()}</g
        >
      {/if}
      {#each slices as i (i)}
        {#if i < cut || cut === 8}
          {@const release = ease(
            time,
            Math.min(i, 7) + 0.56,
            Math.min(i, 7) + 0.98,
          )}
          <g
            transform="translate({i * 1.35 + (72 + i * 3) * release} {-i *
              4.65 +
              (11 + i * 0.5) * release}) rotate({(-9 + i) * release})"
            >{@render porkBelly()}</g
          >
        {/if}
      {/each}
    </g>
    <ChefKnife
      transform="translate({123 + (n + travel) * 1.35} {130 -
        (n + travel) * 4.65 -
        40 * (1 - down) -
        26 * ease(t, 0.94, 1)}) rotate(-9) scale(1.2)"
    />
  {/if}
</g>
