<svelte:options namespace="svg" />

<script lang="ts">
  import type { Snippet } from "svelte";
  import ChefKnife from "./ChefKnife.svelte";
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";

  // Food fills local x=-40..40; its center stays fixed as successive left sections are removed.
  let {
    progress,
    whole,
    section,
    count = 8,
    knife = true,
    drawKnife,
  }: {
    progress: number;
    whole: Snippet;
    section: Snippet<[number]>;
    count?: number;
    knife?: boolean;
    drawKnife?: Snippet<[number, number]>;
  } = $props();
  const id = $props.id();
  const cuts = $derived(
    Array.from({ length: count }, (_, i) => -40 + (80 * (i + 1)) / (count + 1)),
  );
  const t = $derived(part(progress, 0.035, 0.94) * count);
  const index = $derived(Math.min(count - 1, Math.floor(t)));
  const phase = $derived(t - index);
  const releaseAt = $derived(drawKnife ? 0.55 : 0.49);
  const done = $derived(Math.min(count, Math.floor(t + 1 - releaseAt)));
  const positions = $derived([...cuts, 40]);
  const edge = $derived(done ? cuts[done - 1] : -43);
  const bladeX = $derived(
    mix(
      cuts[index],
      cuts[Math.min(index + 1, count - 1)],
      ease(phase, 0.78, 1),
    ),
  );
</script>

<defs
  ><clipPath {id}
    ><rect x={edge} y="-50" width={45 - edge} height="92" /></clipPath
  ></defs
>
{#if done < count}<g clip-path={`url(#${id})`}>{@render whole()}</g>{/if}
{#each positions as right, i (right)}
  {#if i < done || (i === count && done === count)}
    {@const cut = Math.min(i, count - 1)}
    {@const release = ease(t, cut + releaseAt, cut + 0.84)}
    {@const dx =
      i === count
        ? 3 * release
        : -(release + (drawKnife ? 0 : Math.max(0, done - cut - 1))) * 3.1}
    {@const size = 0.52 + 0.48 * Math.sin((Math.PI * (i + 0.5)) / (count + 1))}
    <g
      transform="translate({right - 40 / (count + 1) + dx} {5 *
        release}) rotate({-17 * release}) scale({(0.22 + 0.65 * release) *
        size} {size})">{@render section(i)}</g
    >
  {/if}
{/each}
{#if drawKnife && progress < 1}
  <g opacity={1 - ease(progress, 0.94, 1)}>{@render drawKnife(bladeX, phase)}</g
  >
{:else if knife && progress < 1}
  {@const down = ease(phase, 0.04, 0.49) - ease(phase, 0.56, 0.81)}
  <g opacity={1 - ease(progress, 0.94, 1)}
    ><ChefKnife
      transform={`translate(${bladeX + 4} ${-20 + 27 * down - 25 * ease(progress, 0.94, 1)}) rotate(-98) scale(.71)`}
    /></g
  >
{/if}
