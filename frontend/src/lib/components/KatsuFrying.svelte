<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from "./Skillet.svelte";
  import ChefKnife from "./ChefKnife.svelte";
  import KatsuCutlet from "./KatsuCutlet.svelte";
  import { breastOutline } from "./ChickenBreast.svelte";
  import { tongs } from "./KatsuCoating.svelte";
  import { burner } from "./RisottoPot.svelte";
  import { oilBottle, thermometer, steam } from "./ChickenCouscousTools.svelte";
  import { board, spoon, part, ease, mix } from "./ZucchiniKitchen.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { spatula } from "./ZucchiniFrying.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const batch = [
    { x: 113, y: 111, a: -13 },
    { x: 171, y: 131, a: 11 },
  ];
  const edges = [-60, -40, -23, -6, 11, 28, 44, 60];
  const cutTime = $derived(
    step === 21 ? part(p, 0.035, 0.92) * (edges.length - 2) : edges.length - 2,
  );
  const cut = $derived(Math.min(edges.length - 3, Math.floor(cutTime))),
    phase = $derived(cutTime - cut);
  const done = $derived(Math.min(edges.length - 2, Math.floor(cutTime + 0.5)));
  const rice = Array.from({ length: 44 }, (_, i) => {
    const a = i * 2.39996,
      r = Math.sqrt((i + 0.5) / 44);
    return {
      i,
      x: 33 * r * Math.cos(a),
      y: 11 * r * Math.sin(a) - 10 * (1 - r * r),
      a: i * 27,
    };
  });
  const drops = [0, 1, 2, 3, 4];
</script>

{#snippet pan(oil: number)}
  <g transform="translate(146 170) scale(1.13 .8)">{@render burner(oil > 0)}</g
  ><Skillet />
  {#if oil > 0}<ellipse
      cx="146"
      cy="120"
      rx={94 * Math.sqrt(oil)}
      ry={29.7 * Math.sqrt(oil)}
      fill="#ad965d"
      stroke="#726749"
      stroke-width="1.2"
    /><path
      d="M69 121 q4 -10 28 -15 M192 139 l9 -3"
      fill="none"
      stroke="#e1c98b"
      opacity={oil}
      stroke-width="2"
    />{/if}
{/snippet}
{#snippet sizzle(x: number, y: number, heat: number)}
  <g fill="none" stroke="#f2dc9f" stroke-width="1.3" opacity={heat}>
    {#each [-27, -15, 4, 23, 29] as dx, i (dx)}{@const t =
        (p * 6 + i * 0.21) % 1}<ellipse
        cx={x + dx}
        cy={y + (i % 2 === 0 ? 8 : -10) - t * 3}
        rx={1 + 1.9 * t}
        ry={0.8 + 1.1 * t}
        opacity={1 - t * 0.7}
      />{/each}</g
  >
{/snippet}
{#snippet slices()}
  {#each edges.slice(0, -1) as left, i (left)}
    {#if i <= done}
      {@const right = i === done ? 60 : edges[i + 1]}
      {@const gap =
        i < done
          ? 4.2 * (done - i - 1 + ease(cutTime, done - 0.5, done - 0.13))
          : 0}
      <g transform="translate({-gap} 0)">
        <clipPath id="{id}-s{i}"
          ><rect x={left} y="-35" width={right - left} height="72" /></clipPath
        >
        <g clip-path="url(#{id}-s{i})"
          ><use href="#{id}-whole" />
          <g clip-path="url(#{id}-inside)">
            {#if i < done}<path
                d="M{right - 1.6} -32 v66"
                stroke="#f3e5cd"
                stroke-width="4.3"
              /><path
                d="M{right - 0.4} -32 v66"
                stroke="#b99064"
                stroke-width=".95"
              />{/if}
            {#if i > 0}<path
                d="M{left + 0.55} -32 v66"
                stroke="#ead5b6"
                stroke-width="1.7"
              />{/if}
          </g>
        </g>
      </g>
    {/if}
  {/each}
{/snippet}
{#snippet paper()}
  <path d="M148 101 l100 -15 43 63 -110 15Z" fill="#d3d9ce" /><path
    d="M145 99 l111 -16 35 62 -109 15Z"
    fill="#f2f1e4"
    stroke="#b9c3b9"
  />
  <path
    d="M155 103 l5 5 m6 8 5 5 m7 9 5 7 M259 97 l8 10 m5 9 5 7"
    fill="none"
    stroke="#d5ddd1"
    stroke-width="1.5"
  />
{/snippet}
{#if step === 18}
  {@const oil = ease(p, 0.1, 0.4)}{@render pan(oil)}{@render oilBottle(
    p * 0.55,
  )}
  <g opacity={ease(p, 0.57, 0.91)} fill="none" stroke="#ead296"
    ><path d="M94 118 q7 -4 13 -1 t13 -1 M158 132 q7 -4 13 -1 t14 -2" /></g
  >
{:else if step === 19}
  {@render pan(1)}
  {#each batch as item, i (item)}
    {@const load = ease(p, 0.025 + i * 0.105, 0.195 + i * 0.105)}{@const turn =
      ease(p, 0.39 + i * 0.083, 0.56 + i * 0.083)}
    {@const x = mix(59 + i * 55, item.x, load)}{@const y =
      mix(61 + i * 4, item.y, load) -
      15 * Math.sin(load * Math.PI) -
      14 * Math.sin(turn * Math.PI)}
    <g
      transform="translate({x} {y}) rotate({item.a}) scale(.65 {0.47 *
        (1 - 0.91 * Math.sin(turn * Math.PI))})"
      ><KatsuCutlet
        coating={3}
        gold={turn > 0.5
          ? 0.77 + 0.23 * ease(p, 0.62, 0.85)
          : 0.25 * ease(p, 0.3, 0.44)}
      /></g
    >
    {#if load < 1 || (turn > 0 && turn < 1)}<g
        transform="translate({x + 17} {y - 5}) scale(.77)">{@render tongs(0)}</g
      >{/if}
    {@render sizzle(item.x, item.y, load)}
  {/each}
  <g transform="translate(-5 -3)">{@render thermometer(p)}</g>
{:else if step === 20}
  {@const zoom = ease(p, 0, 0.26)}{@const scale = mix(1, 0.55, zoom)}
  <g transform="translate({-11 * zoom} {8 * zoom}) scale({scale})"
    >{@render pan(1)}</g
  >
  <g transform="translate({129 * (1 - zoom)} 0)" opacity={zoom}
    >{@render paper()}
    {#each batch as item, i (item)}{@const stain = ease(
        p,
        0.53 + i * 0.24,
        0.75 + i * 0.22,
      )}<ellipse
        cx={210 + i * 23}
        cy={108 + i * 26}
        rx={31 * stain}
        ry={9 * stain}
        fill="#cfc6a7"
        stroke="none"
      />{/each}
  </g>
  {#each batch as item, i (item)}{@const t = ease(
      p,
      0.22 + i * 0.27,
      0.54 + i * 0.27,
    )}
    {@const x = mix(item.x * scale - 11 * zoom, 210 + i * 23, t)}{@const y =
      mix(item.y * scale + 8 * zoom, 108 + i * 26, t) -
      24 * Math.sin(t * Math.PI)}
    <g
      transform="translate({x} {y}) rotate({mix(item.a, -8, t)}) scale({mix(
        0.65 * scale,
        0.69,
        t,
      )} {mix(0.47 * scale, 0.5, t)})"><KatsuCutlet coating={3} gold={1} /></g
    >
    {#if t > 0 && t < 1}<g transform="translate({x + 12} {y - 4}) scale(.72)"
        >{@render tongs(0)}</g
      >
      {#each drops as d (d)}{@const drip = part(
          t,
          d * 0.073,
          0.24 + d * 0.085,
        )}{#if drip > 0 && drip < 1}<ellipse
            cx={x - 7 + d * 1.6}
            cy={y + 4 + drip * 18}
            rx="1.25"
            ry="2.3"
            fill="#ceab5a"
            stroke="none"
          />{/if}{/each}
    {/if}
  {/each}
{:else}
  <defs
    ><g id="{id}-whole"><KatsuCutlet coating={3} gold={1} /></g><clipPath
      id="{id}-inside"
      ><path d={breastOutline} transform="translate(-153 -122)" /></clipPath
    ></defs
  >
  {#if step === 21}
    {@render board()}
    <g transform="translate(158 124) scale(1.21 .9)">{@render slices()}</g>
    {@const x = mix(
      edges[cut + 1],
      edges[Math.min(cut + 2, edges.length - 2)],
      ease(phase, 0.81, 1),
    )}
    {@const down = ease(phase, 0.07, 0.5) - ease(phase, 0.57, 0.83)}
    {#if p < 0.99}<ChefKnife
        transform={`translate(${163 + 1.21 * x} ${125 - 41 * (1 - down) - 45 * ease(p, 0.92, 0.99)}) rotate(-98) scale(1.04)`}
      />{/if}
  {:else}
    {@const transfer = ease(p, 0.05, 0.43)}{@const away = ease(p, 0.36, 0.57)}
    {@const sauce = ease(p, 0.59, 0.94)}
    {@const out = ease(p, 0.91, 1)}
    {@const pourX = 141 + 5 * sauce}
    <g transform="translate({22 - 142 * away} {-3 - 43 * away}) scale(.53)"
      >{@render board()}</g
    >
    <g transform="translate(158 144) scale(1.52 1.48)">
      {@render plate()}
      {#if sauce > 0}
        <clipPath id="{id}-rim"><ellipse rx="82" ry="20.5" /></clipPath>
        <g clip-path={`url(#${id}-rim)`}>
          <g
            transform="translate({mix(-11, 0, sauce)} {mix(
              9,
              0,
              sauce,
            )}) scale({sauce})"
          >
            <ellipse
              rx="84"
              ry="22"
              fill="#9a5e31"
              stroke="#78492c"
              stroke-width="1"
            />
            <path
              d="M-59 9 q12 5 27 5 m35 2 q13 0 20 -2"
              stroke="#cc9057"
              fill="none"
              stroke-width="1.3"
            />
          </g>
        </g>
      {/if}
    </g>
    <g transform="translate(98 132)"
      ><path
        d="M-36 6 Q-37 -2 -32 -8 Q-31 -13 -24 -15 Q-16 -23 -6 -21 Q7 -26 18 -17 Q29 -17 32 -9 Q41 -3 35 5 Q16 17 -16 13Z"
        fill="#fff5da"
        stroke="#bbae8b"
      />
      {#each rice as g (g.i)}<ellipse
          transform="translate({g.x} {g.y}) rotate({g.a})"
          rx="3.5"
          ry="1.65"
          fill="#fff8e4"
          stroke="#d4c6a9"
          stroke-width=".7"
        />{/each}
    </g>
    <g
      transform="translate({mix(109, 196, transfer)} {mix(62, 142, transfer) -
        19 * Math.sin(transfer * Math.PI)}) scale({mix(
        0.64,
        0.99,
        transfer,
      )} {mix(0.48, 0.75, transfer)})"
    >
      {#if transfer > 0 && transfer < 1}<g transform="translate(9 5) scale(1.3)"
          >{@render spatula()}</g
        >{/if}{@render slices()}
    </g>
    {#if p > 0.45 && out < 1}<g
        transform="translate({pourX + 2 + 66 * out} {84 -
          23 * out}) rotate({-14 + 36 * sauce}) scale(.96)"
        opacity={ease(p, 0.45, 0.53) - out}
        >{@render spoon()}<ellipse
          rx={12 * (1 - sauce)}
          ry={5 * (1 - sauce)}
          fill="#996135"
          stroke="none"
        /></g
      >{/if}
    {#if p > 0.55 && p < 0.91}<path
        d="M{pourX} 86 q-3 15 0 {72 * ease(p, 0.55, 0.59)}"
        stroke="#a3693c"
        fill="none"
        stroke-width={5 * (ease(p, 0.55, 0.59) - ease(p, 0.85, 0.91))}
      />{/if}
    {#if sauce > 0.3}{@render steam(170, 117, p)}{/if}
  {/if}
{/if}
