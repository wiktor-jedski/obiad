<svelte:options namespace="svg" />

<script module lang="ts">
  import { pan, meat, herbs } from "./BlackBeanMeatStewFeijoadaFood.svelte";
  import { bean } from "./EasyWhiteBeanSoupFood.svelte";
  import { whole } from "./RatatouilleFood.svelte";
  import { coin } from "./BeefStewFood.svelte";
  import { crescent } from "./BakedWhiteSausageWithOnionAndApplesFood.svelte";
  import { crumb } from "./BakedChickenBreastsWithCrackersFood.svelte";
  import { bowl, ease, part, mix } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  export {
    vessel,
    shoulder,
    vegetable,
    seeds,
    herbage,
    scattering,
    beanLayer,
    porkBed,
    vegBed,
    liquid,
    braise,
    coveredDish,
    stirrer,
    sheen,
    spot,
  };
  export const pork = [
    [-41, -6, -12],
    [4, -9, 12],
    [48, -4, -9],
    [-55, 5, 8],
    [-14, 7, -14],
    [29, 7, 5],
  ];
  export const veg = sites(29),
    pulses = sites(22),
    fennel = sites(20),
    fond = sites(24);
  export const herbal = sites(30).sort((a, b) => a.x - b.x),
    crumbs = sites(95).sort((a, b) => a.x - b.x);
  export const inside = "#9d886d";
  export const juice = (reduced: number) =>
    `hsl(${25 - 6 * reduced} ${54 + 3 * reduced}% ${52 - 14 * reduced}%)`;
  export function rotateX(x: number, y: number, a: number) {
    return x * Math.cos(a) - y * Math.sin(a);
  }
  export function rotateY(x: number, y: number, a: number) {
    return y * Math.cos(a) + x * Math.sin(a);
  }
  export function oilX(t: number) {
    return -60 + 120 * t;
  }
  export function oilY(t: number) {
    return 6.7 * Math.sin(t * 4 * Math.PI);
  }
  import { lid } from "./OssobucoFood.svelte";
</script>

{#snippet vessel()}{@render pan(0, 0, inside)}{/snippet}
{#snippet shoulder(brown: number)}{@render meat("shoulder", brown)}{/snippet}
{#snippet vegetable(i: number, soft: number)}
  {#if i % 3 === 0}<g transform="scale(.60 .64)">{@render crescent(soft)}</g>
  {:else if i % 3 === 1}<g transform="scale(.55 {0.68 - 0.19 * soft})"
      >{@render coin()}</g
    >
  {:else}<g
      transform="scale(.249 {0.246 - 0.053 * soft})"
      opacity={1 - 0.12 * soft}>{@render whole("garlic")}</g
    >{/if}
{/snippet}
{#snippet seeds()}<path
    d="M-2.8 1.1Q-1.6 -2.6 2.8 -1.1Q2.3 1.6 -2.8 1.1Z"
    fill="#8d8a4c"
    stroke="#685f3d"
    stroke-width=".7"
  /><path d="m-1.3 .4 2.6 -1" stroke="#d7cb8d" stroke-width=".65" />{/snippet}
{#snippet herbage(i: number)}
  {#if i % 2}<g transform="scale(.66)">{@render herbs(i)}</g>{:else}<path
      d="m-2.7 1.2 2.1 -2.6 3.3 -.5 -2.8 2.2Z"
      fill="#738359"
      stroke="#526643"
      stroke-width=".6"
    />{/if}
{/snippet}
{#snippet spot(i: number)}<path
    d="M-3.1 .7Q-2.4 -1.6 -.2 -1.4L3.8 -.8 2.3 1 .2 .9 -1 1.8Z"
    fill={i % 2 ? "#704328" : "#895433"}
    stroke="none"
  />{/snippet}

<!-- World coordinates for the serving spoon, meat, vegetables and toppings are relative to the same pan rim. -->
{#snippet porkBed(swirl = 0, brown = 1, depth = 0)}
  {#each pork as s, i (s)}
    <g
      transform="translate({74 * rotateX(s[0] / 74, s[1] / 15, swirl)} {15 *
        rotateY(s[0] / 74, s[1] / 15, swirl) +
        1.4 * depth}) rotate({s[2] +
        10 * Math.sin(swirl + i) -
        10 * Math.sin(i)}) scale(.72 {0.77 - 0.24 * depth})"
      >{@render shoulder(brown)}</g
    >
  {/each}
{/snippet}
{#snippet vegBed(swirl = 0, soft = 1)}
  {#each veg as s (s.i)}<g
      transform="translate({74 * rotateX(s.x, s.y, swirl)} {15 *
        rotateY(s.x, s.y, swirl)}) rotate({s.angle + 12 * Math.sin(swirl)})"
      >{@render vegetable(s.i, soft)}</g
    >{/each}
  {#each fennel as s (s.i)}<g
      transform="translate({72 * rotateX(s.x, s.y, swirl + 0.45)} {15 *
        rotateY(s.x, s.y, swirl + 0.45)}) rotate({s.angle})"
      >{@render seeds()}</g
    >{/each}
{/snippet}
{#snippet liquid(level: number, reduced: number, tomato = 1)}
  {#if level > 0}
    {@const r = Math.sqrt(level)}
    <ellipse
      cx={-19 * (1 - r)}
      cy={0.5 + 1.6 * reduced}
      rx={(81 - 3 * reduced) * r}
      ry={(18.6 - 2.4 * reduced) * r}
      fill={tomato === 1
        ? juice(reduced)
        : `hsl(${43 - 18 * tomato} ${52 + 2 * tomato}% ${63 - 11 * tomato}%)`}
      stroke="none"
    />
    <path
      d="M-69 -3q5 -2 12 -3m22 18q10 2 17 1m55 -23 10 2m10 11 8 -2"
      fill="none"
      stroke="#e8b979"
      stroke-width="1.6"
      opacity={0.8 * level}
    />
  {/if}
{/snippet}
{#snippet beanLayer(swirl = 0)}
  {#each pulses as s (s.i)}<g
      transform="translate({72 * rotateX(s.x, s.y, swirl + 0.83)} {14 *
        rotateY(s.x, s.y, swirl + 0.83)}) rotate({s.angle}) scale(.82 .73)"
      >{@render bean(s.i)}</g
    >{/each}
{/snippet}

<!-- The lip follows the spread; the contents slide to that lip before they fall. -->
{#snippet scattering(
  t: number,
  kind: "herbs" | "crumbs",
  brown = 0,
  swirl = 0,
  reserve = false,
)}
  {@const dots = kind === "herbs" ? herbal : crumbs}
  {@const travel = part(t, 0.18, 0.77)}
  {@const lip = -61 + 122 * travel}
  {@const tilt = 0.62 * (ease(t, 0.03, 0.19) - ease(t, 0.82, 0.95))}
  {@const retreat = ease(t, 0.84, 1)}
  {#if t < 1}
    <g
      transform="translate({lip + 27 * retreat} {-47 -
        12 * retreat}) rotate({(tilt * 180) /
        Math.PI}) scale(.36) translate(-71 0)"
      opacity={1 - retreat}
      >{@render bowl()}
      {#if reserve}{#each herbal as s (s.i)}<g
            transform="translate({s.x * 46} {s.y *
              10}) rotate({s.angle}) scale(1.3)">{@render herbage(s.i)}</g
          >{/each}{/if}
    </g>
  {/if}
  {#each dots as s, n (s.i)}
    {@const at = 0.18 + (0.59 * n) / (dots.length - 1)}
    {@const slide = 1 - ease(t, at - 0.14, at)}
    {@const fall = part(t, at, at + 0.135)}
    {@const dx = (-25 + 18 * s.x) * slide}
    {@const dy = 4 * s.y * slide}
    <g
      transform="translate({mix(
        lip + rotateX(dx, dy, tilt),
        76 * rotateX(s.x, s.y, swirl),
        fall,
      )} {mix(
        -47 + rotateY(dx, dy, tilt),
        16 * rotateY(s.x, s.y, swirl),
        fall * fall,
      )}) rotate({s.angle + 50 * fall}) scale({kind === 'herbs' ? 1 : 0.86})"
    >
      {#if kind === "herbs"}{@render herbage(s.i)}{:else}{@render crumb(
          s.i,
          brown,
        )}{/if}
    </g>
  {/each}
{/snippet}
{#snippet sheen(t: number, brown = 0)}
  {#each [0, 1, 2, 3] as j (j)}
    {@const at = j / 4}
    <path
      d="M{oilX(at)} 0q15 {j % 2 ? -13.4 : 13.4} 30 0"
      pathLength="1"
      stroke-dasharray="{part(t, at, at + 0.25)} 2"
      stroke="#f8d37a"
      stroke-width={2.5 - 0.6 * brown}
      fill="none"
      opacity={t > at ? 0.88 - 0.49 * brown : 0}
    />
  {/each}
{/snippet}
{#snippet braise(reduced: number, beans = false, swirl = 0, seasoned = true)}
  {@render liquid(1, reduced)}{@render vegBed(swirl)}{@render porkBed(
    swirl,
    1,
    1 - reduced * 0.35,
  )}
  {#if beans}{@render beanLayer(swirl)}{/if}
  {#each herbal as s (s.i)}<g
      transform="translate({70 * rotateX(s.x, s.y, swirl + 0.6)} {14 *
        rotateY(s.x, s.y, swirl + 0.6)}) rotate({s.angle})"
      opacity=".8">{@render herbage(s.i)}</g
    >{/each}
  {#if seasoned}{#each fennel as s (s.i)}<circle
        cx={72 * s.y}
        cy={15 * s.x}
        r={s.i % 2 ? 0.85 : 0.65}
        fill={s.i % 2 ? "#584737" : "#ecdbb1"}
        stroke="none"
      />{/each}{/if}
{/snippet}
{#snippet coveredDish(
  reduced: number,
  beans = false,
  swirl = 0,
  cover = 0,
  topped = false,
  brown = 0,
)}
  {@render vessel()}{@render braise(reduced, beans, swirl)}
  {#if topped}{@render scattering(1, "herbs")}{@render scattering(
      1,
      "crumbs",
      brown,
    )}{@render sheen(1, brown)}{/if}
  {#if cover > 0}<g
      transform="translate({20 * (1 - cover)} {-48 * (1 - cover)}) rotate({-17 *
        (1 - cover)}) scale(.85 .80)"
      opacity={Math.min(1, cover * 5)}>{@render lid()}</g
    >{/if}
{/snippet}
{#snippet stirrer(t: number, angular = 4 * Math.PI)}
  {@const contact = ease(t, 0.03, 0.12) - ease(t, 0.87, 0.96)}
  {@const a = angular * ease(t, 0.12, 0.87)}
  {#if t > 0 && t < 1}<g opacity={ease(t, 0, 0.05) - ease(t, 0.93, 1)}
      ><WoodenSpoon
        x={39 * Math.cos(a)}
        y={8 * Math.sin(a) - 35 * (1 - contact)}
        angle={26 + 15 * Math.cos(a)}
      /></g
    >{/if}
{/snippet}
