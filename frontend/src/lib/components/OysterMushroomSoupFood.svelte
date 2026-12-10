<svelte:options namespace="svg" />

<script module lang="ts">
  import { spoon, ease, part, mix } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { stream } from "./OssobucoFood.svelte";
  export { pourCup };
  export const received = (t: number) => ease(t, 0.22, 0.8);
  export { strip, sprinkle, garlicBit };
  export const mushrooms = sites(12);
  export const soupColor = "#e5cdaa";
  export const vinegarColor = "#923f39";
  const grains = sites(17);
</script>

{#snippet pourCup(
  id: string,
  t: number,
  x: number,
  y: number,
  tx: number,
  ty: number,
  color: string,
  level: number,
  size: number,
)}
  {@const reach = ease(t, 0.04, 0.22)}
  {@const drain = received(t)}
  {@const returnCup = ease(t, 0.82, 1)}
  {@const depth = 44 - 38 * level}
  {@const firstTip = Math.atan2(depth, 27)}
  {@const angle =
    mix(firstTip * reach, Math.atan2(46, 10), drain) * (1 - returnCup)}
  {@const degrees = (angle * 180) / Math.PI}
  {@const surface = Math.max(0, depth * Math.cos(angle) - 27 * Math.sin(angle))}
  {@const lipY = y - 10 * (1 - reach + returnCup)}
  {@render stream(
    x,
    lipY,
    tx,
    ty,
    color,
    4.7,
    ease(t, 0.22, 0.28) - ease(t, 0.67, 0.8),
  )}
  <g transform="translate({x} {lipY}) scale({size}) rotate({-degrees})">
    <path
      d="M46 6Q69 1 63 23Q61 34 47 34V28Q59 28 59 15Q61 9 49 12Z"
      fill="#c6d9d4"
      stroke="#546b6e"
    />
    <path
      id="{id}-cup"
      d="M0 0L11 2H49L45 46Q27 50 10 46Z"
      fill="#cbdedb"
      stroke="none"
    />
    {#if drain < 1}
      <clipPath id="{id}-inside"><use href="#{id}-cup" /></clipPath>
      <g clip-path="url(#{id}-inside)"
        ><rect
          transform="rotate({degrees})"
          x="-60"
          y={surface}
          width="140"
          height="80"
          fill={color}
          stroke="none"
        /></g
      >
    {/if}
    <path
      d="M0 0L10 46Q27 50 45 46L49 2H11Z"
      fill="none"
      stroke="#546b6e"
      stroke-width="1.6"
    />
    <path
      d="M35 6h10M39 16h6M35 25h10M39 34h5"
      stroke="#506968"
      stroke-width="1.6"
    />
    <g fill="#384e50" stroke="none" font-size="9" font-weight="bold"
      ><text x="22" y="11">1</text><text x="21" y="29">½</text></g
    >
  </g>
{/snippet}

{#snippet strip(i: number, cooked: number)}
  <g transform="scale({i % 2 ? -1 : 1} 1)">
    <path
      d="M-16 1 Q-10 -5 -1 -4 Q8 -2 14 -6 Q17 -6 15 -2 Q11 3 2 2 Q-6 0 -12 5 Q-16 7 -16 1Z"
      fill={`hsl(${36 - 4 * cooked} ${37 - 5 * cooked}% ${82 - 17 * cooked}%)`}
      stroke="#90785d"
      stroke-width="1.15"
    />
    <path
      d="M-13 2q6 -5 14 -4t12 -2"
      fill="none"
      stroke={cooked > 0.55 ? "#dfc6a0" : "#f3e8d1"}
      stroke-width="1.25"
    />
    <path d="M-15 2q2 -3 4 -3l1 2 -4 3Z" fill="#9c8875" stroke="none" />
  </g>
{/snippet}

{#snippet garlicBit(i: number)}
  <path
    d={i % 2
      ? "M-1.6 0q1 -2 3 -1.6l1.5 1.1 -2.6 1.9Z"
      : "M-2 0l1.8 -1.3 2.4 .3 -.7 1.6 -2.5 .4Z"}
    fill="#f1dfab"
    stroke="#b59266"
    stroke-width=".45"
  />
{/snippet}

{#snippet sprinkle(
  t: number,
  x: number,
  y: number,
  pepper: boolean,
  spread: number,
)}
  {@const leave = ease(t, 0.75, 0.98)}
  {@const load = 1 - ease(t, 0.2, 0.65)}
  {@const tip = ease(t, 0.08, 0.28) - ease(t, 0.73, 0.96)}
  {#if leave < 1}
    <g
      transform="translate({x + 8 * leave} {y - 46 - 13 * leave}) rotate({-43 *
        tip}) scale({pepper ? 0.49 : 0.66}) translate(8 -2)"
      opacity={1 - leave}
    >
      {@render spoon()}
      {#if load > 0}<g
          transform="translate({-5 * (1 - load)} 0) scale({0.5 +
            0.5 * load} {load})"
        >
          <path
            d="M-12 1q-1 -5 4 -6q3 -4 7 -3q6 -3 11 1q4 2 3 5q-8 5 -25 3Z"
            fill={pepper ? "#ba5031" : "#fff7e2"}
            stroke={pepper ? "#924331" : "#c6b89e"}
            stroke-width="1"
          />
          {#if pepper}<path
              d="m-7 -3 2 1m3 -3 1 -1m4 0 2 0m-4 3 1 -.7"
              stroke="#f2a45b"
              fill="none"
              stroke-width="2"
            />{/if}
        </g>{/if}
    </g>
  {/if}
  {#each grains as s (s.i)}
    {@const at = 0.21 + 0.022 * s.i}
    {@const fall = part(t, at, at + 0.24)}
    {@const dissolve = pepper ? 0 : ease(t, at + 0.25, at + 0.37)}
    {#if fall > 0 && dissolve < 1}
      <g
        transform="translate({mix(x + s.x * 2, x + spread * s.x, fall)} {mix(
          y - 44,
          y + s.y * 7,
          fall * fall,
        )}) rotate({s.angle + 65 * fall})"
        opacity={1 - dissolve}
      >
        {#if pepper}<path
            d={s.i % 4 === 0
              ? "M-1.5 -.3q1 -1.6 2.6 -.4q.6 1.6 -1.3 1.9Z"
              : "M-2.5 -.7l2 -1.1 2.8 .7 -.9 2.5 -2 -.4Z"}
            fill={s.i % 4 === 0 ? "#ebaf61" : s.i % 3 ? "#ac4533" : "#d3623a"}
            stroke="#9a4f30"
            stroke-width=".55"
          />
        {:else}<rect
            x="-1.35"
            y="-1.1"
            width="2.7"
            height="2.2"
            rx=".35"
            fill="#fff9e8"
            stroke="#c6b89e"
            stroke-width=".5"
          />{/if}
      </g>
    {/if}
  {/each}
{/snippet}
