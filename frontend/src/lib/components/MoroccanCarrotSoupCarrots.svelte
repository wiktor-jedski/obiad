<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { carrot } from "./BeefStewFood.svelte";
  import { board, part, mix, ease } from "./ZucchiniKitchen.svelte";
  let { progress: p }: { progress: number } = $props();
  const id = $props.id();
  const starts = [68, 178],
    rows = [94, 120, 146],
    sides = [-1, 1];
  const edges = [-2, 22, 47, 70, 94, 117, 143],
    ends = edges.slice(1);
  const splitTime = $derived(6 * part(p, 0.02, 0.28));
  const chopTime = $derived(10 * part(p, 0.3, 0.97));
</script>

{@render board()}
<defs><g id="{id}-carrot">{@render carrot()}</g></defs>
{#each starts as x, bank (x)}
  {#each rows as y, row (y)}
    {@const root = bank * 3 + row}
    {@const split = ease(splitTime, root + 0.76, root + 0.94)}
    <g transform="translate({x} {y}) scale(.60)">
      {#each sides as sign (sign)}
        {#each ends as right, c (right)}
          {@const last = c === ends.length - 1}
          {@const edge = last ? edges[c] : right}
          {@const thick = Math.min(13.5, edge * 0.1 + 1)}
          {@const contact =
            0.08 +
            (0.64 * (y + 0.6 * sign * (2 + (sign < 0 ? 0 : thick)) - 66)) / 99}
          {@const when = bank * 5 + Math.min(c, 4) + contact}
          {@const free = ease(chopTime, when, when + 0.14)}
          <clipPath id="{id}-{root}-{sign}-{c}"
            ><rect
              x={edges[c]}
              y={sign < 0 ? -18 : 0}
              width={right - edges[c]}
              height="18"
            /></clipPath
          >
          <g
            transform="translate({((c - 2) * 5 + 3 * sign) * free} {sign *
              (2 * split + (3 + (c % 2)) * free)}) rotate({sign *
              (31 + 9 * ((root + c) % 3)) *
              free} {(edges[c] + right) / 2} {(sign * thick) / 2})"
          >
            <use href="#{id}-carrot" clip-path="url(#{id}-{root}-{sign}-{c})" />
            {#if free > 0}<path
                d="M{edge} 0v{sign * thick}q{last ? -3 : 3} -1 {last
                  ? -3
                  : 3} {-sign * thick}Z"
                fill="#e68235"
                stroke="#9f592f"
                stroke-width="1"
                opacity={free}
              />{/if}
          </g>
        {/each}
      {/each}
      {#if splitTime > root && splitTime < root + 0.94}<path
          d="M0 1h{140 * part(splitTime - root, 0.08, 0.76)}"
          fill="none"
          stroke="#ad622c"
          stroke-width="1.5"
          opacity={1 - split}
        />{/if}
    </g>
  {/each}
{/each}
{#if p < 0.3}
  {@const k = Math.min(5, Math.floor(splitTime))}
  {@const f = splitTime - k}
  {@const x = starts[Math.floor(k / 3)] + 84 * part(f, 0.08, 0.76)}
  <g opacity={ease(f, 0, 0.07) - ease(f, 0.81, 0.97)}
    ><ChefKnife
      transform="translate({x} {rows[k % 3] -
        14 * (1 - ease(f, 0, 0.08))}) scale(-.42 .42) translate(48 22)"
    /></g
  >
{:else}
  {@const k = Math.min(9, Math.floor(chopTime))}
  {@const f = chopTime - k}
  {@const col = k % 5}
  {@const next = Math.min(9, k + 1)}
  {@const x = mix(
    starts[Math.floor(k / 5)] + 0.6 * edges[col + 1],
    starts[Math.floor(next / 5)] + 0.6 * edges[(next % 5) + 1],
    ease(f, 0.81, 1),
  )}
  <g opacity={ease(p, 0.3, 0.313) - ease(p, 0.97, 1)}
    ><ChefKnife
      transform="translate({x} {66 +
        99 *
          (part(f, 0.08, 0.72) -
            ease(f, 0.75, 0.91))}) rotate(-105) scale(.46) translate(48 22)"
    /></g
  >
{/if}
