<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { chunk, pepperInterior, tomato } from "./RatatouilleFood.svelte";
  import { part, ease, mix } from "./ZucchiniKitchen.svelte";
  let {
    kind,
    progress: p,
    red = false,
    peeled = false,
    knife = true,
    drawCuts = false,
  }: {
    kind: "pepper" | "tomato";
    progress: number;
    red?: boolean;
    peeled?: boolean;
    knife?: boolean;
    drawCuts?: boolean;
  } = $props();
  const id = $props.id();
  const rows = [0, 1, 2],
    cols = [0, 1, 2, 3];
  const xs = [-45, -20, 0, 20, 45],
    ys = [-34, -8, 8, 34];
  const horizontal = $derived(part(p, 0.02, 0.4) * 2);
  const vertical = $derived(part(p, 0.44, 0.96) * 3);
  const cross = $derived(p >= 0.42);
  const clock = $derived(cross ? vertical : horizontal);
  const last = $derived(cross ? 2 : 1);
  const n = $derived(Math.min(last, Math.floor(clock)));
  const phase = $derived(clock - n);
  const down = $derived(ease(phase, 0.03, 0.5) - ease(phase, 0.57, 0.79));
</script>

<defs
  ><g id="{id}-whole">
    {#if kind === "pepper"}<g transform="scale(.78)"
        >{@render pepperInterior(id, red ? 1 : 0, 1)}</g
      >
    {:else}<g transform="scale(1.38 1.16)">{@render tomato(+peeled)}</g>{/if}
  </g></defs
>
{#each rows as row (row)}
  {@const strip = ease(
    horizontal,
    Math.min(row, 1) + 0.5,
    Math.min(row, 1) + 0.9,
  )}
  {#each cols as col (col)}
    {@const cut = Math.min(col, 2)}
    {@const release = drawCuts ? 0.08 + (0.52 * (ys[row + 1] + 35)) / 70 : 0.5}
    {@const fall = ease(
      vertical,
      cut + release,
      cut + (drawCuts ? release + 0.27 : 0.95),
    )}
    {@const x = xs[col]}
    {@const y = ys[row]}
    {@const dx = xs[col + 1] - x}
    {@const dy = ys[row + 1] - y}
    <clipPath id="{id}-cell-{row}-{col}"
      ><rect {x} {y} width={dx} height={dy} /></clipPath
    >
    <g
      transform="translate({(col - 1.5) * 5 * fall} {(row - 1) *
        3 *
        (drawCuts
          ? ease(
              horizontal,
              Math.min(row, 1) + 0.08 + (0.52 * (xs[col + 1] + 45)) / 90,
              Math.min(row, 1) + 0.3 + (0.52 * (xs[col + 1] + 45)) / 90,
            )
          : strip) +
        (row - 1) * 4 * fall})"
    >
      {#if vertical < cut + release}
        <g clip-path="url(#{id}-cell-{row}-{col})"><use href="#{id}-whole" /></g
        >
      {:else}
        <g
          transform="translate({x + dx / 2} {y + dy / 2}) rotate({(row - col) *
            7 *
            fall}) scale({kind === 'pepper' ? 0.97 : 1.04})"
          >{@render chunk(kind, red ? 1 : 0)}</g
        >
      {/if}
    </g>
  {/each}
{/each}
{#if knife && p < 0.99}
  {@const at = (cross ? xs : ys)[n + 1]}
  {@const next = (cross ? xs : ys)[Math.min(last, n + 1) + 1]}
  {@const v = mix(at, next, ease(phase, 0.81, 1))}
  {#if drawCuts}
    {@const draw = part(phase, 0.08, 0.6) - ease(phase, 0.75, 1)}
    {@const lift =
      12 *
      (1 -
        ease(phase, 0, 0.08) +
        ease(phase, 0.62, 0.75) -
        ease(phase, 0.94, 1))}
    <ChefKnife
      transform="{cross
        ? `translate(${v + lift} ${-35 + 70 * draw}) rotate(90)`
        : `translate(${-45 + 90 * draw} ${v - lift})`} scale(.8) skewY(-16) translate(-22 4)"
    />
  {:else}
    <ChefKnife
      transform={cross
        ? `translate(${v + 1} ${-24 + 23 * down}) rotate(-89) scale(.8)`
        : `translate(7 ${v - 22 + 22 * down}) scale(1.26 .95)`}
    />
  {/if}
{/if}
