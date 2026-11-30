<svelte:options namespace="svg" />

<script lang="ts">
  import Slices from "./GratinPitaSlices.svelte";
  import Dice from "./ShakshukaDice.svelte";
  import ChefKnife from "./ChefKnife.svelte";
  import { board, bowl, part, ease, mix } from "./ZucchiniKitchen.svelte";
  import { disc, onionQuarter, onionArc } from "./FalafelPitaFood.svelte";
  import { chunk, salt } from "./RatatouilleFood.svelte";
  import { minutes, sites } from "./MejadraKitchen.svelte";
  import { crumb } from "./FavaFood.svelte";
  import { leaf } from "./StuffedPepperFood.svelte";
  import { fork } from "./CarbonaraFood.svelte";
  import { oilBottle } from "./ChickenCouscousTools.svelte";
  import { pistoBite } from "./PistoPan.svelte";
  import { feeder, transfer, garnish } from "./PotatoSaladFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const vegetables = sites(39).sort((a, b) => a.y - b.y);
  const cheese = sites(27).sort((a, b) => a.y - b.y);
  const herbs = sites(18);
  const cuts = [-32, -23, -13, -4, 6, 16, 27, 37];
  const sprigs = [
    [-26, 4, -68],
    [-8, 2, -44],
    [12, 3, 7],
    [27, 1, 39],
  ];
</script>

{#snippet cucumber()}
  <path
    d="M-36 -12 Q-42 -10 -40 -1 Q-42 10 -32 12 Q0 16 32 10 Q44 8 40 -2 Q41 -11 31 -12 Q3 -16 -36 -12Z"
    fill="#507d48"
    stroke="#39593b"
  />
  <path
    d="M-27 -8 Q-1 -11 29 -8 M-19 6 Q5 8 28 4"
    fill="none"
    stroke="#84a765"
    stroke-width="2.3"
  />
  <ellipse cx="-35" cy="0" rx="5.1" ry="10" fill="#d5e5ae" stroke="#709258" />
{/snippet}
{#snippet round()}
  <ellipse rx="13.3" ry="14.2" fill="#6b914d" stroke="#476e43" />{@render disc(
    false,
  )}
{/snippet}
{#snippet vegetable(i: number)}
  {#if i % 7 < 3}<g transform="scale(1.05)">{@render chunk("tomato")}</g>
  {:else if i % 7 < 5}<g transform="rotate(-10) scale(.91 .62)"
      >{@render round()}</g
    >
  {:else if i % 7 === 5}<g transform="scale(.78 .65)">{@render onionArc()}</g>
  {:else}{@render chunk("pepper", 0)}{/if}
{/snippet}
{#snippet parsleyCut()}
  {@const t = part(p, 0.035, 0.94) * cuts.length}
  {@const k = Math.min(cuts.length - 1, Math.floor(t))}
  {@const f = t - k}
  {@const done = Math.min(cuts.length, Math.floor(t + 0.5))}
  <g transform="translate(164 123) scale(1.8)">
    {#if done < cuts.length}
      <clipPath id="{id}-herbs"
        ><rect
          x={done ? cuts[done - 1] : -52}
          y="-30"
          width="102"
          height="58"
        /></clipPath
      >
      <g clip-path="url(#{id}-herbs)">
        {#each sprigs as [x, y, a] (x)}<g
            transform="translate({x} {y}) rotate({a})"
          >
            <path
              d="M0 13 Q-1 6 1 -10 M-1 7 l-6 -5 M1 1 l7 -5"
              fill="none"
              stroke="#608145"
              stroke-width="1.8"
            />
            <g transform="translate(-5 1) scale(.74)">{@render leaf()}</g><g
              transform="translate(2 -9) rotate(-35) scale(.78)"
              >{@render leaf()}</g
            ><g transform="translate(6 -3) scale(.7)">{@render leaf()}</g>
          </g>{/each}
      </g>
    {/if}
    {#each cuts as x, i (x)}{#if i < done}
        {@const fall = ease(t, i + 0.5, i + 0.94)}
        {#each [-1, 0, 1] as band (band)}<g
            transform="translate({x - 4 - 3 * fall + band * 2} {band *
              (4 + 2 * fall) +
              Math.sin(i) * 2}) rotate({(i + band) * 34}) scale(.55)"
            >{@render garnish(1)}</g
          >{/each}
      {/if}{/each}
    {#if p < 0.98}<ChefKnife
        transform="translate({mix(
          cuts[k],
          cuts[Math.min(k + 1, cuts.length - 1)],
          ease(f, 0.8, 1),
        )} {-19 +
          19 *
            (ease(f, 0.02, 0.5) - ease(f, 0.54, 0.79))}) rotate(-83) scale(.62)"
      />{/if}
  </g>
{/snippet}

<g
  stroke="#42382e"
  stroke-width="1.9"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  {#if step === 1}
    {@render board()}
    <g transform="translate(116 107) scale(1.07)"
      ><Slices
        progress={part(p, 0, 0.52)}
        whole={cucumber}
        section={round}
        count={8}
        knife={p < 0.52}
      /></g
    >
    <g transform="translate(212 135) scale(.87)"
      ><Slices
        progress={part(p, 0.52, 1)}
        whole={onionQuarter}
        section={onionArc}
        count={7}
        knife={p >= 0.52}
      /></g
    >
  {:else if step === 2}
    {@render board()}
    <g transform="translate(112 115) scale(1.12)"
      ><Dice kind="tomato" progress={part(p, 0, 0.52)} knife={p < 0.52} /></g
    >
    <g transform="translate(217 128) scale(.92)"
      ><Dice kind="pepper" progress={part(p, 0.52, 1)} knife={p >= 0.52} /></g
    >
  {:else if step === 7}
    {@render board()}{@render parsleyCut()}
  {:else}
    {@const load = step === 3 ? p : 1}
    {@const juice = step === 4 ? ease(p, 0.42, 0.98) : +(step > 4)}
    {@const oil = step === 5 ? ease(p, 0.19, 0.78) : +(step > 5)}
    <g transform="translate(157 128) scale(1.42 .99)"
      >{@render bowl()}
      {#if juice > 0}<ellipse
          cy="-1.6"
          rx={61 * juice}
          ry={12 * juice}
          fill="#ce8765"
          stroke="#b27956"
        />{/if}
    </g>
    {#if step === 3 && load < 1}{@render feeder(load)}{/if}
    {#each vegetables as s (s.i)}
      {@const x = 157 + 78 * s.x}
      {@const y = 120 + 14 * s.y - 7 * (1 - s.x * s.x - s.y * s.y)}
      <g transform={transfer(load, s.i, vegetables.length, x, y, s.angle, 0.93)}
        >{@render vegetable(s.i)}</g
      >
    {/each}
    {#if step === 4}
      {@const salting = part(p, 0, 0.45)}
      {@render salt(107 + 95 * salting, 62, salting)}
      {#each herbs as s (s.i)}
        {@const at = 0.06 + s.i * 0.035}
        {@const fall = part(salting, at, at + 0.2)}
        {#if fall > 0}<g
            transform="translate({mix(
              107 + 95 * at,
              157 + 65 * s.x,
              fall,
            )} {mix(62, 115 + 14 * s.y, fall * fall)})"
            opacity={1 - juice}>{@render pistoBite("salt")}</g
          >{/if}
      {/each}
      {#if p > 0.38}<g opacity={ease(p, 0.38, 0.55)}
          >{@render minutes(5, 244, 56)}</g
        >{/if}
    {/if}
    {#if oil > 0}
      {#each vegetables as s (s.i)}{#if s.i % 3 === 0 && oil > s.i / vegetables.length}<path
            d="M{153 + 78 * s.x} {116 +
              14 * s.y -
              7 * (1 - s.x * s.x - s.y * s.y)} q3 -1.7 5 -.8"
            stroke="#f7cb68"
            stroke-width="2.3"
            fill="none"
          />{/if}{/each}
    {/if}
    {#if step === 5}<g
        transform="translate({-40 + 80 * ease(p, 0.14, 0.76)} -6)"
        >{@render oilBottle(p * 0.31)}</g
      >{/if}
    {#if step >= 6}
      {@const crumble = step === 6 ? p : 1}
      {@const retreat = ease(crumble, 0.82, 0.99)}
      {#if crumble < 0.99}
        <g transform="translate({-101 * retreat} {-29 * retreat})">
          <path d="M19 54 L113 48 L126 60 L22 67Z" fill="#dcba8c" /><path
            d="M22 67 L126 60 v4 L23 71Z"
            fill="#a27b54"
          />
          <clipPath id="{id}-feta"
            ><rect
              x="28"
              y="23"
              width={60 * (1 - part(crumble, 0.05, 0.79))}
              height="40"
            /></clipPath
          >
          {#if crumble < 0.79}<g
              transform="translate({38 * part(crumble, 0.05, 0.79)} 0)"
              clip-path="url(#{id}-feta)"
            >
              <path d="M33 44 l14 -11 39 3 -2 17 -46 5Z" fill="#e4dec8" /><path
                d="M33 44 l14 -11 39 3 -9 12Z"
                fill="#fff7de"
              /><path d="M45 51 l3 -1 m13 -11 3 -.5" stroke="#cabb9d" />
            </g>{/if}
          {#if crumble < 0.85}<g
              transform="translate({82 + 11 * Math.sin(crumble * 27)} {43 -
                10 * Math.abs(Math.sin(crumble * 27))}) rotate(36) scale(.69)"
              >{@render fork()}</g
            >{/if}
        </g>
      {/if}
      {#each cheese as s (s.i)}
        {@const at = 0.045 + (0.7 * s.i) / cheese.length}
        {@const fall = part(crumble, at, at + 0.2)}
        {#if fall > 0}<g
            transform="translate({mix(80, 157 + 76 * s.x, fall)} {mix(
              49,
              109 + 16 * s.y,
              fall * fall,
            )}) rotate({s.angle * fall}) scale({0.78 + 0.22 * (s.i % 3)})"
            >{@render crumb(s.i)}</g
          >{/if}
      {/each}
    {/if}
    {#if step === 8}
      {#if p < 1}{@render feeder(p)}{/if}
      {#each herbs as s (s.i)}<g
          transform={transfer(
            p,
            s.i,
            herbs.length,
            157 + 72 * s.x,
            106 + 15 * s.y,
            s.angle,
            0.64,
          )}>{@render garnish(1)}</g
        >{/each}
    {/if}
  {/if}
</g>
