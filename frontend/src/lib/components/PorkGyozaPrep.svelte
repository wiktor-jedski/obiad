<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import {
    board,
    bowl,
    spoon,
    part,
    mix,
    ease,
  } from "./ZucchiniKitchen.svelte";
  import { cloth } from "./PierogiFood.svelte";
  import { brushHead } from "./StuffedPeppers.svelte";
  import { filling, wrapper, ring, rim } from "./PorkGyozaFood.svelte";
  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const cuts = [95, 106, 117, 128, 139, 150, 161, 172, 183, 194, 205, 216];
  const rings = [0, 1, 2, 3];
  const time = $derived(part(progress, 0.025, 0.94) * cuts.length);
  const n = $derived(Math.min(cuts.length - 1, Math.floor(time)));
  const t = $derived(time - n);
  const done = $derived(Math.min(cuts.length, Math.floor(time + 0.43)));
  const down = $derived(ease(t, 0.06, 0.57) - ease(t, 0.6, 0.82));
  const x = $derived(
    mix(cuts[n], cuts[Math.min(n + 1, cuts.length - 1)], ease(t, 0.82, 1)),
  );
  const mash = $derived(ease(progress, 0.05, 0.92));
  const wave = $derived(Math.sin(mash * 3 * Math.PI) ** 2);
  const wet = $derived(
    step === 5 ? ease(progress, 0.04, 0.45) : Number(step > 5),
  );
  const fold = $derived(
    step === 5 ? ease(progress, 0.5, 0.92) : Number(step > 5),
  );
  const pleats = $derived(step === 6 ? part(progress, 0.06, 0.87) : 0);
  const serveX = 177,
    serveY = 127,
    size = 1.28;
</script>

{#snippet scallions()}
  {@render board()}
  <defs>
    <linearGradient
      id={`${id}-green`}
      x1="0"
      x2="1"
      y1="0"
      y2="0"
      gradientUnits="objectBoundingBox"
      ><stop offset="0" stop-color="#618e53" /><stop
        offset=".53"
        stop-color="#90b26a"
      /><stop offset=".78" stop-color="#cfdb95" /><stop
        offset="1"
        stop-color="#f2e7c2"
      /></linearGradient
    >
  </defs>
  {#if done < cuts.length}
    {@const edge = done === 0 ? 58 : cuts[done - 1]}
    <clipPath id={`${id}-stalk`}
      ><path d="M{edge - 2} 144 l10 -55 H245 V144Z" /></clipPath
    >
    <g
      clip-path={`url(#${id}-stalk)`}
      fill={`url(#${id}-green)`}
      stroke="#638051"
      stroke-width="1.5"
    >
      <path
        d="M81 105 Q112 106 151 115 Q179 119 197 119 Q215 116 224 122 Q229 127 218 129 Q207 129 195 125 Q145 120 80 109Z"
      />
      <path
        d="M81 116 Q125 113 155 121 L200 126 Q220 124 226 131 Q226 137 217 137 Q207 137 195 132 Q145 125 82 121Z"
      />
      <path
        d="M82 130 Q111 119 149 124 L197 128 Q220 125 228 134 Q230 140 217 140 Q201 140 194 134 L148 130 Q116 127 83 134Z"
      />
      <path
        d="M87 117 Q119 116 147 122 M91 130 Q120 122 149 127"
        fill="none"
        stroke="#baca8a"
        stroke-width="1.3"
      />
    </g>
  {/if}
  {#each cuts as cut, i (cut)}
    {#if i < done}
      {@const released = ease(time, i + 0.57, i + 0.95)}
      {#each rings as r (r)}
        <g
          transform="translate({cut -
            3 +
            (r % 2) * 3 -
            released * (5 + (r % 3))} {113 +
            r * 5.7 +
            (i % 3) * 1.5 +
            released * (r % 2) * 3}) rotate({-14 + i * 9}) scale({i > 8
            ? 1.15
            : 0.93})">{@render ring(i + r)}</g
        >
      {/each}
      {#if i === cuts.length - 1}<g transform="translate(221 137) rotate(13)"
          >{@render ring(0)}</g
        >{/if}
    {/if}
  {/each}
  <ChefKnife
    transform="translate({x + 6 * (1 - down)} {141 -
      35 * (1 - down) -
      20 * ease(progress, 0.94, 1)}) rotate(-89) scale(.8) translate(48 22)"
  />
{/snippet}

{#snippet knead()}
  <g transform="translate(154 125) scale(1.48 1.13)">{@render bowl()}</g>
  <g
    transform="translate({148 + 35 * wave} {117 - 5 * wave}) scale({1 -
      0.23 * wave} {1 + 0.16 * wave})"
  >
    <path
      d="M-59 6 Q-60 -3 -48 -5 Q-54 -12 -38 -13 Q-35 -22 -23 -19 Q-11 -29 1 -21 Q17 -29 28 -17 Q42 -18 45 -7 Q60 -4 57 7 Q44 18 2 17 Q-33 20 -59 6Z"
      fill="#d8998b"
      stroke="#986b60"
    />
    {#each [0, 1, 2, 3, 4, 5, 6, 7, 8] as i (i)}
      <path
        d="M{-44 + (i % 3) * 29} {-9 +
          Math.floor(i / 3) * 8} q7 -6 15 -2 t11 -2"
        fill="none"
        stroke="#b67a71"
        stroke-width={3.5 - mash * 1.6}
        opacity={1 - 0.68 * mash}
      />
    {/each}
    <path
      d="M-37 -2 q1 -6 8 -7 q8 -1 13 3 q2 4 -5 7 q-10 4 -16 -3Z"
      fill="#d4a238"
      stroke="#957331"
      opacity={1 - mash}
    />
    <path
      d="M-14 3 q11 -8 19 -4 q8 3 19 1 q5 4 -3 8 q-13 -2 -22 1 q-12 3 -13 -6Z"
      fill="#654435"
      stroke="#4f382e"
      opacity={1 - mash}
    />
    {#each [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12] as i (i)}
      {@const a = i * 2.4}
      {@const r = Math.sqrt(i / 13)}
      <g
        transform="translate({mix(
          33 + 12 * r * Math.cos(a),
          r * 46 * Math.cos(a),
          mash,
        )} {mix(
          -5 + 5 * r * Math.sin(a),
          r * 12 * Math.sin(a),
          mash,
        )}) rotate({i * 27}) scale(.9)">{@render ring(i)}</g
      >
    {/each}
  </g>
  <WoodenSpoon
    x={125 + 64 * wave + 17 * mash}
    y={114 - 3 * wave}
    angle={-20 + wave * 38}
  />
{/snippet}

{#snippet stack()}
  {@const take = step === 3 ? ease(progress, 0.1, 0.56) : 1}
  {@const cover = step === 3 ? ease(progress, 0.45, 0.83) : 1}
  <g transform="translate(67 90) scale(.67)">
    {#each [14, 10, 6, 2] as dy (dy)}<ellipse
        cy={dy}
        rx="49"
        ry="20"
        fill="#efddb9"
        stroke="#a99272"
        stroke-width="1.55"
      />{/each}
    <g
      transform="translate({-12 * (1 - cover)} {-48 * (1 - cover)})"
      opacity={0.88 + 0.12 * cover}>{@render cloth()}</g
    >
  </g>
  {#if step === 3}
    <g
      transform="translate({mix(67, serveX, take)} {mix(88, serveY, take) -
        22 * Math.sin(take * Math.PI)}) scale({mix(0.65, size, take)})"
      >{@render wrapper(0, 0, 0, 0, 0, false)}</g
    >
  {/if}
{/snippet}

{#snippet assembly()}
  {@render board()}{@render stack()}
  {#if step >= 4}
    {@const transfer = ease(progress, 0.09, 0.63)}
    {@const retreat = ease(progress, 0.66, 0.97)}
    <g transform="translate({serveX} {serveY}) scale({size})"
      >{@render wrapper(
        fold,
        wet,
        pleats,
        0,
        0,
        step !== 4 || progress >= 0.62,
      )}</g
    >
    {#if step === 4}
      <g transform="translate(55 142) scale(.55)"
        >{@render bowl()}<g transform="scale(2.45 1.38)">{@render filling()}</g
        ></g
      >
      {#if retreat < 1}
        <g
          transform="translate({mix(57, serveX, transfer) + 71 * retreat} {mix(
            132,
            serveY - 2,
            transfer,
          ) -
            40 * Math.sin(Math.PI * transfer) -
            53 * retreat}) rotate({-11 +
            16 * transfer +
            23 * retreat}) scale(.9)"
        >
          {@render spoon()}
          {#if progress < 0.62}<g
              transform="translate(-1 -4) scale({mix(0.91, 1.56, transfer)})"
              >{@render filling()}</g
            >{/if}
        </g>
      {/if}
    {:else if step === 5}
      <g transform="translate(48 144) scale(.34)"
        >{@render bowl()}<ellipse
          rx="57"
          ry="9"
          fill="#bcd8d7"
          stroke="#86acaa"
        /></g
      >
      {@const pt = rim(wet)}
      {@const reach = ease(progress, 0, 0.05)}
      {@const leave = ease(progress, 0.46, 0.59)}
      {#if leave < 1}<g
          transform="translate({mix(48, serveX + pt.x * size, reach) +
            37 * leave} {mix(143, serveY + pt.y * size, reach) -
            3 -
            74 * leave}) rotate(19) scale(.52)"
          opacity={1 - leave}>{@render brushHead()}</g
        >{/if}
    {:else if step === 6}
      {@const finished = ease(progress, 0.89, 1)}
      {#if finished > 0}<g
          transform="translate(67 144) scale(.49)"
          opacity={finished}>{@render wrapper(1, 1, 1)}</g
        ><g transform="translate(75 155) scale(.52)" opacity={finished}
          >{@render wrapper(1, 1, 1)}</g
        >{/if}
    {/if}
  {/if}
{/snippet}

{#if step === 1}{@render scallions()}{:else if step === 2}{@render knead()}{:else}{@render assembly()}{/if}
