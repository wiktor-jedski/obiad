<svelte:options namespace="svg" />

<script lang="ts">
  import {
    board,
    bowl,
    spoon,
    ease,
    part,
    mix,
  } from "./ZucchiniKitchen.svelte";
  import {
    cloth,
    filling,
    flour,
    sheet,
    pierog,
    rounds,
    seam,
  } from "./PierogiFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const roundY = 122;
  const roundOutline =
    "M-31 0 A31 21 0 0 1 31 0 C30 17 18 27 0 27 C-17 27 -30 17 -31 0Z";
  const bed = [
    [-13, 0],
    [12, 1],
    [-4, -3],
    [6, -4],
  ];
</script>

{@render board()}{@render flour()}
{#if step === 13}
  {@const time = part(p, 0.03, 0.77) * 3}{@const n = Math.min(
    2,
    Math.floor(time),
  )}{@const pulse = time - n}
  {@const cut = n + Number(pulse >= 0.42)}{@const retreat = ease(p, 0.75, 0.98)}
  {#each rounds as x, i (x)}{#if i < cut}<g transform="translate({x} {roundY})"
        ><path d={roundOutline} fill="#f1dab0" /></g
      >{/if}{/each}
  <mask
    id="{id}-scraps"
    maskUnits="userSpaceOnUse"
    x="29"
    y="67"
    width="261"
    height="99"
  >
    <rect x="29" y="67" width="261" height="99" fill="white" stroke="none" />
    {#each rounds as x, i (x)}{#if i < cut}<path
          d={roundOutline}
          transform="translate({x} {roundY})"
          fill="black"
          stroke="black"
          stroke-width="1"
        />{/if}{/each}
  </mask>
  <g
    transform="translate({retreat * 280} {-48 * retreat}) rotate({-21 *
      retreat} 255 96)"
    opacity={1 - ease(p, 0.91, 0.98)}
    ><g mask="url(#{id}-scraps)">{@render sheet()}</g></g
  >
  {#if p < 0.85}
    {@const press = ease(pulse, 0.08, 0.42) - ease(pulse, 0.51, 0.73)}
    <g
      transform="translate({mix(
        rounds[n],
        rounds[Math.min(2, n + 1)],
        ease(pulse, 0.74, 1),
      )} {roundY - 27 * (1 - press) - 30 * ease(p, 0.74, 0.85)})"
      opacity={1 - ease(p, 0.79, 0.85)}
    >
      <!-- Open mouth is down; its full rim reaches the board before a round detaches. -->
      <path
        d="M-31 0 L-23 -43 Q0 -53 23 -43 L31 0 A31 24 0 1 1 -31 0Z"
        fill="#d5ecea"
        fill-opacity=".36"
        stroke="#799a9c"
      />
      <ellipse
        cy="-43"
        rx="23"
        ry="8"
        fill="#c1dcda"
        fill-opacity=".56"
        stroke="#78989a"
      />
      <path d="M-17 -33 l-3 20" fill="none" stroke="#f1faf3" stroke-width="3" />
      <path d={roundOutline} fill="none" stroke="#779399" stroke-width="2.5" />
    </g>
  {/if}
{:else if step === 14}
  {@const time = part(p, 0.01, 0.96) * 3}{@const n = Math.min(
    2,
    Math.floor(time),
  )}{@const f = time - n}
  {@const travel = ease(f, 0.17, 0.53) - ease(f, 0.72, 1)}{@const lift =
    Math.sin(travel * Math.PI)}{@const lower =
    ease(f, 0.5, 0.62) - ease(f, 0.7, 0.79)}
  {#each rounds as x, i (x)}<g transform="translate({x} {roundY})"
      ><path d={roundOutline} fill="#f1dab0" />
      {#if i < n || (i === n && f >= 0.64)}<g transform="translate(0 -3)"
          >{@render filling()}</g
        >{/if}
    </g>{/each}
  <g transform="translate(62 68) scale(.54)"
    >{@render bowl()}
    {#each bed as [x, y] (x)}<g
        transform="translate({x} {y}) scale({1.3 -
          0.14 * (n + Number(f > 0.15))})">{@render filling()}</g
      >{/each}
  </g>
  <g
    transform="translate({mix(62, rounds[n], travel)} {mix(
      65,
      roundY - 18,
      travel,
    ) -
      19 * lift +
      10 * lower}) rotate({-34 * lower}) scale(.76)"
  >
    {@render spoon()}
    {#if f >= 0.15 && f < 0.64}<g transform="translate(-1 -4) scale(1.09)"
        >{@render filling()}</g
      >{/if}
  </g>
{:else if step === 15}
  {#each rounds as x, i (x)}<g transform="translate({x} {roundY})"
      >{@render pierog(ease(p * 3 - i, 0.06, 0.91), 0, 1)}</g
    >{/each}
{:else if step === 16}
  {@const time = part(p, 0.03, 0.95) * 3}{@const n = Math.min(
    2,
    Math.floor(time),
  )}{@const f = time - n}
  {#each rounds as x, i (x)}<g transform="translate({x} {roundY})"
      >{@render pierog(1, ease(time - i, 0.13, 0.79))}</g
    >{/each}
  {@const along = ease(f, 0.13, 0.79)}{@const point = seam(along)}
  {@const next = ease(f, 0.82, 1)}{@const lift =
    12 * (1 - ease(f, 0.0, 0.13)) + 12 * ease(f, 0.79, 0.89)}
  <g
    transform="translate({mix(
      rounds[n] + point.x,
      rounds[Math.min(n + 1, 2)] - 31,
      next,
    )} {roundY + point.y - 3 - lift}) rotate({-6 + along * 16}) scale(.54)"
    opacity={1 - ease(p, 0.94, 1)}
  >
    {@render spoon()}
  </g>
{:else}
  {#each rounds as x, i (x)}{@const move = ease(
      p,
      0.03 + i * 0.105,
      0.3 + i * 0.105,
    )}
    <g
      transform="translate({mix(x, [111, 156, 202][i], move)} {mix(
        roundY,
        [121, 138, 117][i],
        move,
      ) -
        15 * Math.sin(move * Math.PI)}) rotate({[-11, 4, 12][i] * move})"
      >{@render pierog()}</g
    >
  {/each}
  {@const cover = ease(p, 0.54, 0.97)}
  <g
    transform="translate({mix(269, 157, cover)} {mix(
      42,
      122,
      cover,
    )}) rotate({12 * (1 - cover)}) scale(1.35 1.07)"
    opacity={ease(p, 0.53, 0.69)}>{@render cloth()}</g
  >
{/if}
