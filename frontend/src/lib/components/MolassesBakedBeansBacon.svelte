<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { board, part, ease, mix } from "./ZucchiniKitchen.svelte";
  let { progress }: { progress: number } = $props();
  const rows = [0, 1, 2],
    columns = [0, 1, 2, 3, 4, 5];
  const x = 106,
    y = 98,
    width = 18,
    depth = 12,
    slant = 3.6;
  const clock = $derived(7 * part(progress, 0.02, 0.92));
  const pass = $derived(Math.min(6, Math.floor(clock)));
  const stroke = $derived(clock - pass);
  const along = $derived(part(stroke, 0.23, 0.73));
  const separated = $derived(Math.min(2, pass + Number(stroke >= 0.73)));
  const move = $derived(ease(stroke, 0, 0.21));
  const lift = $derived(
    16 * (1 - ease(stroke, 0.08, 0.23) + ease(stroke, 0.75, 0.94)),
  );

  // Trace the actual seam with the tip, including the gaps between the three strips.
  function tip(cut: number, t: number) {
    if (cut < 2)
      return [
        x + 6 * width * (1 - t) - slant * (cut + 1),
        y + depth * (cut + 1),
      ];
    const stage = Math.min(4, Math.floor(t * 5)),
      f = t * 5 - stage;
    const row = Math.floor(stage / 2),
      traversed = row + (stage % 2 ? 1 : f);
    const gap = stage % 2 ? mix(row * 8, (row + 1) * 8, f) : row * 8;
    return [
      x + width * (cut - 1) - slant * traversed,
      y - 16 + gap + depth * traversed,
    ];
  }
  const end = $derived(tip(Math.max(0, pass - 1), pass ? 1 : 0));
  const here = $derived(tip(pass, along));
  const park = $derived(ease(progress, 0.92, 0.99));
</script>

{#snippet piece(px: number, py: number, w: number, layers: number)}
  {@const dx = slant * layers}{@const dy = depth * layers}
  <g transform="translate({px} {py})" stroke="#79493c" stroke-width="1.5">
    <path d="M0 0h{w}l{-dx} {dy}h{-w}Z" fill="#d88879" />
    <path d="M{-dx} {dy}h{w}v7h{-w}Z" fill="#bc6e65" />
    <path d="M{w} 0v7l{-dx} {dy}v-7Z" fill="#a25a50" />
    <path
      d="M{1 - dx} {dy + 3.4}h{w - 2}"
      stroke="#eed1ad"
      stroke-width="2.5"
    />
    {#each rows.slice(0, layers) as layer (layer)}
      <path
        d="M{-slant * layer} {depth * layer + 4}q{w * 0.25} 2 {w * 0.48} 0t{w *
          0.49} .5"
        stroke="#f5c9ab"
        stroke-width="2.5"
        fill="none"
      />
    {/each}
  </g>
{/snippet}

{@render board()}
{#each rows as row (row)}
  {#if row <= separated}
    {@const px = x - row * slant}
    {@const py =
      y +
      row * depth -
      (row === 0 ? 8 * ease(clock, 0.73, 0.94) : 0) -
      (row < 2 ? 8 * ease(clock, 1.73, 1.94) : 0)}
    {@const contact = 0.23 + 0.1 * (2 * row + 1)}
    {@const cross = pass < 2 ? 0 : pass - 2 + Number(stroke >= contact)}
    {#each columns as col (col)}
      {#if col < cross}
        {@const gap =
          4 *
          (cross -
            col -
            1 +
            ease(clock, 1 + cross + contact, 1 + cross + contact + 0.17))}
        {@render piece(px + col * width - gap, py, width, 1)}
      {:else if col === cross}
        {@render piece(
          px + col * width,
          py,
          (6 - col) * width,
          row === separated ? 3 - row : 1,
        )}
      {/if}
    {/each}
  {/if}
{/each}
<ChefKnife
  transform="translate({mix(mix(end[0], here[0], move), 223, park)} {mix(
    mix(end[1], here[1], move) - lift,
    95,
    park,
  )}) rotate({mix(pass <= 2 ? -14 : -52, pass < 2 ? -14 : -52, move) +
    32 * park}) scale(.61) translate(48 22)"
/>
