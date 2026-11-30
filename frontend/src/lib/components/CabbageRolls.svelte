<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import Wrap from "./CabbageCroquetteWrap.svelte";
  import {
    head,
    leaf,
    rib,
    roll,
    riceBed,
    mince,
    mound,
  } from "./CabbageRollFood.svelte";
  import {
    board,
    ease,
    mix,
    part,
    spoon,
    bowl,
  } from "./ZucchiniKitchen.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { burner } from "./RisottoPot.svelte";
  import { bubbles } from "./PierogiFood.svelte";
  import { steam, thermometer, cover } from "./ChickenCouscousTools.svelte";
  import { tongs } from "./KatsuCoating.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const meat = sites(29),
    pinch = sites(13);
  const places = [
    [-29, -8, 4],
    [12, -9, 4],
    [33, -1, -25],
    [-35, 3, 7],
    [1, 1, 5],
    [-10, 9, 3],
    [20, 8, -9],
  ];
  const leafSpots = [
    [-26, -1, -24],
    [25, 0, 33],
    [0, -3, -5],
  ];
</script>

{#snippet pot(fill: string, heat = true)}
  <g transform="translate(160 166)">{@render burner(heat)}</g><SoupVessel
    {fill}
  />
{/snippet}
{#snippet lining(t: number)}
  {#each leafSpots as s, i (s)}
    {@const d = ease(t, i * 0.24, i * 0.24 + 0.45)}
    <g
      transform="translate({160 + s[0] - 38 * (1 - d)} {111 +
        s[1] -
        72 * (1 - d)}) rotate({s[2] * (1 - d) + s[2]}) scale(.44 {0.16 +
        0.12 * (1 - d)})">{@render leaf()}</g
    >
  {/each}
{/snippet}
{#snippet stock(poured: number)}
  <ellipse
    cx="160"
    cy="112"
    rx={60 * Math.sqrt(poured)}
    ry={15 * Math.sqrt(poured)}
    fill="#c79e57"
    opacity=".77"
    stroke="none"
  />
{/snippet}
{#snippet packed(t: number, cooked: number, skipLast = false)}
  {#each places as s, i (s)}
    {@const a = i / (places.length + 2)}{@const d = ease(t, a, a + 0.18)}
    {#if t >= a && !(skipLast && i === places.length - 1)}
      <g
        transform="translate({160 + s[0] + (1 - d) * 52} {111 +
          s[1] -
          (1 - d) * 59}) rotate({s[2] + (1 - d) * 16}) scale(.45 .36)"
        >{@render roll(cooked)}</g
      >
      {#if d > 0 && d < 1}<g
          transform="translate({160 + s[0] + (1 - d) * 52} {106 +
            s[1] -
            (1 - d) * 59}) scale(.55)">{@render tongs(0)}</g
        >{/if}
    {/if}
  {/each}
{/snippet}
{#snippet leafSkin()}{@render leaf()}{/snippet}
{#snippet parcel()}{@render roll()}{/snippet}
<g
  stroke="#493e33"
  stroke-width="2"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  {#if step === 1 || step === 2}
    {@render board()}
    {@const core = step === 1 ? ease(p, 0.58, 0.91) : 1}
    {@const peel = step === 2 ? ease(p, 0.08, 0.92) : 0}
    <g transform="translate(145 113)">
      {@render head()}
      <g
        transform="translate({mix(-37, 87, peel)} {mix(1, 21, peel) -
          26 * Math.sin(peel * Math.PI)}) rotate({mix(
          -63,
          29,
          peel,
        )}) scale({mix(0.49, 0.64, peel)} {mix(0.48, 0.37, peel)})"
        >{@render leaf(0)}</g
      >
      {#if step === 1}
        <defs
          ><clipPath id="{id}-cone"
            ><rect
              x="-240"
              y="-140"
              width="500"
              height={160 + 100 * core}
            /></clipPath
          ></defs
        >
        <g clip-path="url(#{id}-cone)"
          ><g
            transform="translate({58 * core} {-55 * core}) rotate({-21 * core})"
          >
            <path
              d="M-16 7 Q0 16 16 7 L3 {10 + 20 * core} Q0 {13 +
                19 * core} -2 {9 + 19 * core}Z"
              fill="#c8cc90"
            />
            <ellipse
              cy="7"
              rx="17"
              ry="10"
              fill="#e2dba7"
              stroke="#879258"
            /><ellipse cy="7" rx="9" ry="5" fill="none" stroke="#b6b781" />
          </g></g
        >
        {@const a = part(p, 0.12, 0.58) * 2 * Math.PI}
        {@const retreat = ease(p, 0.75, 0.98)}
        <g
          transform="translate({18 * Math.cos(a) +
            54 * core +
            52 * retreat} {7 +
            11 * Math.sin(a) -
            13 * (1 - ease(p, 0, 0.12)) -
            54 * core -
            38 * retreat}) rotate({-42 + 9 * Math.sin(a)}) scale(.68)"
          opacity={1 - retreat}><ChefKnife transform="translate(48 22)" /></g
        >
      {/if}
    </g>
  {:else if step === 3}
    <g transform="translate(243 142) scale(.71)">{@render plate()}</g>
    <g transform="translate(-53 8)"
      >{@render pot("#8db6bc")}{@render bubbles(p, 1)}{@render steam(
        155,
        102,
        p,
      )}</g
    >
    {#each [-12, 0, 12] as dx, i (dx)}
      {@const enter = ease(p, i * 0.065, 0.24 + i * 0.065)}{@const lift = ease(
        p,
        0.52 + i * 0.085,
        0.81 + i * 0.085,
      )}
      {@const x = mix(59 + dx, 108 + dx, enter) + 130 * lift}
      {@const y =
        mix(62 - i * 3, 119 + i * 1.25, enter) +
        18 * lift -
        61 * Math.sin(lift * Math.PI)}
      <g
        transform="translate({x} {y}) rotate({mix(
          -32,
          dx,
          enter,
        )}) scale(.43 {mix(0.35, 0.15, enter) + 0.045 * lift})"
        opacity={1 - 0.24 * enter * (1 - lift)}>{@render leaf(enter)}</g
      >
      {#if (enter > 0 && enter < 1) || (lift > 0 && lift < 1)}<g
          transform="translate({x + 3} {y - 2}) scale(.53)"
          >{@render tongs(0)}</g
        >{/if}
    {/each}
  {:else if step === 4 || step === 5}
    {@const cooked = step === 4 ? ease(p, 0.12, 0.96) : 1}
    {@const spread = step === 5 ? ease(p, 0.23, 0.69) : 0}
    {@const poured = step === 5 ? ease(p, 0.04, 0.32) : 0}
    {@render pot(step === 4 && cooked < 1 ? "#c1d1b8" : "#d9c99f")}
    <g transform="translate(160 112)">{@render riceBed(cooked)}</g>
    {#if step === 4}
      <ellipse
        cx="160"
        cy="112"
        rx="59"
        ry="14"
        fill="#a5c8cb"
        opacity={0.86 * (1 - cooked)}
        stroke="none"
      />{@render bubbles(p, 1 - cooked)}{@render steam(156, 91, p)}
    {:else}
      {@const leave = ease(p, 0.31, 0.5)}
      {#if leave < 1}<g
          transform="translate({81 - 110 * leave} {57 -
            34 * leave}) rotate({24 * poured}) scale(.53)">{@render bowl()}</g
        >{/if}
      {#each meat as s (s.i)}
        {@const fall = ease(p, 0.05 + s.i * 0.004, 0.19 + s.i * 0.004)}
        <g
          transform="translate({mix(
            80 + s.x * 27,
            mix(146 + s.x * 24, 160 + s.x * 51, spread),
            fall,
          )} {mix(
            55 + s.y * 6,
            mix(109 + s.y * 8, 111 + s.y * 11, spread),
            fall * fall,
          )}) rotate({s.angle + spread * 22}) scale({0.65 - 0.15 * spread})"
          >{@render mince(spread)}</g
        >
      {/each}
      {#if p > 0.2 && p < 0.74}{@const stir = part(p, 0.2, 0.74)}<g
          opacity={ease(stir, 0, 0.1) - ease(stir, 0.85, 1)}
          ><WoodenSpoon
            x={151 + 30 * Math.sin(stir * 14)}
            y={112 + 7 * Math.cos(stir * 14)}
            angle={24 + 12 * Math.sin(stir * 14)}
          /></g
        >{/if}
      <g transform="translate(-6 -21)">{@render thermometer(p, "71.1°C")}</g>
      {#each pinch as s (s.i)}{@const fall = ease(
          p,
          0.83 + s.i * 0.004,
          0.95 + s.i * 0.003,
        )}{#if fall > 0}<circle
            cx={123 + 20 * s.x}
            cy={mix(60, 112 + s.y * 8, fall)}
            r="1.25"
            fill={s.i % 2 ? "#464238" : "#fff6d8"}
            stroke="none"
          />{/if}{/each}
    {/if}
  {:else if step === 6}
    {@render board()}
    {@const shave = ease(p, 0.2, 0.78)}{@const edge = mix(
      51,
      -25,
      shave,
    )}{@const leave = ease(p, 0.78, 0.97)}
    <g transform="translate(160 115)"
      >{@render leaf()}
      <clipPath id="{id}-raised"
        ><rect
          x="-10"
          y="-25"
          width="20"
          height={Math.max(0, edge + 25)}
        /></clipPath
      >
      <clipPath id="{id}-shaved"
        ><rect
          x="-10"
          y={edge}
          width="20"
          height={Math.max(0, 54 - edge)}
        /></clipPath
      >
      {#if shave < 1}<g clip-path="url(#{id}-raised)">{@render rib()}</g>{/if}
      <g
        transform="translate({shave * 9 + leave * 57} {-shave * 4 +
          leave * 17}) rotate({shave * 9} 0 {edge})"
        ><g clip-path="url(#{id}-shaved)">{@render rib()}</g></g
      >
      <g
        transform="translate({-21 * (1 - ease(p, 0, 0.2)) +
          shave * 2 +
          leave * 60} {edge -
          5 -
          26 * (1 - ease(p, 0, 0.2)) +
          leave * 13}) rotate(-14) scale(.65)"
        ><ChefKnife transform="translate(48 22)" /></g
      >
    </g>
  {:else if step >= 7 && step <= 9}
    <Wrap
      stage={step - 6}
      progress={p}
      skin={leafSkin}
      filling={mound}
      {parcel}
    />
  {:else if step >= 10 && step <= 12}
    {@const pack = step === 11 ? ease(p, 0, 0.6) : Number(step > 11)}
    {@const broth = step === 11 ? ease(p, 0.66, 0.9) : Number(step > 11)}
    <g transform="translate(160 123) scale(1.37) translate(-160 -112)">
      {@render pot("#686d54", step === 12)}{@render lining(step === 10 ? p : 1)}
      {#if step >= 11}{@render stock(broth)}{@render packed(
          pack,
          step === 12 ? ease(p, 0.27, 0.87) : 0,
        )}{/if}
      {#if step === 12}
        {@render bubbles(p, 0.52)}<g
          transform="translate(160 112) scale(.68 .56) translate(-146 -120)"
          >{@render cover(1 - ease(p, 0.06, 0.36), ease(p, 0.38, 0.84))}</g
        >
        {#if p > 0.5}{@render steam(103, 99, p)}{/if}
      {/if}
    </g>
    {#if step === 11 && p > 0.48 && p < 0.99}
      {@const enter = ease(p, 0.48, 0.6)}{@const tilt =
        ease(p, 0.6, 0.69) - ease(p, 0.89, 0.97)}{@const out = ease(
        p,
        0.9,
        0.99,
      )}
      <g
        transform="translate({101 - 78 * (1 - enter) - 90 * out} {63 -
          21 * out}) rotate({27 * tilt}) scale(.61) translate(-225 -112)"
        ><SoupVessel fill="#c7a361" /></g
      >
      {#if tilt > 0.1}<path
          d="M100 63 Q120 71 123 117"
          stroke="#d9ad64"
          stroke-width={5 * tilt}
          fill="none"
        />{/if}
    {/if}
    {#if step === 12}<g transform="translate(241 48)"
        ><rect
          x="-36"
          y="-12"
          width="72"
          height="23"
          rx="7"
          fill="#eee3cb"
        /><text
          y="4"
          text-anchor="middle"
          stroke="none"
          fill="#413f35"
          font-size="13"
          font-weight="bold">45–60 min</text
        ></g
      >{/if}
  {:else if step === 13}
    {@const transfer = ease(p, 0.04, 0.56)}{@const sauce = ease(p, 0.69, 0.91)}
    <g transform="translate(96 117) scale(.80) translate(-160 -112)"
      ><SoupVessel fill="#bd9b58" />{@render packed(1, 1, true)}</g
    >
    <g transform="translate(241 143) scale(.76)">{@render plate()}</g>
    {@const x = mix(112, 236, transfer)}{@const y =
      mix(122, 140, transfer) - 46 * Math.sin(transfer * Math.PI)}
    <g
      transform="translate({x} {y}) rotate({mix(-9, 6, transfer)}) scale({mix(
        0.39,
        0.73,
        transfer,
      )})">{@render roll(1)}</g
    >
    {#if p < 0.6}<g
        transform="translate({x} {y - 4}) scale(.65)"
        opacity={1 - ease(p, 0.52, 0.6)}>{@render tongs(ease(p, 0.51, 0.6))}</g
      >{/if}
    {#if p > 0.56}
      {@const exit = ease(p, 0.89, 1)}{@const tip =
        ease(p, 0.62, 0.72) - ease(p, 0.89, 0.99)}
      <g
        transform="translate({236 +
          58 * (1 - ease(p, 0.56, 0.63)) +
          57 * exit} {92 - 49 * exit}) rotate({21 * tip}) scale(.76)"
        >{@render spoon()}<ellipse
          rx={12 * (1 - sauce)}
          ry={5 * (1 - sauce)}
          fill="#bb4b33"
          stroke="none"
        /></g
      >
      {#if tip > 0.2 && sauce < 1}<path
          d="M231 96 q3 20 1 36"
          stroke="#b84a31"
          stroke-width={4 * tip}
          fill="none"
        />{/if}
      <path
        d="M214 135 q6 -5 16 -3 q4 -4 13 -1 l9 4 q1 3 -5 3 q-2 0 -3 5 q-2 4 -4 0 l-2 -5 q-6 -3 -12 -1 q-3 3 -5 1Z"
        fill="#bb4931"
        stroke="#963c29"
        transform="translate(233 135) scale({sauce}) translate(-233 -135)"
      />
    {/if}
  {/if}
</g>
