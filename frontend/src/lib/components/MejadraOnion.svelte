<svelte:options namespace="svg" />

<script module lang="ts">
  /** Peeled onion half resting on its flat face, from x=0 to x=74. */
  export { half as onionHalf };
</script>

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { board, part, ease } from "./ZucchiniKitchen.svelte";
  let { progress }: { progress: number } = $props();
  const id = $props.id();
  const halves = [76, 182];
  const bounds = [-20, 1, 10, 19, 28, 37, 46, 55, 80];
  const cuts = bounds.length - 2;
  const time = $derived(part(progress, 0.05, 0.92) * 2 * cuts);
  const n = $derived(Math.min(2 * cuts - 1, Math.floor(time)));
  const phase = $derived(time - n);
  const finished = $derived(Math.min(2 * cuts, Math.floor(time + 0.32)));
  const draw = $derived(ease(phase, 0.08, 0.68) * (1 - ease(phase, 0.76, 1)));
  const lift = $derived(1 - ease(phase, 0, 0.14) + ease(phase, 0.68, 0.77));
  function blade(c: number) {
    return halves[Math.floor(c / cuts)] + bounds[1 + (c % cuts)];
  }
  const x = $derived(
    blade(n) +
      (blade(Math.min(n + 1, 2 * cuts - 1)) - blade(n)) * ease(phase, 0.85, 1),
  );
</script>

{#snippet half()}
  <path
    d="M0 0 Q1 -23 19 -38 Q29 -46 37 -48 Q48 -43 60 -34 Q74 -20 74 -1 Q50 8 0 0Z"
    fill="#dfc49a"
  />
  <path
    d="M2 -2 Q4 -26 22 -37 Q30 -42 37 -44 Q67 -33 71 -2 Q42 4 2 -2Z"
    fill="#fff1cf"
    stroke="#b6a075"
    stroke-width="1.3"
  />
  <path
    d="M8 -2 Q12 -29 34 -41 M17 0 Q20 -25 36 -39 M28 0 Q29 -24 37 -37 M41 0 Q46 -27 39 -38 M54 -1 Q58 -24 42 -37 M64 -2 Q63 -22 48 -32"
    fill="none"
    stroke="#ceb88b"
    stroke-width="1.7"
  />
{/snippet}

{@render board()}
{#each halves as left, h (left)}
  {@const count = Math.max(0, Math.min(cuts, finished - h * cuts))}
  <g transform="translate({left} 137)">
    {#if count < cuts}
      {@const edge = bounds[count]}
      <clipPath id={`${id}-rest-${h}`}
        ><path d="M{edge - 2.4} 8 l19.2 -64 H100 V8Z" /></clipPath
      >
      <g clip-path={`url(#${id}-rest-${h})`}>{@render half()}</g>
    {/if}
    {#each bounds.slice(1) as right, i (right)}
      {#if i < count || count === cuts}
        {@const released = ease(
          time,
          h * cuts + Math.min(i, cuts - 1) + 0.68,
          h * cuts + Math.min(i, cuts - 1) + 0.91,
        )}
        {@const a = bounds[i]}
        <clipPath id={`${id}-${h}-${i}`}
          ><path
            d="M{a - 2.4} 8 l19.2 -64 H{right + 16.8} l-19.2 64Z"
          /></clipPath
        >
        <g
          transform="translate({(i === cuts ? 4 : -14 + i) * released} {(4 +
            (i % 3)) *
            released}) rotate({(i === cuts ? 5 : -9) * released} {right} 0)"
        >
          <g clip-path={`url(#${id}-${h}-${i})`}>{@render half()}</g>
        </g>
      {/if}
    {/each}
  </g>
{/each}
<ChefKnife
  transform="translate({x + 13.2 * (1 - draw)} {93 +
    44 * draw -
    10 * lift -
    14 *
      ease(progress, 0.94, 1)}) matrix(-.22 .73 .58 .34 0 0) translate(-24 0)"
/>
