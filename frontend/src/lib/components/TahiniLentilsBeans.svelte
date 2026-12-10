<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { board, mix, ease, part } from "./ZucchiniKitchen.svelte";
  import { pod, tip } from "./LiegeoiseSaladFood.svelte";

  let {
    progress,
    compactLayout = false,
  }: { progress: number; compactLayout?: boolean } = $props();
  const id = $props.id();
  const rows = $derived(
    compactLayout ? [102, 114, 126, 138, 150] : [96, 111, 126, 141, 156],
  );
  const bands = [-56, -38, -2, 33, 47];
  const cuts = [-38, 33, -2];
  const clock = $derived(3 * part(progress, 0.035, 0.945));
  const cut = $derived(Math.min(2, Math.floor(clock)));
  const f = $derived(clock - cut);
  const width = $derived(compactLayout ? 1.36 : 1.65);
  // The pointed end curves upwards: the blade clears that boundary earlier than the heel.
  const raisedY = 84,
    travel = 80;
  const hit = (row: number, pass: number) =>
    0.08 + (0.55 * (row + [2, -8, 3][pass] - raisedY)) / travel;
</script>

{@render board()}
<defs>
  <g id="{id}-pod">{@render pod()}{@render tip()}</g>
  {#each bands.slice(0, -1) as left, i (left)}
    <clipPath id="{id}-band{i}"
      ><rect
        x={left}
        y="-22"
        width={bands[i + 1] - left}
        height="34"
      /></clipPath
    >
  {/each}
</defs>
{#each rows as row, i (row)}
  {@const stem = ease(clock, hit(row, 0), hit(row, 0) + 0.2)}
  {@const point = ease(clock, 1 + hit(row, 1), 1.2 + hit(row, 1))}
  {@const half = ease(clock, 2 + hit(row, 2), 2.2 + hit(row, 2))}
  <g transform="translate(162 {row}) scale({width} .93)">
    <g
      transform="translate({-21 * stem} {(-2 + (i % 3)) * stem}) rotate({-8 *
        stem} -42 0)"><use href="#{id}-pod" clip-path="url(#{id}-band0)" /></g
    >
    <g
      transform="translate({-5.8 * half} {1.5 * half}) rotate({-3 *
        half} -20 0)"><use href="#{id}-pod" clip-path="url(#{id}-band1)" /></g
    >
    <g
      transform="translate({6.7 * half} {-1.3 * half}) rotate({3 * half} 12 -3)"
      ><use href="#{id}-pod" clip-path="url(#{id}-band2)" /></g
    >
    <g
      transform="translate({21 * point} {-3 * point}) rotate({14 *
        point} 39 -12)"><use href="#{id}-pod" clip-path="url(#{id}-band3)" /></g
    >
  </g>
{/each}
{#if progress < 0.99}
  {@const x =
    162 + width * mix(cuts[cut], cuts[Math.min(2, cut + 1)], ease(f, 0.85, 1))}
  {@const y = raisedY + travel * (part(f, 0.08, 0.63) - ease(f, 0.67, 0.85))}
  <g opacity={1 - ease(progress, 0.945, 0.99)}
    ><ChefKnife
      transform="translate({x} {y}) rotate(-104) scale(.60) translate(48 22)"
    /></g
  >
{/if}
