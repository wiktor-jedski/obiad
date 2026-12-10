<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import OnionPrep, { peeledOnion } from "./OnionPrep.svelte";
  import { onionHalf } from "./MejadraOnion.svelte";
  import { board, part, mix, ease } from "./ZucchiniKitchen.svelte";
  import { crescent } from "./BakedWhiteSausageWithOnionAndApplesFood.svelte";
  let { progress: p }: { progress: number } = $props();
  const id = $props.id();
  const stations = [0, 1, 2],
    halves = [0, 1],
    edges = [-4, 10, 26, 43, 59, 80];
  const pieces = [0, 1, 2, 3, 4];
  // Give the first onion a full demonstration before repeating the same cuts.
  const clock = $derived(
    part(p, 0.02, 0.46) + part(p, 0.46, 0.7) + part(p, 0.7, 0.94),
  );
  const active = $derived(Math.min(2, Math.floor(clock)));
  const left = (n: number) => 52 + 76 * n;
  const middle = (i: number) => 0.43 * (edges[i] + edges[i + 1]);
  function settledX(n: number, i: number) {
    return left(n) + middle(i) - 1.5 * (4 - i);
  }
</script>

{#snippet waitingOnion(x: number, y: number, size: number)}
  <g transform="translate({x} {y}) scale({size}) translate(-148 -115)">
    <path
      d="M109 131 C105 115 114 101 129 94 Q141 87 143 78 L148 82 L152 77 Q152 88 165 94 C186 104 191 124 181 137 Q171 147 151 146 Q120 149 109 131Z"
      fill="#c88a50"
    />
    <path
      d="M143 91 Q119 121 132 143 M150 89 Q138 123 146 145 M156 93 Q174 119 163 141"
      fill="none"
      stroke="#996339"
    />
  </g>
{/snippet}

{#snippet slice(i: number)}
  <g
    transform="rotate({(i - 2) * 4}) scale({0.78 +
      0.22 * Math.sin((Math.PI * (i + 0.5)) / 5)})">{@render crescent()}</g
  >
{/snippet}

{#snippet station(n: number, t: number)}
  {@const peel = part(t, 0.02, 0.28)}
  {@const split = ease(t, 0.374, 0.47)}
  {@const face = ease(split, 0.28, 1)}
  {@const time = part(t, 0.48, 0.89) * 8}
  {@const k = Math.min(7, Math.floor(time))}
  {@const f = time - k}
  {@const draw = ease(f, 0.04, 0.62) * (1 - ease(f, 0.75, 1))}
  {@const lift = 1 - ease(f, 0, 0.08) + ease(f, 0.62, 0.75)}
  {@const completed = Math.floor(time + 0.38)}
  {#if t < 0.307}
    <OnionPrep action="peel" progress={peel} />
  {/if}
  {#if t > 0.28}
    <g opacity={ease(t, 0.28, 0.307)}>
      {@render board()}
      {#each halves as h (h)}
        {@const y = h ? 149 : 105}
        {@const done = Math.max(0, Math.min(4, completed - h * 4))}
        {#if face < 1}
          <clipPath id="{id}-bulb-{n}-{h}"
            ><rect x={h ? 148 : 98} y="73" width="50" height="80" /></clipPath
          >
          <g
            transform="translate({mix(148, left(n) + 32, split)} {mix(
              115,
              y - 9,
              split,
            )}) rotate({(h ? -84 : 84) * split}) translate(-148 -115)"
            opacity={1 - face}
          >
            <g clip-path="url(#{id}-bulb-{n}-{h})">{@render peeledOnion()}</g>
          </g>
        {/if}
        {#if face > 0}
          <g
            transform="translate({left(n) +
              mix(148 - left(n) - 32, 0, split)} {y})"
            opacity={face}
          >
            {#if done < 4}
              <clipPath id="{id}-uncut-{n}-{h}"
                ><rect
                  x={edges[done]}
                  y="-55"
                  width={90 - edges[done]}
                  height="68"
                /></clipPath
              >
              <g transform="scale(.86 .62)"
                ><g clip-path="url(#{id}-uncut-{n}-{h})"
                  >{@render onionHalf()}</g
                ></g
              >
            {/if}
            {#each pieces as i (i)}
              {#if i < done || done === 4}
                {@const event = h * 4 + Math.min(i, 3)}
                {@const leave = ease(time, event + 0.62, event + 0.91)}
                {@const mid = middle(i)}
                <clipPath id="{id}-slice-{n}-{h}-{i}"
                  ><rect
                    x={edges[i]}
                    y="-55"
                    width={edges[i + 1] - edges[i]}
                    height="68"
                  /></clipPath
                >
                <g
                  transform="translate({(settledX(n, i) - left(n) - mid) *
                    leave} {3 * leave})"
                >
                  {#if leave < 1}<g
                      transform="scale(.86 .62)"
                      opacity={1 - leave}
                      ><g clip-path="url(#{id}-slice-{n}-{h}-{i})"
                        >{@render onionHalf()}</g
                      ></g
                    >{/if}
                  <g transform="translate({mid} 0)" opacity={leave}
                    >{@render slice(i)}</g
                  >
                </g>
              {/if}
            {/each}
          </g>
        {/if}
      {/each}
      {#if t < 0.48}
        {@const draw = ease(t, 0.306, 0.374)}
        {@const lift = 1 - ease(t, 0.298, 0.306) + ease(t, 0.374, 0.41)}
        <g opacity={1 - ease(t, 0.41, 0.47)}>
          <ChefKnife
            transform="translate(148 {mix(77, 148, draw) -
              15 * lift}) matrix(0 .64 .58 .25 0 0) translate(-24 0)"
          />
        </g>
      {:else if t < 0.96}
        {@const next = Math.min(7, k + 1)}
        {@const slide = ease(f, 0.75, 1)}
        {@const x =
          left(n) +
          0.86 * mix(edges[(k % 4) + 1], edges[(next % 4) + 1], slide)}
        {@const y =
          105 + 44 * mix(Math.floor(k / 4), Math.floor(next / 4), slide)}
        <g opacity={1 - ease(t, 0.89, 0.96)}
          ><ChefKnife
            transform="translate({x} {y -
              32 +
              35 * draw -
              12 * lift -
              20 *
                ease(
                  t,
                  0.89,
                  0.96,
                )}) matrix(0 .51 .50 .22 0 0) translate(-24 0)"
          /></g
        >
      {/if}
    </g>
  {/if}
{/snippet}

<g transform="translate(9.6 7.2) scale(.94)">
  {@render station(active, clock - active)}
  {#each stations as n (n)}
    {#if n > active}
      {@const approach = ease(clock, n - 0.105, n)}
      {@render waitingOnion(
        mix(n === 1 ? 215 : 249, 148, approach),
        mix(n === 1 ? 102 : 135, 115, approach),
        mix(0.64, 1, approach),
      )}
    {:else if n < active}
      {#each halves as h (h)}
        {#each pieces as i (i)}
          <g transform="translate({settledX(n, i)} {(h ? 149 : 105) + 3})"
            >{@render slice(i)}</g
          >
        {/each}
      {/each}
    {/if}
  {/each}
</g>
