<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { board, part, mix, ease } from "./ZucchiniKitchen.svelte";
  let { progress }: { progress: number } = $props();
  const width = 18,
    rowHeight = 11,
    rows = [0, 1, 2],
    columns = [0, 1, 2, 3, 4, 5];
  const cuts = [
    { x: 154, y: 108, angle: -3 },
    { x: 149, y: 123, angle: -3 },
    ...columns
      .slice(0, -1)
      .map((column) => ({
        x: 94 + (column + 1) * width - 9,
        y: 113,
        angle: -59,
      })),
  ];
  let clock = $derived(part(progress, 0.025, 0.93) * cuts.length);
  let pass = $derived(Math.min(6, Math.floor(clock)));
  let stroke = $derived(clock - pass);
  // The slicing edge reaches the board before either face is allowed to separate.
  let finished = $derived(pass + (stroke >= 0.58 ? 1 : 0));
  let splits = $derived(Math.min(2, finished));
  let cross = $derived(Math.max(0, finished - 2));
  let current = $derived(cuts[pass]);
  let prev = $derived(cuts[Math.max(0, pass - 1)]);
  let travel = $derived(ease(stroke, 0, 0.24));
  let angle = $derived(mix(prev.angle, current.angle, travel));
  let height = $derived(
    (32 + 0.35 * angle) * (1 - ease(stroke, 0.25, 0.58) + ease(stroke, 0.66, 0.97)),
  );
</script>

{#snippet block(x: number, y: number, w: number, depth: number)}
  {@const slant = depth * 4.5}
  {@const front = depth * rowHeight}
  <g transform="translate({x} {y})" stroke="#79493c" stroke-width="1.5">
    <path d="M0 0h{w}l{-slant} {front}h{-w}Z" fill="#d88879" />
    <path d="M{-slant} {front}h{w}v12h{-w}Z" fill="#bc6e65" />
    <path d="M{w} 0v12l{-slant} {front}v-12Z" fill="#a25a50" />
    <path
      d="M{2 - slant} {front + 5} q{w * 0.17} -2 {w * 0.38} 0 t{w * 0.59 - 2} 0"
      fill="none"
      stroke="#eed1ad"
      stroke-width="3.5"
    />
    {#each Array(depth) as _, row (row)}
      <path
        d="M{1 - row * 4.5} {row * rowHeight + 3} q{w * 0.23} 3 {w *
          0.44} 0 t{w * 0.53 - 1} .5"
        stroke="#f2c5a6"
        stroke-width="2.3"
        fill="none"
      />
    {/each}
  </g>
{/snippet}

{@render board()}
{#each rows as row (row)}
  {#if row <= splits}
    {@const depth = row === splits ? 3 - row : 1}
    {@const x = 94 - row * 4.5}
    {@const y = 95 + row * rowHeight + Math.min(row, splits) * 4}
    {#each columns as col (col)}
      {#if col < cross || cross === 5}
        {@const gap = (Math.min(5, cross) - col) * 3.2}
        {@render block(x + col * width - gap, y + 0.6 * col, width, 1)}
      {/if}
    {/each}
    {#if cross < 5}
      {@render block(x + cross * width, y, (6 - cross) * width, depth)}
    {/if}
  {/if}
{/each}
<ChefKnife
  transform="translate({mix(prev.x, current.x, travel) +
    (pass < 2 ? 10 * ease(stroke, 0.24, 0.58) : 0)} {mix(
    prev.y,
    current.y,
    travel,
  ) - height}) rotate({angle}) scale(1.05)"
/>
