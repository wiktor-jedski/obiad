<svelte:options namespace="svg" />

<script lang="ts">
  import OnionPrep from "./OnionPrep.svelte";
  import ChefKnife from "./ChefKnife.svelte";
  import { whole } from "./RatatouilleFood.svelte";
  import { board, part, mix, ease } from "./ZucchiniKitchen.svelte";

  let { progress: p }: { progress: number } = $props();
  const id = $props.id();
  const cloves = [209, 265];
  const cloveScale = 0.72;
  const rows = [-31, -14, -5, 4, 11, 18];
  const cols = [-25, -14, -5, 4, 12, 24];
  const lengthwise = $derived(4 * part(p, 0.4, 0.62));
  const crosswise = $derived(8 * part(p, 0.63, 0.965));
  const peel = $derived(p < 0.385);
  const onion = $derived(peel ? part(p, 0, 0.29) : part(p, 0.39, 0.91));
</script>

<g transform="translate(161 13) scale(.50 .92)">{@render board()}</g>
<g transform="translate(-5 13) scale(.64 .92)">
  {@render board()}
  <!-- The last onion stroke lifts away while the finishing garlic cuts continue. -->
  <clipPath id="{id}-onion-work"
    ><rect
      x="0"
      y={114 * ease(p, 0.91, 0.95)}
      width="320"
      height="200"
    /></clipPath
  >
  <g clip-path="url(#{id}-onion-work)"
    ><OnionPrep action={peel ? "peel" : "dice"} progress={onion} /></g
  >
</g>
<defs>
  <g id="{id}-clove" stroke="#ab8d62">{@render whole("garlic")}</g>
  {#each rows.slice(0, -1) as y, r (y)}
    {#each cols.slice(0, -1) as x, c (x)}
      <clipPath id="{id}-piece{r}-{c}"
        ><rect
          {x}
          {y}
          width={cols[c + 1] - x}
          height={rows[r + 1] - y}
        /></clipPath
      >
    {/each}
  {/each}
</defs>
{#each cloves as x, h (x)}
  {@const skin = part(p, 0.12 + 0.12 * h, 0.28 + 0.12 * h)}
  <g transform="translate({x} 132) scale({cloveScale})">
    {#each rows.slice(0, -1) as y, r (y)}
      {@const pass = h === 0 ? 0.34 : 0.7}
      {@const slit = ease(
        lengthwise,
        Math.min(r, 3) + pass,
        Math.min(r, 3) + pass + 0.18,
      )}
      {#each cols.slice(0, -1) as left, c (left)}
        {@const contact = h * 4 + Math.min(c, 3) + 0.28 + 0.045 * r}
        {@const free = ease(crosswise, contact, contact + 0.3)}
        {@const cx = (left + cols[c + 1]) / 2}
        {@const cy = (y + rows[r + 1]) / 2}
        {@const slitY = (r === 4 ? 2 : -(4 - r) * 2) * slit}
        <!-- The released mince lands in front of the blade rather than retaining a clove-shaped grid. -->
        {@const landedX = -22 + ((r + 3 * c) % 5) * 10 + (c % 2) * 3}
        {@const landedY = 2 + c * 6 + (r % 3) * 2}
        <g
          transform="translate({(landedX - cx) * free} {mix(
            slitY,
            landedY - cy,
            free,
          )}) rotate({(((r * 7 + c * 3) % 11) - 5) * 9 * free} {cx} {cy})"
        >
          <g clip-path="url(#{id}-piece{r}-{c})"><use href="#{id}-clove" /></g>
        </g>
      {/each}
    {/each}
    {#each [-1, 1] as side (side)}
      {@const lift = ease(skin, side < 0 ? 0.02 : 0.28, side < 0 ? 0.65 : 0.92)}
      {#if p < 0.41}
        <g
          transform="translate({side * 14 * lift} {-31 * lift}) rotate({side *
            29 *
            lift}) scale(1 {1 - 0.38 * lift})"
          opacity={1 - ease(p, 0.34, 0.41)}
        >
          <path
            d={side < 0
              ? "M-6 -30 Q-5 -23 -17 -16 Q-32 -2 -17 13 Q-9 19 -5 14 Q-15 0 -7 -12Z"
              : "M-6 -30 Q9 -28 18 -13 Q26 2 17 10 Q7 18 -4 15 Q-16 0 -6 -15Z"}
            fill={side < 0 ? "#c29783" : "#dec2a9"}
            stroke="#aa8573"
            stroke-width="1.3"
          />
          <path
            d={side < 0 ? "M-10 -15 Q-22 -1 -14 10" : "M-2 -23 Q16 -8 12 6"}
            stroke="#f2dec6"
            stroke-width="1.45"
            fill="none"
          />
        </g>
      {/if}
    {/each}
    {#if skin > 0 && skin < 1}<g opacity={Math.sin(Math.PI * skin)}
        ><ChefKnife
          transform="translate({-11 + 16 * skin} {-6 -
            29 * skin}) rotate(-38) scale(.45) translate(48 22)"
        /></g
      >{/if}
  </g>
{/each}
{#if p >= 0.4 && p < 0.627}
  {@const k = Math.min(3, Math.floor(lengthwise))}
  {@const f = lengthwise - k}
  {@const travel = part(f, 0.04, 0.73)}
  <g opacity={ease(f, 0, 0.04) - ease(f, 0.81, 1)}
    ><ChefKnife
      transform="translate({mix(188, 284, travel)} {132 +
        cloveScale * rows[k + 1] -
        17 * ease(f, 0.74, 0.96)}) scale(-.47 .47) translate(48 22)"
    /></g
  >
{:else if p >= 0.63 && p < 0.995}
  {@const k = Math.min(7, Math.floor(crosswise))}
  {@const f = crosswise - k}
  {@const n = Math.min(7, k + 1)}
  {@const at = (k: number) =>
    cloves[Math.floor(k / 4)] + cloveScale * cols[1 + (k % 4)]}
  <g opacity={ease(p, 0.63, 0.64) - ease(p, 0.965, 0.995)}
    ><ChefKnife
      transform="translate({mix(at(k), at(n), ease(f, 0.83, 1))} {91 +
        57 *
          (ease(f, 0.05, 0.5) -
            ease(f, 0.55, 0.83))}) rotate(-102) scale(.51) translate(48 22)"
    /></g
  >
{/if}
