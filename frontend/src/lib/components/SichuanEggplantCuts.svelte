<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { board, part, mix, ease } from "./ZucchiniKitchen.svelte";
  let { progress: p }: { progress: number } = $props();
  const id = $props.id();
  const edges = [7, 45, 82, 120, 162],
    columns = [0, 1, 2, 3],
    faces = [1, -1],
    strips = [0, 1],
    intact = [2];
  const trim = $derived(ease(p, 0.089, 0.148));
  const along = $derived(3 * part(p, 0.156, 0.6));
  const opened = $derived(ease(along, 0.67, 0.95));
  const across = $derived(3 * part(p, 0.62, 0.96));
</script>

{@render board()}
<defs>
  <g id="{id}-skin">
    <path
      d="M-6 -4 Q-2 -10 13 -10 Q50 -12 90 -14 Q137 -19 151 -11 Q167 -2 154 9 Q143 17 106 15 Q54 12 13 9 Q-2 9 -6 3Z"
      fill="#78496f"
      stroke="#51374e"
      stroke-width="1.7"
    />
    <path
      d="M10 -6 Q45 -8 91 -11 Q123 -15 142 -11"
      fill="none"
      stroke="#ba8ebb"
      stroke-width="2.8"
    />
    <path
      d="M30 6 Q89 11 124 11"
      fill="none"
      stroke="#5d3958"
      stroke-width="1.8"
    />
    <path
      d="M-15 -8 l4 -4 9 6 8 -3 -3 5 5 4 -8 -.5 2 6 -7 -3 -5 -5Z"
      fill="#738958"
      stroke="#536c45"
      stroke-width="1.4"
    />
  </g>
  <clipPath id="{id}-cap"
    ><rect x="-19" y="-21" width="26" height="42" /></clipPath
  >
  <clipPath id="{id}-body"
    ><rect x="7" y="-21" width="155" height="42" /></clipPath
  >
  {#each faces as s (s)}<clipPath id="{id}-half{s}"
      ><rect x="6.95" y={s === 1 ? -20 : 0} width="156" height="20" /></clipPath
    >{/each}
</defs>
{#if trim === 0}
  <use href="#{id}-skin" transform="translate(74 121)" />
{:else}
  <g
    transform="translate({74 - 8 * trim} {121 - 27 * trim}) rotate({-27 *
      trim})"
    clip-path="url(#{id}-cap)"><use href="#{id}-skin" /></g
  >
  {#if opened === 0}
    <g transform="translate(74 121)" clip-path="url(#{id}-body)"
      ><use href="#{id}-skin" /></g
    >
  {/if}
{/if}
{#if opened > 0}
  {#each faces as s, h (s)}
    {@const quarter = ease(along, 1 + h + 0.67, 1 + h + 0.95)}
    {@const center = 121 - s * 18 * opened}
    {#each quarter > 0 ? strips : intact as r (r)}
      {@const cutY = center + s * ((r ? 3 : -3) * quarter - 2.5)}
      {@const lastY = h === 0 ? (r ? 109 : 94) : r ? 134 : 152}
      {@const hit = 0.08 + (0.59 * (lastY - 79)) / 81}
      {@const done = Math.max(0, Math.min(3, Math.floor(across - hit) + 1))}
      {#each columns as c (c)}
        {#if c <= done}
          {@const separate = ease(
            across,
            Math.min(c, 2) + hit,
            Math.min(c, 2) + hit + 0.16,
          )}
          {@const tile = `${id}-tile${h}-${r}-${c}`}
          <clipPath id={tile}
            ><rect
              x={edges[c]}
              y={r === 1 ? -2.5 : -20}
              width={edges[c < done ? c + 1 : 4] - edges[c]}
              height={r === 0 ? 17.5 : r === 1 ? 22.5 : 40}
            /></clipPath
          >
          <g
            transform="translate({74 +
              (c === 3 ? 5 : -14 + c * 5) * separate} {cutY +
              s * 2.5}) scale(1 {s}) rotate({(((c + h + r) % 3) - 1) *
              3 *
              separate} {edges[c]} 0)"
            clip-path="url(#{tile})"
          >
            <g transform="scale(1 {s})" clip-path="url(#{id}-half{s})"
              ><use href="#{id}-skin" /></g
            >
            <g transform="scale(1 {opened})">
              <path
                d="M7 -8 Q44 -10 87 -12 Q139 -16 153 -8 Q166 0 151 7 Q131 12 92 10 Q44 8 7 8Z"
                fill="#f0e2b4"
                stroke="#81556d"
                stroke-width="2.1"
              />
              <path
                d="M15 -2 Q74 -6 134 -6"
                stroke="#fff0c9"
                stroke-width="2"
                fill="none"
              />
              <path
                d="M29 -1 l3 -.4 m19 -.9 3 -.5 m14 .2 3 -.2 m22 -2 3 -.2 m11 -.2 4 .3 m15 -1 4 .4"
                stroke="#c8ae77"
                stroke-width="1.2"
              />
            </g>
            {#if quarter > 0}<path
                d="M7 -2.5 H158"
                fill="none"
                stroke="#beac80"
                stroke-width="1.5"
                opacity={quarter}
              />{/if}
            {#if c > 0}
              <path
                d={r === 0
                  ? `M${edges[c]} -9 l4.5 6.5 h-4.5Z`
                  : `M${edges[c]} -2.5 l4.5 8 -4.5 1Z`}
                fill="#d9c58f"
                stroke="#b09b70"
                stroke-width=".8"
              />
            {/if}
          </g>
        {/if}
      {/each}
    {/each}
  {/each}
{/if}
{#if p < 0.154}
  {@const down = part(p, 0.024, 0.091) - ease(p, 0.103, 0.15)}
  <g opacity={1 - ease(p, 0.12, 0.154)}
    ><ChefKnife
      transform="translate(81 {88 +
        47 * down}) rotate(-98) scale(.60) translate(48 22)"
    /></g
  >
{:else if p < 0.617}
  {@const n = Math.min(2, Math.floor(along))}
  {@const f = along - n}
  {@const returning = ease(f, 0.77, 1)}
  {@const x = mix(160, 6, part(f, 0.055, 0.67)) + (n < 2 ? 154 * returning : 0)}
  {@const y =
    n === 0
      ? mix(121, 100.5, returning)
      : n === 1
        ? mix(100.5, 141.5, returning)
        : 141.5}
  {@const lifted = 1 - ease(f, 0, 0.055) + ease(f, 0.72, 0.9)}
  {#if f > 0.055 && f < 0.8}<path
      d="M{74 + x} {y} H229"
      fill="none"
      stroke={n ? "#ab956f" : "#51334e"}
      stroke-width="1.2"
      opacity={1 - ease(f, 0.67, 0.8)}
    />{/if}
  <g opacity={ease(p, 0.154, 0.167) - ease(p, 0.591, 0.617)}
    ><ChefKnife
      transform="translate({74 + x} {y -
        24 * lifted}) rotate(-13) scale(.64) translate(48 22)"
    /></g
  >
{:else if p < 0.99}
  {@const n = Math.min(2, Math.floor(across))}
  {@const f = across - n}
  {@const down = part(f, 0.08, 0.67) - ease(f, 0.72, 0.94)}
  <g opacity={ease(p, 0.617, 0.635) - ease(p, 0.96, 0.99)}
    ><ChefKnife
      transform="translate({74 +
        mix(edges[n + 1], edges[Math.min(3, n + 2)], ease(f, 0.8, 1))} {79 +
        81 * down}) rotate(-97) scale(.55) translate(48 22)"
    /></g
  >
{/if}
