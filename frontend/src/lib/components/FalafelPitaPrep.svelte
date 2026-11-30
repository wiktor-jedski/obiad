<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import Slices from "./GratinPitaSlices.svelte";
  import { board, ease, part, mix } from "./ZucchiniKitchen.svelte";
  import {
    cucumber,
    disc,
    pickle,
    onionQuarter,
    onionArc,
    lettuce,
    ribbon,
    garlic,
    tomato,
  } from "./FalafelPitaFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const cuts = [-29, -20, -11, 0, 9, 18, 27, 34];
  const sectors = Array.from({ length: 12 }, (_, i) => {
    const a = (i / 6 - 0.5) * Math.PI,
      b = a + Math.PI / 6;
    return {
      ax: 55 * Math.cos(a),
      ay: 55 * Math.sin(a),
      bx: 55 * Math.cos(b),
      by: 55 * Math.sin(b),
      dx: Math.cos((a + b) / 2),
      dy: Math.sin((a + b) / 2),
    };
  });
  const minces = Array.from({ length: 42 }, (_, i) => {
    const r = Math.sqrt((i + 0.5) / 42),
      a = i * 2.4;
    return { x: 31 * r * Math.cos(a), y: 10 * r * Math.sin(a) };
  });
  const strips = [-10, -5, 0, 5, 10];
</script>

{#snippet cloves()}<g transform="translate(-18 2) rotate(-53)"
    >{@render garlic()}</g
  ><g transform="translate(13 1) rotate(44)">{@render garlic()}</g>{/snippet}
{#snippet minced()}
  {@const t = part(p, 0.03, 0.62) * cuts.length}
  {@const index = Math.min(cuts.length - 1, Math.floor(t))}
  {@const phase = t - index}
  {@const done = Math.min(cuts.length, Math.floor(t + 0.51))}
  {@const dx = done ? cuts[done - 1] : -44}
  {@const cross = part(p, 0.64, 0.94) * 4}
  {@const j = Math.min(3, Math.floor(cross))}
  {@const beat = cross - j}
  <g transform="translate(152 123) scale(1.38)">
    <defs
      ><clipPath id={`${id}-garlic`}
        ><rect x={dx} y="-35" width={45 - dx} height="63" /></clipPath
      ></defs
    >
    {#if done < cuts.length}<g clip-path={`url(#${id}-garlic)`}
        >{@render cloves()}</g
      >{/if}
    {#each minces as m, i (m)}
      {@const group = cuts.findIndex((x) => x >= m.x)}
      {#if group < done}
        {@const r = ease(t, group + 0.49, group + 0.9)}
        {@const row = Math.min(3, Math.max(0, Math.floor((m.y + 10) / 5)))}
        {@const chopped = ease(cross, row + 0.49, row + 0.83)}
        <path
          transform="translate({m.x - 2 * r + ((i % 3) - 1) * chopped} {m.y +
            2 * r +
            2 * chopped}) rotate({-14 + (i % 3) * 15})"
          d={chopped > 0.5
            ? "M-1.6 -1.6 l3 -.6 l.6 2.8 l-3 .8Z"
            : "M-1.9 -3.1 l3.6 -.4 l-.2 6.2 l-3.1 .6Z"}
          fill={i % 3 ? "#f1deb1" : "#ead09f"}
          stroke="#b69b74"
          stroke-width=".65"
        />
      {/if}
    {/each}
    {#if p < 0.63}
      <ChefKnife
        transform={`translate(${mix(cuts[index], cuts[Math.min(index + 1, 7)], ease(phase, 0.78, 1)) + 3} ${-21 + 30 * (ease(phase, 0.05, 0.49) - ease(phase, 0.55, 0.83))}) rotate(-98) scale(.71)`}
      />
    {:else if p < 1}
      {@const down = ease(beat, 0.03, 0.49) - ease(beat, 0.55, 0.81)}
      <g opacity={1 - ease(p, 0.94, 1)}
        ><ChefKnife
          transform={`translate(6 ${-17 + j * 5 + 13 * down}) rotate(${8 - 11 * down}) scale(1.02)`}
        /></g
      >
    {/if}
  </g>
{/snippet}

{#snippet wedges()}
  {@const t = part(p, 0.03, 0.94) * 6}
  {@const k = Math.min(5, Math.floor(t))}
  {@const phase = t - k}
  {@const down = ease(phase, 0.06, 0.5) - ease(phase, 0.59, 0.79)}
  <g transform="translate(149 116) scale(1.12 .92)">
    <!-- Six cuts pass through the center. A wedge opens only after both of its edges have been cut. -->
    {#each sectors as w, i (w)}
      {@const at = Math.max(i % 6, (i + 1) % 6)}
      {@const free = ease(t, at + 0.5, at + 0.85)}
      <defs
        ><clipPath id={`${id}-w${i}`}
          ><path
            d="M0 0 L{w.ax} {w.ay} A55 55 0 0 1 {w.bx} {w.by}Z"
          /></clipPath
        ></defs
      >
      <g transform="translate({w.dx * 20 * free} {w.dy * 14 * free})">
        <g clip-path={`url(#${id}-w${i})`}>{@render tomato()}</g>
        {#if free > 0}<path
            d="M{w.ax * 0.72} {w.ay * 0.72} L0 0 L{w.bx * 0.72} {w.by * 0.72}"
            fill="none"
            stroke="#ef9a6d"
            stroke-width={2.5 * free}
          /><path
            d="M{w.dx * 24} {w.dy * 24} l{w.dy * 2} {-w.dx * 2}"
            stroke="#f2bd77"
            stroke-width={1.8 * free}
          />{/if}
      </g>
    {/each}
    {#if t >= 0.5 && t < 1.5}<path
        d="M0 -37V38"
        stroke="#9b402e"
        stroke-width="1.7"
      />{/if}
    {#if p < 1}
      {@const angle = -90 + 30 * (k + ease(phase, 0.8, 1))}
      <g transform="rotate({angle})" opacity={1 - ease(p, 0.94, 1)}
        ><ChefKnife
          transform={`translate(7 ${-22 + 24 * down}) scale(1.11)`}
        /></g
      >
    {/if}
  </g>
{/snippet}

{#snippet peeling()}
  {@const t = part(p, 0.03, 0.93) * strips.length}
  {@const index = Math.min(4, Math.floor(t))}
  {@const phase = t - index}
  {@const drag = ease(phase, 0.04, 0.65)}
  {@const reset = ease(phase, 0.72, 1)}
  <g transform="translate(164 118) scale(1.75 1.65)">
    {@render cucumber()}
    <defs
      ><clipPath id={`${id}-skin`}
        ><path
          d="M-34 -11 Q-43 -6 -37 8 Q-35 13 -28 13 L32 10 Q41 9 40 0 Q40 -10 32 -12 Q0 -15 -34 -11Z"
        /></clipPath
      ></defs
    >
    {#each strips as y, i (y)}
      {@const peel = ease(t, i + 0.04, i + 0.65)}
      {#if peel < 1}<g clip-path={`url(#${id}-skin)`}
          ><rect
            x={-34 + 76 * peel}
            y={y - 3.4}
            width={77 * (1 - peel)}
            height="6.4"
            fill={i % 2 ? "#689454" : "#547e48"}
            stroke="none"
          /></g
        >{/if}
      {#if peel > 0}
        {@const settle = ease(t, i + 0.65, i + 0.9)}
        <path
          d="M{mix(-34 + 73 * peel, 22 - i * 2, settle)} {mix(
            y,
            18 + i * 1.6,
            settle,
          )} q{-16 * peel} {(-10 + i) * peel} {-24 * peel} {4 * peel} t{-32 *
            peel} {-0.5 * peel}"
          fill="none"
          stroke="#6e9252"
          stroke-width="2.6"
        />
      {/if}
    {/each}
    {#if p < 1}<g
        transform="translate({-34 + 73 * (drag - reset)} {strips[index] +
          (index < 4 ? 5 * reset : 0) -
          5 * Math.sin(Math.PI * reset)}) rotate(-14)"
        opacity={1 - ease(p, 0.94, 1)}
      >
        <path
          d="M-5 5 L-5 -9 Q-5 -13 -1 -15 L6 -15 Q10 -12 10 -6 L10 3"
          fill="none"
          stroke="#7c8988"
          stroke-width="2.7"
        />
        <path
          d="M-6 2 h16 v3 h-16Z"
          fill="#d5ded8"
          stroke="#627370"
          stroke-width=".95"
        />
        <rect
          x="-.5"
          y="-35"
          width="7"
          height="22"
          rx="3.2"
          fill="#bc8763"
          stroke="#785e46"
          stroke-width="1.1"
        />
      </g>{/if}
  </g>
{/snippet}

{#snippet cukeFace()}{@render disc(false)}{/snippet}
{#snippet pickleFace()}{@render disc(true)}{/snippet}
{#snippet cutThree()}
  {@const a = part(p, 0, 0.32)}
  {@const b = part(p, 0.33, 0.65)}
  {@const c = part(p, 0.66, 1)}
  <g transform="translate(106 108) scale(.95)"
    ><Slices
      progress={a}
      whole={cucumber}
      section={cukeFace}
      count={5}
      knife={p <= 0.32}
    /></g
  >
  <g transform="translate(217 101) scale(.85)"
    ><Slices
      progress={b}
      whole={pickle}
      section={pickleFace}
      count={5}
      knife={p >= 0.33 && p <= 0.65}
    /></g
  >
  <g transform="translate(200 143) scale(.77 .67)"
    ><Slices
      progress={c}
      whole={onionQuarter}
      section={onionArc}
      count={6}
      knife={p >= 0.66}
    /></g
  >
{/snippet}

{@render board()}
{#if step === 4}{@render minced()}
{:else if step === 6}<g transform="translate(165 121) scale(1.25)"
    ><Slices progress={p} whole={lettuce} section={ribbon} count={11} /></g
  >
{:else if step === 7}{@render wedges()}
{:else if step === 8}{@render peeling()}
{:else if step === 9}{@render cutThree()}{/if}
